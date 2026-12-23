"""test_seti.csv'deki başlıkları promptlar/ altındaki her promptla Gemini'ye sorar.

Kullanım:  python calistir.py                    (tüm promptlar 1 kez)
           python calistir.py --prompt A_kisa    (sadece bir prompt; diğer sonuçlar korunur)
           python calistir.py --tekrar 2         (her prompt 2 kez, rastgeleliği görmek için)
           python calistir.py --sicaklik 0       (temperature 0 ile)
           python calistir.py --ozet             (sonuclar.csv özet tablosu, API gerekmez)
Gerekli:   GEMINI_API_KEY ortam değişkeni. Ek paket gerekmez.
"""
import argparse, csv, json, os, re, sys, time, urllib.error, urllib.request
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
KATEGORILER = ["ekonomi", "siyaset", "spor", "teknoloji", "saglik",
               "kultur-sanat", "egitim", "dunya", "bilim"]


def kucult(metin):
    """Küçük harfe çevirir, Türkçe karakterleri sadeleştirir (sağlık = saglik)."""
    metin = metin.replace("İ", "i").lower().translate(str.maketrans("çğıöşüâ", "cgiosua"))
    return metin.replace("kultur sanat", "kultur-sanat").replace("kultur ve sanat", "kultur-sanat").strip()


def tahmin_bul(cevap):
    """Cevapta tam olarak bir kategori adı geçiyorsa onu döndürür."""
    metin = kucult(cevap)
    bulunan = [k for k in KATEGORILER if re.search(rf"\b{k}", metin)]
    return bulunan[0] if len(bulunan) == 1 else "belirsiz"


def sor(prompt, model, anahtar, sicaklik=None):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    istek_govdesi = {"contents": [{"parts": [{"text": prompt}]}]}
    if sicaklik is not None:
        istek_govdesi["generationConfig"] = {"temperature": sicaklik}
    govde = json.dumps(istek_govdesi).encode()
    basliklar = {"Content-Type": "application/json", "x-goog-api-key": anahtar}
    for deneme in range(5):
        try:
            istek = urllib.request.Request(url, data=govde, headers=basliklar)
            with urllib.request.urlopen(istek, timeout=60) as yanit:
                veri = json.load(yanit)
            parcalar = veri["candidates"][0]["content"]["parts"]
            return "".join(p.get("text", "") for p in parcalar if not p.get("thought")).strip()
        except urllib.error.HTTPError as hata:
            if hata.code not in (429, 500, 503) or deneme == 4:
                sys.exit(f"API hatası {hata.code}: {hata.read().decode(errors='replace')[:500]}")
            bekle = 20 * (deneme + 1)
            print(f"  {hata.code} hatası, {bekle} sn bekleniyor...")
            time.sleep(bekle)


def test_setini_oku():
    with open(KLASOR / "test_seti.csv", encoding="utf-8-sig", newline="") as f:
        metin = f.read()
    ayirici = ";" if ";" in metin.splitlines()[0] else ","  # Türkçe Excel ';' kullanır
    satirlar = list(csv.DictReader(metin.splitlines(), delimiter=ayirici))
    for s in satirlar:
        s["baslik"] = (s["baslik"] or "").strip()
        s["dogru_kategori"] = kucult(s["dogru_kategori"] or "")
        if not s["baslik"] or s["dogru_kategori"] not in KATEGORILER:
            sys.exit(f"test_seti.csv satır {s['id']}: başlık boş ya da kategori şunlardan biri değil: {KATEGORILER}")
    if len(satirlar) != 10:
        sys.exit(f"test_seti.csv 10 satır olmalı, {len(satirlar)} satır var.")
    return satirlar


SONUC = KLASOR / "sonuclar.csv"
ALANLAR = ["model", "sicaklik", "tekrar", "prompt", "id", "baslik", "dogru", "tahmin",
           "dogru_mu", "tam_format", "ham_cevap"]


