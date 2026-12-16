# SmartRoda — Skrip Edit HyperFrames 2 Minit (Bahasa Melayu)

**Status:** FINAL dirender — `final/SmartRoda_Promo_2min_FINAL_1080p.mp4` (1920×1080, 24 fps, 120 s, −14 LUFS).
**Tempoh:** 120 s · **Nisbah:** 16:9 · **Tagline:** *Urus Kenderaan. Lebih Mudah.*
**Versi 53 s yang lama** ada dalam sejarah git (commit sebelum ini).

---

## 1. Bahan

| Bahan | Asal | Guna |
|---|---|---|
| 8 klip video (12 s setiap satu) | Drive | Footage B-roll, dipotong ikut EDL |
| Infografik app (853×1280) | Drive `photo_6147907782426959189_y.jpg` | Dipotong jadi 7 skrin app + hero + kad notifikasi + bar CTA |
| Logo SmartRoda | Drive | End card / reveal |
| VO ElevenLabs | Suara **Zain – Smooth Malay Commercial Ads**, model `eleven_v4`, take 2 | Suara latar 85 s, dipecah ikut ayat |

Potongan skrin app: `assets/screens/raw_x3/` (upscale 3×), komposit 1920×1080 berjenama: `assets/screens/A*.png`.

---

## 2. Transkrip sumber & apa yang dibuang

- Hanya klip **03_family_phones** ada dialog (BI, tak berkaitan — cerita nak pergi bercuti). Audionya **dibisukan**; visual 4 s sahaja digunakan.
- Klip lain cuma bunyi latar → dikekalkan perlahan (−15 dB) di bawah VO.
- Dibuang: jeda senyap panjang klip 01, ekor senyap klip 02, babak telefon berpusing (klip 05, 0–8 s), flash bertindih (klip 06 hujung), ekor flash klip 07, pembukaan drone perlahan (klip 08, 0–4 s).

---

## 3. Hook

Glovebox bersepah + teks merah besar **"Resit servis bersepah LAGI?"** + bass hit.
VO terus mula pada 0.0 s: *"Resit servis, roadtax, insurans… semua bersepah dalam dashboard kereta?"*

Alternatif A/B: *"Bila kali terakhir kereta anda servis? Tak ingat? Sama."*

---

## 4. EDL 120 s

