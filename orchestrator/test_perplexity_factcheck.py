import json
import urllib.error

import pytest

import orchestrator.perplexity_factcheck as p

KEY = "test-key-not-real"


def resp(rows, urls=("https://example.org/a",), status="completed"):
    return {"object": "response", "status": status, "usage": {"cost": {"total_cost": 0.01}}, "output": [
        {"type": "search_results", "queries": ["q"], "results": [{"url": u, "title": "t"} for u in urls]},
        {"type": "message", "content": [{"type": "output_text", "text": json.dumps({"results": rows}), "annotations": []}]}]}


def row(i, status="CONFIRMED", urls=("https://example.org/a",)):
    return {"id": i, "status": status, "correction": "fix" if status == "WRONG" else "", "note": "", "source_urls": list(urls)}


class Opener:
    def __init__(self, *items):
        self.items, self.calls = list(items), []

    def __call__(self, req, timeout=0):
        self.calls.append(req)
        item = self.items.pop(0)
        if isinstance(item, Exception):
            raise item
        return _R(item)


class _R:
    status = 200

    def __init__(self, d):
        self.d = d

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def read(self):
        return json.dumps(self.d).encode()


def http(code, headers=None):
    return urllib.error.HTTPError(p.ENDPOINT, code, "x", headers or {}, None)


def test_key_missing_and_never_in_payload():
    with pytest.raises(p.FactCheckError):
        p.get_key({})
    assert p.get_key({p.KEY_ENV: " k "}) == "k"
    payload = p.build_payload(p.normalise_claims(["a"]))
    assert KEY not in json.dumps(payload)


def test_payload_shape():
    pl = p.build_payload(p.normalise_claims(["Horse X won the 2019 race", {"id": "z", "text": "t"}]))
    assert pl["effort"] == "low" and pl["tools"] == [{"type": "web_search"}]
    assert pl["response_format"]["type"] == "json_schema" and pl["response_format"]["json_schema"]["name"] == "factcheck"
    assert "c1: Horse X" in pl["input"] and "z: t" in pl["input"]
    with pytest.raises(p.FactCheckError):
        p.build_payload([], "bogus")


@pytest.mark.parametrize("bad", [[], "x", [1], [{"id": "a"}], ["a" * 601], [{"id": "a", "text": "x"}, {"id": "a", "text": "y"}], ["x"] * 41])
def test_bad_claims(bad):
    with pytest.raises(p.FactCheckError):
        p.normalise_claims(bad)


def test_unsourced_confirm_is_downgraded():
    claims = p.normalise_claims(["a", "b"])
    r = p.parse_results(resp([row("c1"), row("c2", urls=("https://invented.example/x",))]), claims)
    assert [x["status"] for x in r] == ["CONFIRMED", "UNVERIFIED"]
    assert r[1]["source_urls"] == []


def test_missing_and_garbage_are_unverified():
    claims = p.normalise_claims(["a", "b"])
    r = p.parse_results(resp([row("c1", "MAYBE")]), claims)
    assert [x["status"] for x in r] == ["UNVERIFIED", "UNVERIFIED"]
    bad = {"output": [{"type": "message", "content": [{"type": "output_text", "text": "not json"}]}]}
    assert all(x["status"] == "UNVERIFIED" for x in p.parse_results(bad, claims))


def test_annotation_urls_count_as_sources():
    r = resp([row("c1", urls=("https://cite.example/z",))], urls=())
    r["output"][1]["content"][0]["annotations"] = [{"type": "url_citation", "url": "https://cite.example/z"}]
    assert p.parse_results(r, p.normalise_claims(["a"]))[0]["status"] == "CONFIRMED"


def test_second_pass_rechecks_only_unconfirmed():
    claims = p.normalise_claims(["a", "b", "c"])
    op = Opener(resp([row("c1"), row("c2", "WRONG"), row("c3", "UNVERIFIED")]), resp([row("c2"), row("c3", "WRONG")]))
    rep = p.run_passes(claims, KEY, 5, opener=op, sleep=lambda s: None)
    assert len(op.calls) == 2 and rep["passes"] == [{"pass": 1, "checked": 3}, {"pass": 2, "checked": 2}]
    assert [r["status"] for r in rep["results"]] == ["CONFIRMED", "CONFIRMED", "WRONG"]
    assert [r["passes_used"] for r in rep["results"]] == [1, 2, 2]
    assert p.exit_code(rep) == 1


