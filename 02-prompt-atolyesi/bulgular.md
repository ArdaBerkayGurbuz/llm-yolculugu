# Bulgular

**Görev:** Türkçe haber başlığını 9 kategoriden birine ayırma · **Model:** gemini-3.5-flash-lite · **Test seti:** 10 başlık, doğru cevaplar elle yazıldı

## Skorlar (sonuclar.csv'den)

| Prompt | Değişen tek şey | Doğru (/10) | Tam format (/10) |
|---|---|---|---|
| A_kisa | başlangıç | | |
| B_ayrintili | A + rol ve kategori tanımları | | |
| C_ornekli | B + 5 örnek | | |
| D_format | B + çıktı formatı | | |

- **Doğru:** Modelin cevabında yalnızca doğru kategori adı geçiyor.
- **Tam format:** Cevap sadece kategori adından oluşuyor (açıklama ve noktalama yok).

## Neden böyle oldu? (5 cümle, kendi cümlelerinle)

1.
2.
3.
4.
5.

## Rastgelelik denemesi (isteğe bağlı)

| Prompt | 1. çalıştırma | 2. çalıştırma | temperature 0 |
|---|---|---|---|
| | | | |

Gözlem:

## Sohbet soruları

**1. Few-shot örnekler neden bazen sonucu iyileştirir?**

**2. Neden aynı anda tek değişiklik yapıyoruz?**

**3. 10 örnek bir sonuç için yeterli mi, neden?**
