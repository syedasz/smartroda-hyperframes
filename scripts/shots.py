"""Compose 1920x1080 branded stills from cropped app screens.
Usage: python3 -I shots.py SHOTS_DIR OUT_DIR
"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SH, OUT = sys.argv[1], sys.argv[2]
os.makedirs(f"{OUT}/raw_x3", exist_ok=True)
W, H = 1920, 1080
RED, INK, WHITE = (225, 6, 0), (30, 35, 43), (255, 255, 255)
F_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_S = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

def bg():
    im = Image.new("RGB", (W, H), (16, 18, 24))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse((W*0.05, H*0.05, W*0.65, H*1.1), fill=(150, 10, 10))
    glow = glow.resize((W//8, H//8)).filter(ImageFilter.GaussianBlur(28)).resize((W, H))
    im = Image.blend(im, glow, 0.55)
    d = ImageDraw.Draw(im)
    d.rectangle((0, H-14, W, H), fill=RED)
    return im

def up(name, h):
    src = Image.open(f"{SH}/{name}.png").convert("RGB")
    big = src.resize((src.width*3, src.height*3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    big.save(f"{OUT}/raw_x3/{name}.png")
    return big.resize((round(big.width*h/big.height), h), Image.LANCZOS)

def card(im, img, x, y, r=36):
    sh = Image.new("RGBA", (img.width+80, img.height+80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 50, img.width+40, img.height+50), r, fill=(0, 0, 0, 170))
    im.paste(sh.filter(ImageFilter.GaussianBlur(22)), (x-40, y-40), sh.filter(ImageFilter.GaussianBlur(22)))
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *img.size), r, fill=255)
    im.paste(img, (x, y), m)

def text(im, x, y, num, title, sub, maxw=820):
    d = ImageDraw.Draw(im)
    if num:
        d.ellipse((x, y, x+96, y+96), fill=RED)
        f = ImageFont.truetype(F_B, 58); d.text((x+48, y+48), num, font=f, fill=WHITE, anchor="mm")
        y += 130
    f = ImageFont.truetype(F_B, 84)
    for line in title.split("\n"):
        d.text((x, y), line, font=f, fill=WHITE); y += 100
    d.rectangle((x, y+18, x+140, y+28), fill=RED); y += 66
    f = ImageFont.truetype(F_S, 44)
    words, line = sub.split(), ""
    for w_ in words:
        t = (line+" "+w_).strip()
        if d.textlength(t, font=f) > maxw:
            d.text((x, y), line, font=f, fill=(220, 222, 228)); y += 58; line = w_
        else:
            line = t
    d.text((x, y), line, font=f, fill=(220, 222, 228))

PHONES = [
    ("A1", "01_splash", "1", "Mula dengan\nSmartRoda", "Aplikasi moden untuk setiap pemilik kenderaan."),
    ("A2", "02_dashboard", "2", "Dashboard\nUtama", "Servis, roadtax, insurans — status penting sekali pandang."),
    ("A3", "03_senarai", "3", "Senarai\nKenderaan", "Kereta dan motosikal, lengkap dengan plat dan mileage terkini."),
    ("A4", "04_pasport", "4", "Pasport\nKenderaan", "Sejarah lengkap ikut garis masa. Eksport terus ke PDF."),
    ("A5", "05_servis", "5", "Servis &\nMileage", "Tahu bila perlu servis seterusnya."),
    ("A6", "06_belanja", "6", "Perbelanjaan", "Minyak, tol, servis — tahu ke mana duit anda pergi."),
]
for sid, name, num, title, sub in PHONES:
    im = bg()
    tall = name in ("01_splash", "02_dashboard", "03_senarai", "04_pasport")
    ph = up(name, 900 if tall else 640)
    if ph.width > 860:
        ph = ph.resize((860, round(ph.height*860/ph.width)), Image.LANCZOS)
    card(im, ph, 200 + (860-ph.width)//2, (H-ph.height)//2 - 10)
    text(im, 1140, 250, num, title, sub, maxw=700)
    im.save(f"{OUT}/{sid}_{name}.png")

# A7 notifications
im = bg()
n1, n2 = up("07a_notif_roadtax", 300), up("07b_notif_insurans", 300)
card(im, n1, 150, 170, 40); card(im, n2, 150, 560, 40)
text(im, 1040 if n1.width < 870 else 1100, 260, "7", "Notifikasi &\nPeringatan", "Melalui aplikasi dan emel. Tak ada lagi terlepas tarikh.", maxw=760)
im.save(f"{OUT}/A7_notifikasi.png")

# A8 end card
im = bg()
hero = up("00_hero", 1)  # just to save raw
hero = Image.open(f"{OUT}/raw_x3/00_hero.png").resize((1920, 716), Image.LANCZOS)
cta = up("09_cta", 1); cta = Image.open(f"{OUT}/raw_x3/09_cta.png").resize((1920, 203), Image.LANCZOS)
im.paste(hero, (0, 40)); im.paste(cta, (0, 1080-203-14-60))
up("08_ikon_ciri", 1)
im.save(f"{OUT}/A8_endcard.png")
print("ok")