| # | Masa | Visual | Teks / grafik atas skrin | Motion | SFX | VO |
|---|---|---|---|---|---|---|
| S1 | 0.0–5.5 | Klip 02 glovebox (1.0–6.5) | **Resit servis bersepah LAGI?** | Teks slam-in + shake, punch-in zoom | Bass hit, kertas | Resit servis, roadtax, insurans… semua bersepah dalam dashboard kereta? |
| S2 | 5.5–11.5 | Klip 01 cermin kereta (4.0–10.0) | Servis terakhir bila? → Roadtax tamat bila? | Ikon "?" pop, bulatan merah pada stiker | Whoosh, tick jam | Tak ingat bila last servis. Roadtax pun dah nak tamat. |
| S3 | 11.5–15.5 | Klip 05 telefon (8.0–12.0) | **Kenalkan SmartRoda** | Logo scale-in + glow merah | Riser, whoosh, logo sting | Kenalkan… SmartRoda. |
| A1 | 15.5–20.0 | **Skrin 1 Splash** | ① Mula dengan SmartRoda | Telefon slide-in kiri, push-in perlahan | Whoosh | Aplikasi moden untuk setiap pemilik kenderaan. |
| S4 | 20.0–28.0 | Klip 06 hologram kenderaan (1.0–9.0) | Kereta · Motor · Skuter. Satu app. | Callout berperingkat | UI blip | Kereta, motor, skuter — semua kenderaan anda, urus dalam satu aplikasi. |
| A2 | 28.0–37.0 | **Skrin 2 Dashboard** | ② Dashboard Utama | Zoom ke kad "Status kenderaan", highlight Servis/Road tax/Insurans | Blip ×3 | Buka sahaja dashboard, terus nampak status penting. Servis seterusnya, roadtax, insurans — sekali pandang. |
| A3 | 37.0–46.0 | **Skrin 3 Senarai Kenderaan** | ③ Senarai Kenderaan | Scroll perlahan ke bawah (Tesla → Serena), kaunter "5 Semua · 4 Kereta · 1 Motosikal" | Swipe | Ada kereta dan motosikal? Senarai kenderaan simpan semuanya, lengkap dengan nombor plat dan mileage terkini. |
| A4 | 46.0–56.0 | **Skrin 4 Pasport Kenderaan** | ④ Pasport Kenderaan | Garis masa muncul satu-satu, butang "Eksport PDF" pulse | Tick ×3, klik | Pasport Kenderaan pula simpan sejarah lengkap — servis, roadtax, odometer, ikut garis masa. Nak jual kereta? Eksport terus ke PDF. |
| S5 | 56.0–66.5 | Klip 07 panel hologram (0.0–10.5) | Minyak → Tayar → Bateri → Insurans → Belanja | Label kinetik setiap 2 s | Blip ×5, riser ke flash | Minyak, tayar, bateri, insurans, belanja… semua direkod, semua dalam satu tempat. |
| A5 | 66.5–75.5 | **Skrin 5 Servis & Mileage** | ⑤ Servis & Mileage | Highlight "Servis seterusnya: Sep 6, 2026 atau 8000 km" | Blip | Rekod servis dan mileage. SmartRoda ingatkan anda bila tiba masa servis seterusnya. |
| A6 | 75.5–84.5 | **Skrin 6 Perbelanjaan** | ⑥ Perbelanjaan | Kaunter RM320 / RM1,020 naik, chip kategori pop | Duit "ka-ching" lembut | Pantau perbelanjaan bulanan dan tahunan. Minyak, tol, servis — tahu ke mana duit anda pergi. |
| S6 | 84.5–91.5 | Klip 04 wanita dalam kereta (3.0–10.0) | Kad: PERINGATAN: Servis dalam 7 hari | Kad notifikasi slide-down | Chime notifikasi | Dan bila tarikh penting makin dekat… |
| A7 | 91.5–98.5 | **Kad notifikasi** Road Tax + Insurans | ⑦ Notifikasi & Peringatan | Dua kad jatuh berturut-turut | Chime ×2 | …anda terima peringatan melalui aplikasi dan emel. Tak ada lagi terlepas tarikh. |
| S7 | 98.5–102.5 | Klip 03 keluarga (0–4), **audio bisu** | Untuk seisi keluarga | Lower-third | Muzik naik | Untuk seisi keluarga… |
| S8 | 102.5–110.5 | Klip 08 drone depot (4.0–12.0) | …sampai ke armada syarikat | Logo terbakar dalam klip pada ~108 s | Whoosh | …sampai ke syarikat dengan berpuluh kenderaan. |
| A8 | 110.5–120.0 | **End card**: hero + bar CTA (App Store / Google Play / smartroda.com) | Semua Kenderaan Anda. Satu Aplikasi. | Hero push-in, butang "Cuba SmartRoda Hari Ini" pulse | Logo sting | SmartRoda. Urus Kenderaan, Lebih Mudah. Muat turun di App Store dan Google Play, atau layari smartroda.com. |

Muzik: ElevenLabs `eleven_music_v2_5`, instrumental 105 BPM, 120 s (`assets/audio/music_bed_120s.mp3`), auto-duck (sidechain) bawah VO.

---

## 5. VO ElevenLabs

- Suara: **Zain – Smooth Malay Commercial Ads** (`4tIOhnhjaEJdOZjaiV4G`), model `eleven_v4`, take 2 dipilih
- Fail: `assets/audio/vo_zain_take2.mp3` (85 s) · teks penuh: `script/vo_lines.txt`
- Sempadan ayat dalam fail VO (s): 0.0, 5.57, 10.61, 13.22, 16.61, 22.47, 29.79, 36.48, 45.95, 52.58, 58.33, 64.77, 67.00, 72.06, 74.05, 77.10, 85.12
- Setiap ayat diletak 0.35 s selepas babak bermula (ayat 1 pada 0.0 s)

---

## 6. HyperFrames (had 90 s satu projek)

Dibina dalam **dua bahagian** dengan gaya `blockframe` yang sama, kemudian dicantum:
- **Bahagian 1**: 0–56 s (S1 → A4)
- **Bahagian 2**: 56–120 s (S5 → A8)

---

## 7. Fail
- `final/SmartRoda_Promo_2min_FINAL_1080p.mp4` — **VIDEO FINAL**
- `scripts/build_final.py` — penjana video final
- `preview/SmartRoda_PREVIEW_2min_480p.mp4` — preview 120 s dengan VO + SFX sintetik (tiada muzik)
- `preview/SmartRoda_PREVIEW_roughcut_480p.mp4` — rough cut 53 s (lama)
- `script/edl_2min.json` — EDL mesin
- `scripts/build2.py`, `scripts/shots.py` — penjana preview & komposit skrin
