# Bulgular

**Görev:** Türkçe haber başlığını 9 kategoriden birine ayırmak. **Model:** gemini-3.5-flash-lite. **Test seti:** 10 başlık, doğru cevapları elle yazdım.

## Skorlar (sonuclar.csv'den)

| Prompt | Değişen tek şey | Doğru (/10) | Tam format (/10) |
|---|---|---|---|
| A_kisa | başlangıç | 7 | 0 |
| B_ayrintili | A + rol ve kategori tanımları | 9 | 10 |
| C_ornekli | B + 5 örnek | 10 | 0 |
| D_format | B + çıktı formatı | 10 | 10 |

- **Doğru:** Modelin cevabında yalnızca doğru kategori adı geçiyor.
- **Tam format:** Cevap sadece kategori adından oluşuyor (açıklama ve noktalama yok).

## Rastgelelik denemesi

Aynı promptları aynı 10 başlıkla 3 kez ayar göndermeden, 2 kez de `temperature: 0` göndererek çalıştırdım. Sonradan bu modelin temperature ayarını yok saydığını öğrendim, yani beş çalıştırma da aslında aynı ayarda. Doğru sayıları (/10):

| Prompt | Varsayılan 1 | Varsayılan 2 | Varsayılan 3 | Temp 0 - 1 | Temp 0 - 2 |
|---|---|---|---|---|---|
| A_kisa | 7 | 7 | 7 | 7 | 7 |
| B_ayrintili | 9 | 10 | 9 | 9 | 9 |
| C_ornekli | 10 | 10 | 10 | 10 | 10 |
| D_format | 10 | 10 | 10 | 10 | 10 |

- 200 cevaptan yalnızca birinde kategori değişti: B_ayrintili #8 (iklim zirvesi), 2. varsayılan çalıştırmada "siyaset" yerine "dünya".
- Kelimesi kelimesine aynı olmayan cevaplar: varsayılanda 6/40, temperature 0'da 3/40 (üçü de A_kisa'nın uzun açıklamaları; kategori aynı, cümleler farklı).
- Temperature kontrolü: "Bir kedi hakkında tek cümlelik, alışılmadık bir hikâye yaz" sorusu 5'er kez soruldu. `gemini-3.5-flash-lite` temperature 0'da da 5/5 farklı cevap verdi (ayar uygulanmıyor). Karşılaştırma için `gemini-3.1-flash-lite` temperature 0'da 2/5, temperature 2'de 5/5 farklı cevap verdi (ayar uygulanıyor).

Gözlem: 200 cevabın sadece birinde kategori değişti. Temperature bu modelde etkisiz olduğu için sütunlar arasındaki fark ayardan değil, rastgelelikten geliyor.

## Neden böyle oldu?

1. A 7 doğru yaparken B 9 yaptı bence bunun sebebi modelin daha çok şey bilmesi değil, tek ve net bir cevap vermesi.
2. B'ye rol ve kategori tanımlarını aynı anda eklediğim için artışın hangisinden geldiğini söyleyemiyorum.
3. C 10 doğru yaptı ama tam formatı 0 çıktı, çünkü örnekler modele sadece neyi cevaplayacağını değil, nasıl yazacağını da öğretti ve kalıbı kopyaladı.
4. B zaten düzgün formatta cevap veriyordu, D'nin farkı ise 8. başlığı her çalıştırmada doğru bilmesi oldu.
5. 8. başlık (iklim zirvesi) siyasetle dünya arasında kaldığı için B bazen 9, bazen 10 aldı.

## Sohbet soruları

**1. Few-shot örnekler neden bazen sonucu iyileştirir?**

Çünkü örnek işi sadece anlatmıyor, gösteriyor. Model kararsız kaldığı başlıkta neyi seçeceğini ve cevabı nasıl yazacağını örnekten anlıyor. Ama iyi olmayabiliyor: iş zaten kolaysa bir şey değiştirmiyor, bende olduğu gibi istemediğim bir formatı da öğretebiliyor.

**2. Neden aynı anda tek değişiklik yapıyoruz?**

İki şeyi birden değiştirirsem sonucu hangisinin etkilediğini bilemem. B'de rol ve tanımları beraber eklediğim için 7'den 9'a çıkışı tek birine bağlayamıyorum.

**3. 10 örnek bir sonuç için yeterli mi, neden?**

Yeterli değil. Tek bir başlık sonucu yüzde 10 değiştiriyor; B aynı promptla bir seferde 9, başka bir seferde 10 aldı.
