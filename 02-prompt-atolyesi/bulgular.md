# Bulgular

**Görev:** Türkçe haber başlığını 9 kategoriden birine ayırmaktı. **Model:** gemini-3.5-flash-lite. **Test seti:** 10 başlık, doğru cevaplar elle yazıldı.

## Skorlar (sonuclar.csv'den)

| Prompt | Değişen tek şey | Doğru (/10) | Tam format (/10) |
|---|---|---|---|
| A_kisa | başlangıç | 7 | 0 |
| B_ayrintili | A + rol ve kategori tanımları | 9 | 10 |
| C_ornekli | B + 5 örnek | 10 | 0 |
| D_format | B + çıktı formatı | 10 | 10 |

- **Doğru:** Modelin cevabında yalnızca doğru kategori adı geçiyor.
- **Tam format:** Cevap sadece kategori adından oluşuyor (açıklama ve noktalama yok).

## Neden böyle oldu? 

1.A
2.
3.
4.
5.

## Sohbet soruları

**1. Few-shot örnekler neden bazen sonucu iyileştirir?**

**2. Neden aynı anda tek değişiklik yapıyoruz?**

**3. 10 örnek bir sonuç için yeterli mi, neden?**

## Notlar

**1. A_kisa doğru sayısı 7 iken B_ayrintili da 9 a çıktı bu +2 puan kaynağı modelin tek ve net bir cevap vermesinden kaynaklı oluştu(daha çok bilmesinden kaynaklı değil).**

**2.C_ornekli kısımda 10 doğru sayısı bulduk bu da few-shot örnekler modele neyi cevaplayacağını değil cevabı nasıl yazacağını da öğretmiş oluyor**

**3.

