# 02 - Prompt Mühendisliği Atölyesi

## Amaç
Aynı işi (haber başlığını kategoriye ayırma) dört farklı promptla yaptırıp farkı ölçmek.

## Yöntem
- 10 başlık, doğru cevaplar elle yazıldı (`test_seti.csv`).
- B = A + ayrıntı, C = B + örnekler, D = B + çıktı formatı.
- "Doğru": cevapta yalnızca doğru kategori adı geçiyor. "Tam format": cevap sadece kategori adı.
- Model: `gemini-3.5-flash-lite`. Rastgelelik, aynı prompt iki kez çalıştırılarak (`--tekrar 2`)
  ve temperature 0 ile varsayılan karşılaştırılarak (`--sicaklik 0`) gözlendi.

## Çalıştırma
Ek paket gerekmez. Anahtar: https://aistudio.google.com/apikey

PowerShell:

    $env:GEMINI_API_KEY="anahtarin"
    python calistir.py --prompt A_kisa      # her prompt ayrı çalıştırılıp ayrı commit'lenir
    python calistir.py --tekrar 2           # rastgelelik deneyi
    python calistir.py --sicaklik 0         # temperature deneyi
    python calistir.py --ozet               # sonuclar.csv özet tablosu

Alternatif: klasöre `GEMINI_API_KEY=anahtarin` satırı olan bir `.env` dosyası koyun (gitignore'da).

macOS / Linux: `export GEMINI_API_KEY="anahtarin"` ve `python3` ile aynı komutlar.

`sonuclar.csv` her çalıştırmada güncellenir: aynı model + sıcaklık + prompt için eski satırlar
silinir, diğer promptların sonuçları korunur.

## Dosyalar
`promptlar/`, `test_seti.csv`, `calistir.py`, `sonuclar.csv`, `bulgular.md`
