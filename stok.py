import os, re, urllib.request, urllib.parse

URL = "https://www.zara.com/tr/tr/cift-tarafli-suni-kurk-ceket-p04341741.html?v1=553691475"
TOKEN = os.environ["TG_TOKEN"]
CHAT = os.environ["TG_CHAT"]

def tg(text):
    veri = urllib.parse.urlencode({"chat_id": CHAT, "text": text}).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/sendMessage", veri)

req = urllib.request.Request(URL, headers={
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148",
    "Accept-Language": "tr-TR,tr;q=0.9"})

try:
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
except Exception as e:
    print("HATA:", e)
    if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        tg(f"Test: Zara sayfasına erişilemedi: {e}")
    raise SystemExit(1)

m = re.search(r"<title>(.*?)</title>", html, re.S)
baslik = m.group(1).strip()[:80] if m else "yok"
urun_var = "KÜRK CEKET" in html
tukendi = "TÜKENDİ" in html
print("uzunluk:", len(html), "| baslik:", baslik, "| urun:", urun_var, "| tukendi:", tukendi)

if urun_var and not tukendi:
    tg("STOK GELDİ! Hemen bak: " + URL)
elif os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
    tg(f"Test: uzunluk={len(html)}, ürün={urun_var}, tükendi={tukendi}, başlık={baslik}")
