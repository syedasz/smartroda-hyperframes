"""SmartRoda 2-minute builder (preview or FINAL) (footage + app-screen motion + ElevenLabs VO + synth SFX).
Usage: python3 -I build_final.py SRC_DIR SCREENS_DIR VO_MP3 OUT_DIR MUSIC_MP3
"""
import json, subprocess, sys, os

SRC, SCR, VO, OUT, MUSIC = sys.argv[1:6]
W, H, K = 1920, 1080, 1080/480  # K scales 480p text sizes
os.makedirs(f"{OUT}/cuts", exist_ok=True); os.makedirs(f"{OUT}/tmp", exist_ok=True)
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FPS = 24

# VO line boundaries in the ElevenLabs take (seconds), from pause detection
VO_CUTS = [0.0, 5.57, 10.61, 13.22, 16.61, 22.47, 29.79, 36.48, 45.95, 52.58, 58.33, 64.77, 67.00, 72.06, 74.05, 77.10, 85.12]
VO_STARTS = [0.0, 6.68, 11.54, 13.87, 17.18, 23.04, 30.31, 37.04, 46.50, 53.08, 58.79, 65.21, 67.56, 72.58, 74.64, 77.52]

# kind, id, source, in, out (or duration for stills), keep_ambient, texts, sfx
TL = [
    ("v", "S1", "02_glove_box", 1.0, 6.5, True, [(0.0, 5.5, "Resit servis bersepah LAGI?", "hook")], ["boom"]),
    ("v", "S2", "01_windshield_receipt", 4.0, 10.0, True, [(0.3, 3.0, "Servis terakhir bila?", "q"), (3.0, 6.0, "Roadtax tamat bila?", "q")], ["whoosh"]),
    ("v", "S3", "05_smartphone_studio", 8.0, 12.0, True, [(0.5, 4.0, "Kenalkan SmartRoda", "brand")], ["whoosh", "boom"]),
    ("s", "A1", "A1_01_splash", 0, 4.5, False, [], ["whoosh"]),
    ("v", "S4", "06_holo_ui_vehicles", 1.0, 9.0, True, [(0.3, 8.0, "Kereta - Motor - Skuter. Satu app.", "label")], ["whoosh"]),
    ("s", "A2", "A2_02_dashboard", 0, 9.0, False, [], ["whoosh"]),
    ("s", "A3", "A3_03_senarai", 0, 9.0, False, [], ["whoosh"]),
    ("s", "A4", "A4_04_pasport", 0, 10.0, False, [], ["whoosh"]),
    ("v", "S5", "07_holo_panels", 0.0, 10.5, True, [(0.2, 2.0, "Minyak", "label"), (2.0, 4.0, "Tayar", "label"), (4.0, 6.0, "Bateri", "label"), (6.0, 8.0, "Insurans", "label"), (8.0, 9.8, "Belanja", "label")], ["whoosh"]),
    ("s", "A5", "A5_05_servis", 0, 9.0, False, [], ["whoosh"]),
    ("s", "A6", "A6_06_belanja", 0, 9.0, False, [], ["whoosh"]),
    ("v", "S6", "04_woman_notification", 3.0, 10.0, True, [(0.8, 7.0, "PERINGATAN: Servis dalam 7 hari", "notif")], ["whoosh", "chime@0.8"]),
    ("s", "A7", "A7_notifikasi", 0, 7.0, False, [], ["chime@0.4", "chime@1.6"]),
    ("v", "S7", "03_family_phones", 0.0, 4.0, False, [(0.3, 4.0, "Untuk seisi keluarga", "label")], ["whoosh"]),
    ("v", "S8", "08_aerial_depot", 4.0, 12.0, True, [(0.3, 7.5, "...sampai ke armada syarikat", "label")], ["whoosh"]),
    ("s", "A8", "A8_endcard", 0, 9.5, False, [], ["whoosh", "boom"]),
]
STYLE = {"hook": (44, "(h-text_h)/2", "0xE10600@0.9"), "q": (34, "h-text_h-112", "0x111111@0.75"),
         "brand": (40, "h-text_h-112", "0xE10600@0.9"), "label": (30, "h-text_h-104", "0x111111@0.75"),
         "notif": (26, "90", "0xFFFFFF@0.92")}

def run(args): subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)
def esc(t): return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")

# --- synth SFX
S = f"{OUT}/tmp"
run(["-f", "lavfi", "-i", "anoisesrc=c=pink:d=0.55:a=0.5", "-af", "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.3,afade=t=out:st=0.3:d=0.25,volume=0.5", "-ar", "44100", "-ac", "2", f"{S}/whoosh.wav"])
run(["-f", "lavfi", "-i", "sine=f=55:d=0.9", "-af", "afade=t=out:st=0.05:d=0.85,volume=2.2", "-ar", "44100", "-ac", "2", f"{S}/boom.wav"])
run(["-f", "lavfi", "-i", "sine=f=1318:d=0.6", "-f", "lavfi", "-i", "sine=f=1760:d=0.6", "-filter_complex",
     "[0]afade=t=out:st=0:d=0.6[a];[1]adelay=110|110,afade=t=out:st=0:d=0.5[b];[a][b]amix=2,volume=0.5", "-ar", "44100", "-ac", "2", f"{S}/chime.wav"])