def test_all_confirmed_one_pass():
    op = Opener(resp([row("c1")]))
    rep = p.run_passes(p.normalise_claims(["a"]), KEY, 2, opener=op)
    assert len(op.calls) == 1 and p.exit_code(rep) == 0


def test_retry_after_honoured_on_429():
    waits = []
    op = Opener(http(429, {"Retry-After": "7"}), resp([row("c1")]))
    p.check_once(p.normalise_claims(["a"]), KEY, opener=op, sleep=waits.append)
    assert waits == [7.0]


def test_retry_after_capped_and_gives_up():
    waits = []
    op = Opener(*[http(429, {"Retry-After": "9999"})] * 4)
    with pytest.raises(p.FactCheckError):
        p.post({}, KEY, opener=op, sleep=waits.append)
    assert waits == [60.0, 60.0, 60.0]


def test_401_message_has_no_key():
    with pytest.raises(p.FactCheckError) as e:
        p.post({}, KEY, opener=Opener(http(401)), sleep=lambda s: None)
    assert "401" in str(e.value) and KEY not in str(e.value)


def test_incomplete_response_rejected():
    with pytest.raises(p.FactCheckError):
        p.check_once(p.normalise_claims(["a"]), KEY, opener=Opener(resp([], status="failed")))


def test_cli_missing_key_and_smoke(capsys, monkeypatch):
    assert p.main(["--smoke"], env={}) == 2
    assert "PERPLEXITY_API_KEY is not set" in capsys.readouterr().err
    monkeypatch.setattr(p, "post", lambda payload, key, **kw: (200, resp([])))
    assert p.main(["--smoke"], env={p.KEY_ENV: KEY}) == 0
    out = capsys.readouterr().out
    assert "status=200" in out and KEY not in out


def test_cli_report(tmp_path, monkeypatch, capsys):
    f = tmp_path / "c.json"
    f.write_text(json.dumps(["a"]))
    monkeypatch.setattr(p, "post", lambda payload, key, **kw: (200, resp([row("c1")])))
    out = tmp_path / "r.json"
    assert p.main(["--claims", str(f), "--out", str(out)], env={p.KEY_ENV: KEY}) == 0
    assert json.loads(out.read_text())["results"][0]["status"] == "CONFIRMED"
    assert KEY not in out.read_text()


def test_sources_md_lists_every_claim_status_and_all_urls(tmp_path, monkeypatch):
    f = tmp_path / "c.json"
    f.write_text(json.dumps(["a", "b", "c"]))
    urls = ("https://s.example/1", "https://s.example/2")
    monkeypatch.setattr(p, "post", lambda payload, key, **kw: (200, resp(
        [row("c1", urls=urls), row("c2", "WRONG"), row("c3", urls=("https://invented.example/x",))], urls=urls + ("https://example.org/a",))))
    out = tmp_path / "guide"
    assert p.main(["--claims", str(f), "--out-dir", str(out), "--title", "Test Guide", "--passes", "1"], env={p.KEY_ENV: KEY}) == 1
    md = (out / "fact-check-sources.md").read_text()
    assert (out / "report.json").exists() and "# Fact-check sources: Test Guide" in md
    assert "## c1: PASS" in md and "## c2: FAIL" in md and "## c3: NOT VERIFIED" in md
    assert "- Source: https://s.example/1" in md and "- Source: https://s.example/2" in md
    assert "Correction: fix" in md and "Claims checked: 3" in md
    assert "invented.example" not in md and KEY not in md
    assert md.index("## c2") < md.index("## c1")   # problems first


def test_merge_reports(tmp_path, monkeypatch):
    def rep(i):
        return {"passes": [{"pass": 1, "checked": 1}], "cost_usd": 0.01, "results": [
            {"id": i, "text": "t", "status": "CONFIRMED", "correction": "", "note": "", "source_urls": ["https://s.example/" + i]}]}
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps(rep("x")))
    b.write_text(json.dumps(rep("y")))
    out = tmp_path / "o"
    assert p.main(["--merge", str(a), str(b), "--out-dir", str(out), "--title", "G"]) == 0
    md = (out / "fact-check-sources.md").read_text()
    assert "Claims checked: 2" in md and "## x: PASS" in md and "## y: PASS" in md
