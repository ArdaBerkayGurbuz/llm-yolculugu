"""Dağınık ders notlarını, konuları sırayla ilerleyen düzenli notlara çevirir."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

AZAMI_KARAKTER = 30_000  # çok uzun metin için şimdilik basit bir sınır
# Karışık notları flash-lite'tan daha iyi ayırdı ama daha yavaş (--model ile değiştirilebilir).
MODEL = "gemini-3-flash-preview"
PROMPT_DOSYASI = Path(__file__).with_name("prompt.txt")


def oku(yol):
    try:
        # utf-8-sig: Not Defteri'nin dosya başına eklediği görünmez BOM işaretini de temizler
        return yol.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        sys.exit(f"Hata: dosya bulunamadı: {yol}")
    except UnicodeDecodeError:
        sys.exit("Hata: dosya UTF-8 değil. Not Defteri'nde 'Farklı kaydet' ile UTF-8 seç.")
    except OSError as hata:
        sys.exit(f"Hata: dosya okunamadı: {hata}")


def anahtar_bul():
    """Önce ortam değişkenine, sonra arac.py'nin yanındaki ve bir üstündeki .env dosyasına bakar."""
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"]
    klasor = Path(__file__).resolve().parent
    for yol in (klasor / ".env", klasor.parent / ".env"):
        if not yol.is_file():
            continue
        for satir in oku(yol).splitlines():
            ad, esittir, deger = satir.partition("=")
            if esittir and ad.strip() == "GEMINI_API_KEY":
                return deger.strip().strip("\"'")
    return None


def donustur(metin, temperature, model, anahtar):
    """Notları Gemini'ye gönderir ve düzenlenmiş metni döndürür."""
    govde = {
        # talimat ile notlar ayrı gider: model notların içindeki cümleleri emir sanmasın
        "systemInstruction": {"parts": [{"text": oku(PROMPT_DOSYASI)}]},
        "contents": [{"role": "user", "parts": [{"text": metin}]}],
        "generationConfig": {"temperature": temperature},
    }
    istek = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(govde).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": anahtar},
    )
    try:
        with urllib.request.urlopen(istek, timeout=300) as yanit:
            veri = json.load(yanit)
    except urllib.error.HTTPError as hata:
        ayrinti = hata.read().decode("utf-8", errors="replace")[:500]
        sys.exit(f"Hata: API {hata.code} döndürdü ({model}).\n{ayrinti}")
    except (urllib.error.URLError, TimeoutError) as hata:
        sys.exit(f"Hata: API'ye bağlanılamadı: {hata}")

    try:
        aday = veri["candidates"][0]
        sonuc = "".join(p.get("text", "") for p in aday["content"]["parts"]).strip()
    except (KeyError, IndexError):
        sys.exit(f"Hata: modelden cevap gelmedi: {json.dumps(veri)[:500]}")
    if not sonuc:
        sys.exit("Hata: model boş cevap döndürdü.")
    if aday.get("finishReason") == "MAX_TOKENS":
        print("Uyarı: cevap uzunluk sınırında kesildi.", file=sys.stderr)
    return sonuc


def main():
    parser = argparse.ArgumentParser(description="Dağınık ders notlarını düzenler.")
    parser.add_argument("dosya", type=Path, help="düzenlenecek .txt veya .md dosyası")
    parser.add_argument("-o", "--cikti", type=Path, help="çıktı dosyası (varsayılan: <ad>_duzenli.md)")
    parser.add_argument("-t", "--temperature", type=float, default=0.0, help="0 ile 2 arası (varsayılan: 0)")
    parser.add_argument("--model", default=MODEL, help=f"Gemini modeli (varsayılan: {MODEL})")
    args = parser.parse_args()

    metin = oku(args.dosya).strip()
    if not metin:
        sys.exit("Hata: dosya boş, düzenlenecek bir şey yok.")
    if len(metin) > AZAMI_KARAKTER:
        sys.exit(f"Hata: metin çok uzun ({len(metin)} karakter, sınır {AZAMI_KARAKTER}).")

    cikti = args.cikti or args.dosya.with_name(args.dosya.stem + "_duzenli.md")
    if cikti.resolve() == args.dosya.resolve():
        sys.exit("Hata: çıktı dosyası girdiyle aynı olamaz.")

    anahtar = anahtar_bul()
    if not anahtar:
        sys.exit("Hata: anahtar bulunamadı. .env dosyasında GEMINI_API_KEY=... satırı olmalı.")

    print(f"{args.model} çalışıyor, biraz sürebilir...", flush=True)
    sonuc = donustur(metin, args.temperature, args.model, anahtar)
    try:
        cikti.write_text(sonuc + "\n", encoding="utf-8")
    except OSError as hata:
        sys.exit(f"Hata: dosya yazılamadı: {hata}")
    print(f"Kaydedildi: {cikti}")


if __name__ == "__main__":
    main()