def eski_sonuclari_oku():
    if not SONUC.exists():
        return []
    with open(SONUC, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def ozet_yazdir():
    """sonuclar.csv'yi prompt/tekrar bazında özetler (bulgular.md'ye yapıştırılabilir)."""
    skor = {}
    for r in eski_sonuclari_oku():
        anahtar = (r["model"], r.get("sicaklik", ""), r["prompt"], r["tekrar"])
        t = skor.setdefault(anahtar, [0, 0, 0])
        t[0] += int(r["dogru_mu"])
        t[1] += int(r["tam_format"])
        t[2] += 1
    if not skor:
        print("sonuclar.csv boş ya da yok.")
        return
    print("\n| Model | Sıcaklık | Prompt | Tekrar | Doğru | Tam format |")
    print("|---|---|---|---|---|---|")
    for (model, sic, ad, tekrar), (d, t, n) in sorted(skor.items()):
        print(f"| {model} | {sic or 'varsayılan'} | {ad} | {tekrar} | {d}/{n} | {t}/{n} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="gemini-3.5-flash-lite")
    ap.add_argument("--prompt", nargs="+", help="sadece bu promptları çalıştır, ör. --prompt A_kisa")
    ap.add_argument("--tekrar", type=int, default=1, help="kaç kez çalıştırılacak")
    ap.add_argument("--ilk-tekrar", type=int, default=1,
                    help="tekrar numarası buradan başlar; ör. 2 verilirse 1. çalıştırmanın sonuçları korunur")
    ap.add_argument("--sicaklik", type=float, help="temperature (verilmezse modelin varsayılanı)")
    ap.add_argument("--bekle", type=float, default=5, help="istekler arası saniye")
    ap.add_argument("--ozet", action="store_true", help="API'ye gitmeden sonuclar.csv özetini yazdır")
    a = ap.parse_args()

    if a.ozet:
        return ozet_yazdir()

    test = test_setini_oku()
    env = KLASOR / ".env"  # isteğe bağlı: GEMINI_API_KEY=... satırı (gitignore'da)
    if env.exists():
        for satir in env.read_text(encoding="utf-8-sig").splitlines():
            if "=" in satir and not satir.lstrip().startswith("#"):
                k, v = satir.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))
    anahtar = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY tanımlı değil (ortam değişkeni ya da .env).")
    promptlar = {p.stem: p.read_text(encoding="utf-8") for p in sorted((KLASOR / "promptlar").glob("*.txt"))}
    if a.prompt:
        bilinmeyen = set(a.prompt) - set(promptlar)
        if bilinmeyen:
            sys.exit(f"Böyle prompt yok: {sorted(bilinmeyen)}. Mevcut: {sorted(promptlar)}")
        promptlar = {ad: promptlar[ad] for ad in a.prompt}

    for ad, sablon in promptlar.items():
        for s in test:
            if kucult(s["baslik"]) in kucult(sablon):
                sys.exit(f"'{s['baslik']}' başlığı {ad} promptunda örnek olarak geçiyor; ölçüm bozulur.")

    # Aynı model + sıcaklık + prompt + tekrar numarası için eski satırlar silinir, diğerleri korunur.
    sic = "" if a.sicaklik is None else str(a.sicaklik)
    tekrarlar = range(a.ilk_tekrar, a.ilk_tekrar + a.tekrar)
    korunan = [r for r in eski_sonuclari_oku()
               if not (r["prompt"] in promptlar and r["model"] == a.model and r.get("sicaklik", "") == sic
                       and (a.ilk_tekrar == 1 or int(r["tekrar"]) in tekrarlar))]

    skor = {}
    with open(SONUC, "w", encoding="utf-8-sig", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=ALANLAR, restval="")
        yazici.writeheader()
        yazici.writerows(korunan)
        for tekrar in tekrarlar:
            for ad, sablon in promptlar.items():
                for s in test:
                    cevap = sor(sablon.replace("{baslik}", s["baslik"]), a.model, anahtar, a.sicaklik)
                    tahmin = tahmin_bul(cevap)
                    dogru = tahmin == s["dogru_kategori"]
                    tam = cevap == cevap.replace("İ", "i").lower() and kucult(cevap) in KATEGORILER
                    yazici.writerow(dict(zip(ALANLAR, [a.model, sic, tekrar, ad, s["id"], s["baslik"],
                                                       s["dogru_kategori"], tahmin, int(dogru), int(tam), cevap])))
                    f.flush()
                    t = skor.setdefault((ad, tekrar), [0, 0])
                    t[0] += dogru
                    t[1] += tam
                    print(f"[{tekrar}] {ad:12} #{s['id']:>2} {'✓' if dogru else '✗'} {tahmin}")
                    time.sleep(a.bekle)

    print("\nprompt        tekrar  doğru  tam format")
    for (ad, tekrar), (d, t) in skor.items():
        print(f"{ad:14}{tekrar:>4}  {d:>4}/10  {t:>6}/10")
    print("\nTüm sonuçlar:  python calistir.py --ozet")


if __name__ == "__main__":
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            akis.reconfigure(encoding="utf-8")
    main()
