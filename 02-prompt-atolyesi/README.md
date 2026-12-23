# 02 - Prompt Mühendisliği Atölyesi

## Amaç
Aynı işi (haber başlığını kategoriye ayırma) dört farklı promptla yaptırıp aradaki farkı ölçmek istedim.

## Yöntem
- 10 başlık yazdım ve doğru cevaplarını elle belirledim (`test_seti.csv`).
- B = A + rol ve kategori tanımları, C = B + örnekler, D = B + çıktı formatı.
- "Doğru": cevapta yalnızca doğru kategori adı geçiyor. "Tam format": cevap sadece kategori adı.
- Model olarak `gemini-3.5-flash-lite` kullandım. Rastgeleliği görmek için aynı promptları tekrar çalıştırdım.
  `temperature: 0` da denedim, ama bu model temperature ayarını yok sayıyor.

## Sonuçlar

| Prompt | Doğru (/10) | Tam format (/10) |
|---|---|---|
| A_kisa | 7 | 0 |
| B_ayrintili | 9 | 10 |
| C_ornekli | 10 | 0 |
| D_format | 10 | 10 |

Ayrıntılı yorum: [bulgular.md](bulgular.md)

## Nasıl kullanılır?
Ek paket gerekmiyor. Anahtar: https://aistudio.google.com/apikey

PowerShell:

    $env:GEMINI_API_KEY="anahtarin"
    python calistir.py --prompt A_kisa      # her prompt ayrı çalıştırılıp ayrı commit'lenir
    python calistir.py --ilk-tekrar 2 --tekrar 2   # rastgelelik deneyi: 2. ve 3. çalıştırma
    python calistir.py --sicaklik 0         # temperature deneyi (bu modelde etkisiz)
    python calistir.py --ozet               # sonuclar.csv özet tablosu

İstersen anahtarı `GEMINI_API_KEY=anahtarin` satırıyla klasördeki `.env` dosyasına da yazabilirsin (`.gitignore` içinde).

macOS / Linux: `export GEMINI_API_KEY="anahtarin"` yazıp aynı komutları `python3` ile çalıştır.

`sonuclar.csv` her çalıştırmada güncellenir: aynı model, sıcaklık ve prompt için eski satırlar silinir, diğer sonuçlar kalır. `--ilk-tekrar 2` verilirse 1. çalıştırma silinmez, yeni tekrarlar yanına eklenir.

## Dosyalar
`promptlar/`, `test_seti.csv`, `calistir.py`, `sonuclar.csv`, `bulgular.md`

## Ne öğrendim?
1. Prompta rol ve kategori tanımı ekleyince model daha net cevap verdi ve doğru sayısı 7'den 9'a çıktı.
2. Few-shot örneklerin modele yalnızca neyi cevaplayacağını değil, nasıl yazacağını da öğrettiğini gördüm: C'de `Kategori:` kalıbını kopyaladı.
3. Aynı anda iki şey eklersem hangisinin işe yaradığını anlayamadığımı fark ettim.
4. Bir ayarı göndermenin, modelin onu uyguladığı anlamına gelmediğini öğrendim.
5. 10 başlığın küçük bir test seti olduğunu gördüm, çünkü tek bir başlık sonucu yüzde 10 değiştiriyor.
