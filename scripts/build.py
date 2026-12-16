"""Build trimmed cuts (for HyperFrames B-roll) and a low-res PREVIEW rough cut.
Usage: python3 -I build.py SRC_DIR OUT_DIR
"""
import json, subprocess, sys, os

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(f"{OUT}/cuts", exist_ok=True)
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"

# (id, clip, in, out, keep_audio, [(t0, t1, text, style)])
EDL = [
    ("S1", "02_glove_box", 1.0, 6.5, True, [(0.0, 5.5, "Resit servis bersepah LAGI?", "hook")]),
    ("S2", "01_windshield_receipt", 4.0, 10.0, True, [(0.3, 3.0, "Servis terakhir bila?", "q"), (3.0, 6.0, "Roadtax tamat bila?", "q")]),
    ("S3", "05_smartphone_studio", 8.0, 12.0, True, [(0.5, 4.0, "Kenalkan SmartRoda", "brand")]),
    ("S4", "06_holo_ui_vehicles", 1.0, 9.0, True, [(0.3, 8.0, "Kereta - Motor - Skuter. Satu app.", "label")]),
    ("S5", "07_holo_panels", 0.0, 10.5, True, [(0.2, 2.0, "Minyak", "label"), (2.0, 4.0, "Tayar", "label"), (4.0, 6.0, "Bateri", "label"), (6.0, 8.0, "Insurans", "label"), (8.0, 9.8, "Belanja", "label")]),
    ("S6", "04_woman_notification", 3.0, 10.0, True, [(0.8, 7.0, "PERINGATAN: Servis dalam 7 hari", "notif")]),
    ("S7", "03_family_phones", 0.0, 4.0, False, [(0.3, 4.0, "Untuk seisi keluarga", "label")]),
    ("S8", "08_aerial_depot", 4.0, 12.0, True, [(0.3, 3.5, "...sampai ke armada syarikat", "label"), (4.5, 8.0, "smartroda.com", "cta")]),
]

STYLE = {  # fontsize (at 480p), y expr, box colour
    "hook": (44, "(h-text_h)/2", "0xE10600@0.9"),
    "q": (34, "h-text_h-50", "0x111111@0.75"),
    "brand": (40, "h-text_h-50", "0xE10600@0.9"),
    "label": (30, "h-text_h-46", "0x111111@0.75"),
    "notif": (26, "40", "0xFFFFFF@0.92"),
    "cta": (40, "h-text_h-46", "0xE10600@0.9"),
}

def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")

parts, t = [], 0.0
for sid, clip, a, b, keep, texts in EDL:
    src = f"{SRC}/{clip}.mp4"
    dur = b - a
    # 1) clean cut for HyperFrames (muted, 1280x720)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(a), "-i", src, "-t", str(dur),
                    "-vf", "scale=1280:720:flags=lanczos", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-movflags", "+faststart", f"{OUT}/cuts/{sid}_{clip}.mp4"], check=True)
    # 2) preview segment with captions
    dt = []
    for t0, t1, txt, st in texts:
        fs, y, box = STYLE[st]
        col = "black" if st == "notif" else "white"
        dt.append(f"drawtext=fontfile={FONT}:text='{esc(txt)}':fontsize={fs}:fontcolor={col}:x=(w-text_w)/2:y={y}:"
                  f"box=1:boxcolor={box}:boxborderw=14:enable='between(t,{t0},{t1})'")
    dt.append(f"drawtext=fontfile={FONT}:text='PREVIEW - {sid}':fontsize=16:fontcolor=white@0.6:x=w-text_w-12:y=10")
    vf = "scale=854:480," + ",".join(dt) + ",fps=24,format=yuv420p"
    af = (f"afade=t=in:d=0.08,afade=t=out:st={dur-0.12}:d=0.12,volume=0.6" if keep else "volume=0")
    seg = f"{OUT}/seg_{sid}.mp4"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(a), "-i", src, "-t", str(dur),
                    "-vf", vf, "-af", af + ",aresample=44100", "-ac", "2", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "26", "-c:a", "aac", "-b:a", "128k", seg], check=True)
    parts.append(seg)
    print(f"{sid} {clip} src {a:.1f}-{b:.1f}  ->  timeline {t:.1f}-{t+dur:.1f}")
    t += dur

with open(f"{OUT}/concat.txt", "w") as f:
    f.writelines(f"file '{p}'\n" for p in parts)
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/concat.txt",
                "-c", "copy", "-movflags", "+faststart", f"{OUT}/SmartRoda_PREVIEW_roughcut_480p.mp4"], check=True)
json.dump([dict(id=s, clip=c, src_in=a, src_out=b, keep_ambient=k, text=[x[2] for x in tx]) for s, c, a, b, k, tx in EDL],
          open(f"{OUT}/edl.json", "w"), ensure_ascii=False, indent=2)
print("TOTAL", round(t, 1), "s")
