# ZANS horse + jockey blueprint workflow, using a silks blueprint (internal)
Approved examples: Ombudsman (30 Nov 2026) and Jonbon (Alex's own PDF). The longer steps are in "ZANS horse blueprint workflow.md" in this folder. This file adds how a silks blueprint plugs in.

1. Study Alex's horse photos leg by leg (coat, face, four legs, tack, build); mark CONFIRMED / UNCERTAIN / NOT VISIBLE. His photos beat guesses.
2. Take the jockey's silks from the matching SILKS blueprint in ../silks-blueprints (hex table, hoop order, flat drawings, helmet colour). Do not redraw or reinterpret them.
3. Write the exact colour table for the horse (coat, mane, markings, tack, hooves) and copy the silks colours from the silks blueprint.
4. Generate the horse from every side incl. bird's-eye, with the exact markings (whole horse in frame, realistic legs, zoom-check).
5. Generate the jockey ON the horse in several positions (riding hard, standing up, on the bridle, normal gallop), silks per the silks blueprint, face hidden by pose, no text or numbers.
6. Build the PDF: profile + markings, colour table, silks description, riding positions per cap set, all sides, confirmed/uncertain.
7. Labels: "internal working reference - not a verified source record"; side not verified where unknown; hex approximate; AI-drawn images internal only.
8. One fresh checker pass against Alex's photos; post; Alex signs off; save an untouched APPROVED copy; never overwrite.

## LOCKED LEG MAP RULE (Alex 30 Nov 11:39, firm: must never happen again)
1. Before building ANY plate, write ONE locked leg map from Alex's photos: near fore, off fore, near hind, off hind (white or dark, and how high). Remember a horse facing LEFT in a photo shows its NEAR (left) side; facing RIGHT shows the OFF side.
2. The same leg map is applied to EVERY plate in the PDF: model sheets, all-sides sheet, bird's-eye, front, rear and every riding frame. In an off-side view the near fore is the far leg and the off fore is the camera-side leg.
3. Never leave a side as "not verified" in a way that lets a plate pass with a different leg. If the photos do not show a side, ask Alex or mirror the confirmed side and say so.
4. The checker must write down, for EVERY frame, which leg is white and tick it against the leg map. Any mismatch is redone before Alex sees the PDF.
5. Re-run this frame-by-frame check after every fix, because regenerating one frame can change the others.

## LOCKED LEG MAP (added 30 Nov 2026 after the Ombudsman white-leg fault)
- Before any image: write ONE leg map from the owner's photos, stating NEAR (left) and OFF (right) for every leg (near fore, off fore, near hind, off hind), plus face, tack.
- Geometry: head to the LEFT of the picture = near side seen; head to the RIGHT = off side (near fore is the far leg, nearest foreleg is the off fore). Front view: the horse's left leg is on the RIGHT of the picture.
- Put the leg map in every image prompt and on page 1 of the PDF. Never write "side not verified" in place of a map.
- Checker: for EVERY frame in the PDF write which leg is white (or none) and compare to the map; any mismatch is redone. Also check face hidden, noseband, no numbers on the saddlecloth.


## LESSONS ADDED 30 Nov (Alex, firm) - apply to every horse
1. Describe a leg by where it sits in the picture, then add near/off: "the foreleg closest to the camera is white, and the far foreleg, partly hidden behind it, is fully dark." Lead with camera-side wording per view.
2. Pose the white (camera-side) foreleg stepped FORWARD so the two forelegs separate and the white one is hard to swap. (Horses with no white: step a foreleg forward so any stray sock is easy to see.)
3. Always keep the prompt line that only ONE foreleg is white (or "no white on any leg"). Models still sometimes get it wrong, so always check every leg.
4. If the first result is wrong, EDIT it: pass the previous image back in and tell the model to change only the leg and keep everything else.
5. NEVER flip a wrong image horizontally: it fixes the side but the horse then faces right and breaks the facing-left rule.
6. Every blueprint ends with a BLUEPRINT CODE block (copy-paste, machine-readable, plus a one-line version and a per-frame check line); the final-check thread uses it as the tick list.

## REFERENCE ONLY RULE (Alex 30 Nov, firm)
The blueprint plates and reference pictures are for MODEL REFERENCE ONLY (identity: markings, colours, silks, tack). Never use a plate, crop or reference picture as the final picture in a post, video, listing or product. Every final image is NEW, with a different pose, angle and scene. Checker fails any final image that is a plate or near-copy of one.

## LEG MIX-UP PREVENTION (Alex 30 Nov, firm)
See BLUEPRINT CODE v1.3: leg table by picture position per view with hoof colour, leg diagram with a crossed-out wrong version, per-view VERIFIED status (only VERIFIED views usable; start with side-on facing left), and a per-frame LEG_CHECK_LINE the checker completes first.

## EVERY MARKING, NOT JUST LEGS (Alex 30 Nov, firm)
The per-view table, diagram, VERIFIED-views rule and check line cover EVERY marking and pattern: face stripe (thin to broad into the nose/muzzle), star, browband, noseband, breastplate, mane, tail, saddlecloth, hind-leg white, cap, silks pattern. For each view state where it sits in the picture (left/right, top/bottom) and what must NOT appear. Checker runs LEG_CHECK_LINE and MARKING_CHECK_LINE on every frame (BLUEPRINT CODE v1.4).
