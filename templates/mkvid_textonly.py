"""Music + on-screen text only TikTok video (no speech). Cards crossfade with a slow 10% zoom; a fixed overlay (metal strips + cap band + silks band) is laid on top.
Usage: python3 templates/mkvid_textonly.py <out.mp4> <music.mp3> <overlay.png> <card1.png> <card2.png> ...   (env HOLD='5.5,5.5,7,7')"""
import subprocess, sys, os, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
out, music, ovl, cards = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
HOLD = [float(x) for x in os.environ.get('HOLD', '5.5,5.5,7,7').split(',')]; X, FPS = 0.4, 30
total = round(sum(HOLD) + X, 2); cmd = [FF, '-nostdin', '-v', 'error', '-y']; fc = ''; starts = []; t = 0.0
for i, c in enumerate(cards):
    d = HOLD[i] + X; starts.append(t); t += HOLD[i]; fr = int(d * FPS) + 2
    cmd += ['-loop', '1', '-t', f'{d:.2f}', '-i', c]
    fc += f"[{i}]scale=2160:3840,zoompan=z='1+0.10*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps={FPS},trim=0:{d:.2f},setpts=PTS-STARTPTS,format=yuv420p[s{i}];"
prev = 's0'
for i in range(1, len(cards)):
    fc += f"[{prev}][s{i}]xfade=transition=fade:duration={X}:offset={starts[i]:.2f}[x{i}];"; prev = f'x{i}'
n = len(cards); cmd += ['-i', music, '-i', ovl]
fc += f"[{n}]volume=1.0,atrim=0:{total},afade=t=in:st=0:d=0.6,afade=t=out:st={total-1.5}:d=1.5,loudnorm=I=-13.9:TP=-1.5:LRA=11,atrim=0:{total}[a];[{prev}][{n+1}]overlay=0:0:format=auto,format=yuv420p[v]"
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', str(total), '-r', str(FPS), '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], check=True)
print('total', total, [round(s, 2) for s in starts])
