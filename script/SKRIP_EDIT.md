# SmartRoda — Skrip Edit HyperFrames (Bahasa Melayu)

**Status:** PREVIEW sahaja, belum render final.
**Tempoh:** ~53 s · **Nisbah:** 16:9 (sumber 640×360, 24 fps)
**Tagline:** *Urus Kenderaan. Lebih Mudah.*

---

## 1. Transkrip sumber (ElevenLabs Scribe)

| Klip | Audio | Transkrip |
|---|---|---|
| 01_windshield_receipt | Bunyi latar sahaja, banyak senyap (1.6–3.3 s, 6.0–8.1 s) | — |
| 02_glove_box | Bunyi kertas / tangan menyelongkar | — |
| 03_family_phones | **Dialog BI, 1.0–10.9 s** | "Look at this video, guys. Wow, that looks so much fun. That brings back so many memories. We definitely need to go there again. Can we go this weekend, Dad?" — "Absolutely, we are going." |
| 04_woman_notification | Bunyi latar kereta | — |
| 05_smartphone_studio | Bunyi ambient / whoosh | — |
| 06_holo_ui_vehicles | Bunyi ambient sci-fi | — |
| 07_holo_panels | Bunyi ambient sci-fi + flash | — |
| 08_aerial_depot | Bunyi angin / ambient | — |

**Keputusan:** dialog klip 03 dalam Bahasa Inggeris dan tak berkaitan dengan SmartRoda (cerita pasal bercuti), jadi audionya **dibisukan**. Hanya 4 s visual keluarga digunakan.

---

## 2. Apa yang dibuang (ulangan, jeda janggal, bahagian mati)

| Klip | Dibuang | Sebab |
|---|---|---|
| 01 | 0–4.0 s, 10.0–12.0 s | Jeda panjang / senyap, lelaki cuma membaca resit tanpa aksi |
| 02 | 0–1.0 s, 6.5–12.0 s | Bahagian akhir senyap dan ulang aksi kertas jatuh |
| 03 | 4.0–12.0 s + semua audio | Dialog BI tak relevan, visual berulang |
| 04 | 0–3.0 s, 10.0–12.0 s | Muka kosong sebelum notifikasi, ekor yang statik |
| 05 | 0–8.0 s | Telefon berpusing tunjuk belakang (repetitif, tiada info) |
| 06 | 0–1.0 s, 9.0–12.0 s | Flash di hujung bertindih dengan flash klip 07 |
| 07 | 10.5–12.0 s | Ekor flash terlalu panjang |
| 08 | 0–4.0 s | Pembukaan drone yang perlahan |

---

## 3. Hook (3 s pertama)

**Pilihan utama (digunakan):** visual glovebox bersepah + teks besar merah
> **"Resit servis bersepah LAGI?"**
> VO: *"Resit servis, roadtax, insurans… semua bersepah dalam dashboard?"*

Alternatif untuk A/B test:
- B: *"Bila kali terakhir kereta anda servis? Tak ingat? Sama."*
- C: *"Roadtax tamat minggu lepas… dan anda tak perasan."* (buka dengan klip 01)

---

## 4. Edit Decision List (EDL)

| # | Timeline | Klip (in–out sumber) | Teks atas skrin | Motion graphics | SFX |
|---|---|---|---|---|---|
| S1 | 0.0–5.5 | 02_glove_box (1.0–6.5) | **Resit servis bersepah LAGI?** | Punch-in zoom 105→115%, teks slam-in + shake kecil | Bass hit + kertas berdesir |
| S2 | 5.5–11.5 | 01_windshield_receipt (4.0–10.0) | Servis terakhir bila? → Roadtax tamat bila? | Ikon "?" pop, highlight bulatan merah pada stiker cermin | "Hmm" pop, tick jam |
| S3 | 11.5–15.5 | 05_smartphone_studio (8.0–12.0) | **Kenalkan SmartRoda** | Logo SmartRoda scale-in, glow merah | Riser → whoosh + logo sting |
| S4 | 15.5–23.5 | 06_holo_ui_vehicles (1.0–9.0) | Kereta · Motor · Skuter. Satu app. | Callout garis ke setiap kenderaan, label muncul berperingkat | UI blip setiap label |
| S5 | 23.5–34.0 | 07_holo_panels (0.0–10.5) | Minyak → Tayar → Bateri → Insurans → Belanja | Label kinetik ikut panel (setiap 2 s), counter RM naik di panel belanja | Blip digital ×5, riser ke flash |
| S6 | 34.0–41.0 | 04_woman_notification (3.0–10.0) | Kad notifikasi: **PERINGATAN: Servis dalam 7 hari** | Kad notifikasi slide-down dari atas (gaya iOS) | Chime notifikasi |
| S7 | 41.0–45.0 | 03_family_phones (0.0–4.0) **audio bisu** | Untuk seisi keluarga | Lower-third lembut | Muzik naik sedikit |
| S8 | 45.0–53.0 | 08_aerial_depot (4.0–12.0) | …sampai ke armada syarikat → **smartroda.com** | CTA button pulse, logo end card | Logo sting akhir |

Muzik latar: corporate-tech / uplifting, 100–110 BPM, duck −12 dB bila VO bercakap.

---

## 5. Skrip VO Bahasa Melayu

| Timeline | VO |
|---|---|
| 0.0–5.5 | Resit servis, roadtax, insurans… semua bersepah dalam dashboard? |
| 5.5–11.5 | Tak ingat bila last servis. Roadtax pun dah nak tamat. |
| 11.5–15.5 | Kenalkan… SmartRoda. |
| 15.5–23.5 | Satu app untuk urus semua kenderaan anda — kereta, motor, skuter. |
| 23.5–34.0 | Rekod minyak, tayar, bateri, insurans dan belanja. Semua tersusun, semua dalam satu tempat. |
| 34.0–41.0 | Dapat peringatan sebelum servis atau roadtax tamat. Tak ada lagi terlepas tarikh. |
| 41.0–45.0 | Untuk seisi keluarga… |
| 45.0–53.0 | …sampai ke syarikat dengan berpuluh kenderaan. SmartRoda — Urus Kenderaan. Lebih Mudah. Daftar di smartroda.com. |

### Cadangan ElevenLabs (untuk VO final)
- Model: **eleven_multilingual_v2** (sokong Bahasa Melayu)
- Suara: lelaki, mesra, gaya iklan Malaysia; Stability ~0.45, Similarity ~0.75, Style ~0.3
- Jana per baris (8 fail) supaya senang selaraskan dengan timeline di atas
- Tulis "SmartRoda" sebagai *"Smart Roda"* dan "roadtax" sebagai *"rod-teks"* jika sebutan lari

---

## 6. Fail dalam repo
- `assets/cuts/` — klip yang dah dipotong ikut EDL (1280×720, bisu) untuk B-roll HyperFrames
- `preview/SmartRoda_PREVIEW_roughcut_480p.mp4` — rough cut 480p dengan teks Melayu (tanpa VO/muzik)
- `script/edl.json` — EDL dalam format mesin
- `scripts/build.py` — skrip ffmpeg yang menjana cuts + preview
