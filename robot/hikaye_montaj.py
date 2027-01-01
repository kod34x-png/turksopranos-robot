"""Mahalle Fotoromanı (K55) montajı: kareler + konuşma baloncukları + müzik -> Reel, kapak, kart, meta.
Kullanım: python robot/hikaye_montaj.py <bolum_no> <YYYY-AA-GG | YYYY-AA-GG-ogle>   (medya/<tarih>-reel.mp4 yazar; robot hazır medyayı yayınlar)
Baloncuk: {"m": metin, "x": merkez 0-1, "y": üst kenar 0-1, "k": [kuyruk ucu x, y], "g": satır genişliği (harf)}; "not": alt/üst anlatı bandı.
Koordinatlar her kareye GÖZLE bakılarak girilir; yüz kapatılmaz, y 0.06-0.78 arasında kalınır."""
import json, os, subprocess, sys, tempfile, textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
KOK = Path(__file__).resolve().parent.parent; W, H = 1080, 1920
F = lambda b: ImageFont.truetype(str(KOK / "robot/Inter-Bold.otf"), b)
def balon(b):
    im = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(2 * b.get("b", 50))
    sat = textwrap.wrap(b["m"], b.get("g", 16)); sh = int(f.size * 1.18)
    gen = max(d.textlength(s, font=f) for s in sat) + 2 * 76; yuk = sh * len(sat) + 2 * 50
    cx = min(max(b["x"] * 2 * W, gen / 2 + 70), 2 * W - gen / 2 - 70); y = b["y"] * 2 * H; x0, x1 = cx - gen / 2, cx + gen / 2
    kx, ky = b["k"][0] * 2 * W, b["k"][1] * 2 * H; r = min(100, yuk / 2); tx = min(max(kx, x0 + r + 50), x1 - r - 50)
    ky0 = y + yuk - 14 if ky > y else y + 14; kuy = [(tx - 44, ky0), (kx, ky), (tx + 44, ky0)]
    d.polygon(kuy, fill="white"); d.line(kuy, fill=(15, 15, 15), width=12, joint="curve")
    d.rounded_rectangle([x0, y, x1, y + yuk], r, fill="white", outline=(15, 15, 15), width=12)
    d.polygon([(tx - 37, ky0 - 8 if ky > y else ky0 + 8), (tx + 37, ky0 - 8 if ky > y else ky0 + 8), (tx + (kx - tx) * .2, ky0 + (ky - ky0) * .2)], fill="white")
    for i, s in enumerate(sat): d.text((cx, y + 50 + sh * (i + .5)), s, font=f, fill=(15, 15, 15), anchor="mm")
    return im.resize((W, H), Image.LANCZOS)
def bant(m, y, boy=52, zemin=(246, 205, 72, 255), g=26):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(boy); sat = textwrap.wrap(m, g); sh = int(boy * 1.25)
    gen = max(d.textlength(s, font=f) for s in sat) + 64; yy = y * H
    d.rectangle([(W - gen) / 2, yy, (W + gen) / 2, yy + sh * len(sat) + 40], fill=zemin, outline=(15, 15, 15), width=5)
    for i, s in enumerate(sat): d.text((W / 2, yy + 20 + sh * (i + .5)), s, font=f, fill=(15, 15, 15), anchor="mm")
    return im
def main(no, tarih):
    b = next(x for x in json.load(open(KOK / "icerik/hikaye.json", encoding="utf-8")) if x["no"] == no)
    k = KOK / f"medya/hikaye/{no}"; t = Path(tempfile.mkdtemp()); parca = []; bas = []; T = 0; son = len(b["sahneler"])
    for i, s in enumerate(b["sahneler"], 1):
        okuma = lambda m: max(1.5, len(m) * 0.062 + 0.7)
        an = []; z = 0.0 if i == 1 else 0.25
        if s.get("not"): an.append((z, bant(s["not"], s.get("not_y", .07)))); z += 0.6
        for bl in s.get("balon", []): an.append((z, balon(bl))); z += okuma(bl["m"])
        z = max(z, s.get("sure", 2.4))
        if i == 1: an.append((0, bant(f"MAHALLE FOTOROMANI #{no}", .74, 40)))
        if i == son:
            an.append((z, bant(b["soru"], .66, 58, g=22))); an.append((z, bant("@turksopranos · takip et, bölüm kaçmasın", .80, 36, (255, 255, 255, 255), 40))); z += 3.2
        gir = ["-loop", "1", "-framerate", "30", "-i", str(k / f"kare{i}.jpg")]
        yon = "1+0.0006*on" if i % 2 else "max(1.001,1.09-0.0006*on)"
        fc = f"[0]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{yon}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30[v0];"
        for j, (a, im) in enumerate(an, 1):
            p = t / f"{i}_{j}.png"; im.save(p); gir += ["-i", str(p)]; fc += f"[v{j-1}][{j}]overlay=enable='gte(t,{a:.2f})'[v{j}];"
        o = t / f"s{i}.mp4"; subprocess.run(["ffmpeg", "-y", "-v", "error", *gir, "-filter_complex", fc + f"[v{len(an)}]format=yuv420p[v]", "-map", "[v]", "-t", f"{z:.2f}", "-c:v", "libx264", "-crf", "18", "-preset", "fast", str(o)], check=True)
        parca.append(o); bas.append(T); T += z
    (t / "l.txt").write_text("".join(f"file '{p}'\n" for p in parca))
    kod = open(KOK / "robot/uret.py", encoding="utf-8").read(); ns = {"np": np, "os": os}; exec("import wave, struct, subprocess, json", ns)
    exec(kod[kod.index("# ------------------------------------------------------------------ müzik"):kod.index("# ------------------------------------------------------------------ reel")], ns)
    os.environ["MUZIK_STIL"] = b.get("muzik", "boombap"); ns["muzik"](T, [0], str(t / "m.wav"), ns["muzik_secimi"](tarih[:10], no))
    M = KOK / "medya"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(t / "l.txt"), "-i", str(t / "m.wav"), "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-16:TP=-1.5", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(M / f"{tarih}-reel.mp4")], check=True)
    im = Image.open(k / f"kare{b.get('kapak', 1)}.jpg").convert("RGBA"); o = max(W / im.width, H / im.height); im = im.resize((round(im.width * o), round(im.height * o)), Image.LANCZOS).crop((0, 0, W, H))
    im = Image.alpha_composite(im, bant(b["ad"].replace("i", "İ").upper(), .56, 84, g=16)); im = Image.alpha_composite(im, bant(f"MAHALLE FOTOROMANI #{no}", .70, 40)).convert("RGB")
    im.save(M / f"{tarih}-kapak.jpg", quality=92); im.crop((0, 285, W, 1635)).save(M / f"{tarih}-kart.jpg", quality=90)
    json.dump({"bicim": "hazir_video", "seri": "fotoroman", "hikaye_no": no, "ses": "yok", "muzik": b.get("muzik", "boombap"), "sure": round(T, 1)}, open(M / f"{tarih}-meta.json", "w"), ensure_ascii=False)
    print("tamam", tarih, round(T, 1), "sn")
if __name__ == "__main__": main(int(sys.argv[1]), sys.argv[2])
