"""Instagram anahtarını (60 günlük) uzatır. Anahtarın kendisi ASLA yazdırılmaz; yalnız kalan süre kaydedilir."""
import json, os, time, urllib.error, urllib.parse, urllib.request
T = os.environ["IG_TOKEN"]

def get(yol, **p):
    try:
        with urllib.request.urlopen(f"https://graph.instagram.com/{yol}?" + urllib.parse.urlencode({**p, "access_token": T}), timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            h = json.loads(e.read().decode()).get("error", {})
        except Exception:
            h = {}
        return {"hata": f"{e.code} kod {h.get('code')} tur {h.get('type')}"}

r = get("refresh_access_token", grant_type="ig_refresh_token")
yeni = r.get("access_token")
if yeni:
    print(f"::add-mask::{yeni}")
time.sleep(3)
s = {"zaman": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
     "yenilendi": bool(yeni), "kalan_gun": round(r["expires_in"] / 86400, 1) if r.get("expires_in") else None,
     "ayni_anahtar": (yeni == T) if yeni else None,
     "kasadaki_calisiyor": "username" in get("v21.0/me", fields="username"), "hata": r.get("hata")}
json.dump(s, open("durum/anahtar.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(s, ensure_ascii=False))