segs, t, events, rows = [], 0.0, [], []
for kind, sid, src, a, b, keep, texts, sfx in TL:
    dur = b - a
    seg = f"{S}/seg_{sid}.mp4"
    if kind == "v":
        dt = []
        for t0, t1, txt, st in texts:
            fs, y, box = STYLE[st]; col = "black" if st == "notif" else "white"
            dt.append(f"drawtext=fontfile={FONT}:text='{esc(txt)}':fontsize={round(fs*K)}:fontcolor={col}:x=(w-text_w)/2:y={y}:box=1:boxcolor={box}:boxborderw={round(14*K)}:enable='between(t,{t0},{t1})'")
        vf = f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6," + ",".join(dt) + f",fps={FPS},format=yuv420p"
        run(["-ss", str(a), "-i", f"{SRC}/{src}.mp4", "-t", str(dur), "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", seg])
        run(["-ss", str(a), "-i", f"{SRC}/{src}.mp4", "-t", str(dur), "-vf", "scale=1280:720:flags=lanczos", "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-movflags", "+faststart", f"{OUT}/cuts/{sid}_{src}.mp4"])
        if keep:
            run(["-ss", str(a), "-i", f"{SRC}/{src}.mp4", "-t", str(dur), "-vn", "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur-0.15}:d=0.15,volume=0.18", "-ar", "44100", "-ac", "2", f"{S}/amb_{sid}.wav"])
            events.append((f"{S}/amb_{sid}.wav", t))
    else:
        n = round(dur * FPS)
        vf = (f"scale=2880:1620,zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},"
              f"fade=t=in:st=0:d=0.25,format=yuv420p")
        run(["-loop", "1", "-i", f"{SCR}/{src}.png", "-frames:v", str(n), "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", seg])
    for s in sfx:
        name, _, off = s.partition("@")
        events.append((f"{S}/{name}.wav", t + float(off or 0) - (0.25 if name == "whoosh" else 0)))
    rows.append(dict(id=sid, type="footage" if kind == "v" else "app_screen", source=src, src_in=a if kind == "v" else None,
                     src_out=b if kind == "v" else None, start=round(t, 2), end=round(t + dur, 2), text=[x[2] for x in texts], sfx=sfx))
    segs.append(seg); t += dur
TOTAL = t

# --- VO lines placed at each scene start
lines = [l.strip() for l in open(os.path.join(os.path.dirname(__file__), "vo_lines.txt")) if l.strip()]
for i, r in enumerate(rows):
    a, b = VO_STARTS[i], VO_CUTS[i + 1]
    run(["-ss", str(max(0, a - 0.05)), "-to", str(b + 0.12), "-i", VO, "-af", f"afade=t=in:d=0.02,afade=t=out:st={b+0.12-max(0,a-0.05)-0.06}:d=0.06,volume=1.0", "-ar", "44100", "-ac", "2", f"{S}/vo_{i:02d}.wav"])
    off = 0.0 if i == 0 else 0.35
    events.append((f"{S}/vo_{i:02d}.wav", r["start"] + off))
    r["vo"] = lines[i]; r["vo_at"] = round(r["start"] + off, 2); r["vo_len"] = round(b - a, 2)

# --- concat video
with open(f"{S}/concat.txt", "w") as f: f.writelines(f"file '{p}'\n" for p in segs)
run(["-f", "concat", "-safe", "0", "-i", f"{S}/concat.txt", "-c", "copy", f"{S}/video.mp4"])

# --- mix audio: fx bus + vo bus + music ducked by VO
def bus(evts, name):
    ins, fl = [], []
    for k, (p, at) in enumerate(evts):
        ins += ["-i", p]; ms = max(0, int(at * 1000)); fl.append(f"[{k}]adelay={ms}|{ms}[e{k}]")
    fl.append("".join(f"[e{k}]" for k in range(len(evts))) + f"amix=inputs={len(evts)}:normalize=0,apad,atrim=0:{TOTAL}[m]")
    run([*ins, "-filter_complex", ";".join(fl), "-map", "[m]", "-ar", "44100", "-ac", "2", f"{S}/{name}.wav"])
bus([e for e in events if "/vo_" in e[0]], "vo_bus")
bus([e for e in events if "/vo_" not in e[0]], "fx_bus")
run(["-i", f"{S}/vo_bus.wav", "-i", f"{S}/fx_bus.wav", "-i", MUSIC, "-filter_complex",
     f"[2]atrim=0:{TOTAL},apad,atrim=0:{TOTAL},afade=t=out:st={TOTAL-2.5}:d=2.5,volume=0.32,aformat=channel_layouts=stereo:sample_rates=44100[mu];"
     "[0]asplit=2[v1][v2];[mu][v2]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];"
     "[v1][1][duck]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[m]",
     "-map", "[m]", "-ar", "48000", "-ac", "2", f"{S}/mix.wav"])
run(["-i", f"{S}/video.mp4", "-i", f"{S}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     "-shortest", "-movflags", "+faststart", f"{OUT}/SmartRoda_Promo_2min_FINAL_1080p.mp4"])
json.dump(rows, open(f"{OUT}/edl_2min.json", "w"), ensure_ascii=False, indent=2)
for r in rows: print(f"{r['id']:3} {r['start']:6.1f}-{r['end']:6.1f}  VO@{r['vo_at']:6.1f} ({r['vo_len']:.1f}s)  {r['vo'][:55]}")
print("TOTAL", TOTAL)
