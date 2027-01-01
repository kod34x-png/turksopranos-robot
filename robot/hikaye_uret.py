"""Mahalle Fotoromanı (K55): hikâye karelerini ücretsiz ZeroGPU ile üretir. Biten kareyi atlar, kota bitince durur, kaldığı yerden sürer.
Yazı görüntüye çizdirilmez; baloncukları robot/hikaye_montaj.py koyar. Kare silinirse yeniden üretilir (tohum: "tohum" alanı)."""
import json, os, shutil
from pathlib import Path
from gradio_client import Client
KOK = Path(__file__).resolve().parent.parent
STIL = ("Photorealistic cinematic film still, natural light, rich warm colors, sharp faces, 35mm. Vertical frame. Characters are shown from the waist "
        "up in the lower two thirds of the frame, clear simple background in the upper third. Exactly the described people, nobody else. "
        "No text, no letters, no signs, no logos, no weapons. ")
def yol(s):
    while isinstance(s, (list, tuple)): s = s[0]
    if isinstance(s, dict): s = s.get("image") or s.get("path")
    return s["path"] if isinstance(s, dict) else s
def log(m):
    print(m, flush=True); open(KOK / "medya/hikaye/uretim.log", "a", encoding="utf-8").write(m + "\n")
(KOK / "medya/hikaye").mkdir(parents=True, exist_ok=True)
g = None
for b in json.load(open(KOK / "icerik/hikaye.json", encoding="utf-8")):
    if b.get("durum") != "uret": continue
    k = KOK / f"medya/hikaye/{b['no']}"; k.mkdir(exist_ok=True)
    for i, s in enumerate(b["sahneler"], 1):
        o = k / f"kare{i}.jpg"
        if o.exists(): continue
        p = s["gorsel"]
        for ad, t in b["kisiler"].items(): p = p.replace("{" + ad + "}", t)
        try:
            g = g or Client("mcp-tools/Z-Image-Turbo", token=os.environ.get("HF_TOKEN") or None)
            r = g.predict(prompt=STIL + p, resolution="864x1536 ( 9:16 )", seed=s.get("tohum", b["no"] * 100 + i), random_seed=False,
                          steps=9, shift=3, api_name="/generate")
            from PIL import Image
            Image.open(yol(r)).convert("RGB").save(o, quality=93); log(f"bolum {b['no']} kare {i} tamam")
        except Exception as e:
            log(f"bolum {b['no']} kare {i} durdu: {repr(e)[:250]}"); raise SystemExit(0)
