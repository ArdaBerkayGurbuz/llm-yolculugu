# Testler

Her satırda çıktıda görülen sorun ve ardından promptta yapılan değişiklik var.

| Metin | Model | Sorun / gözlem | Prompta ne yapıldı |
|---|---|---|---|
| notlar (kısa örnek, 5 metne dahil değil) | flash-lite | Notta olmayan açılım ve tanımlar eklendi (ilk çıktı: `ornekler/notlar_v1.md`) | Kurallar sertleştirildi, örnek girdi/çıktı eklendi; düzeldi |
| ders2 (NFA) | flash-lite | İki örnek karıştı, yanlış uyarı, NFA açılmış, tablo bozuk | Örnekleri ayırma, başlıkta açılım yasağı, tablo ve formül biçimi eklendi |
| ders2, 2. deneme | flash-lite | Hesaplar ayrı bölümde, gereksiz uyarı | İki ek kural denendi |
| ders2, 3. deneme | flash-lite | Örnekler yine karıştı | İki ek kural geri alındı |
| ders2, 4. deneme | 3-flash | Örnekler ayrıldı; δ formülündeki hata işaretlenmedi | Değişmedi |
| ders1 (BST) | 3-flash | Tekrar eden cümle birleşti; "Veri Yapıları" ders adı düştü | Değişmedi |
| ders3 (Round Robin) | 3-flash | "Önemli Not" vurgusu düştü, Gantt şeması düz metin görünüyor | Değişmedi |
| ders4 (Normalizasyon) | 3-flash | Bilgi kaybı veya ekleme görülmedi | Değişmedi |
| ders5 (TCP/UDP) | 3-flash | Sıra düzeldi; nottaki "güvenli bağlantı" ifadesi işaretlenmedi | Değişmedi |

## 2. tur: her çıktıdan sonra bir iyileştirme

1. turda sorun görülen her metin için promptta tek bir değişiklik yapıldı ve yalnızca o metin yeniden çalıştırıldı.

| Metin | Model | Sorun | Prompta ne yapıldı | Sonuç |
|---|---|---|---|---|
| ders1 (BST) | 3-flash | "Veri Yapıları" ders adı düşüyordu | Kural: "Notlardaki başlıkları kısaltma, ders adını da koru" | Düzeldi: "Veri Yapıları - BST". Yan etki: örnekler sona geçti |
| ders3 (Round Robin) | 3-flash | "Önemli Not" vurgusu düşüyordu | Kural: "Önemli, Dikkat gibi vurgu etiketlerini kalın olarak koru" | Düzeldi: "**Önemli Not:**". Gantt şeması hâlâ düz metin |
| ders5 (TCP/UDP) | 3-flash | "güvenli bağlantı" işaretlenmiyordu | Kural: "Bitirmeden önce benzer terimlerin karışıp karışmadığını kontrol et" | İşe yaramadı: yine işaretlenmedi, üstelik başlığın altı boş kaldı. Kural geri alındı |

Son promptla (ders1 ve ders3 kuralları) beş metnin hepsi yeniden çalıştırıldı; `ornekler/` içindeki çıktılar bu son hale ait. Ek gözlemler:

- ders4: sorun yoktu. Son promptta "Normalizasyon Neden Yapılır?" ayrı başlık oldu, ama `OgrenciID -> BolumID -> BolumAdi` ifadesi kod biçiminden çıktı (küçük gerileme).
- ders2: örnekler yine ayrı kaldı; δ formülü bu kez "Kontrol et" altında işaretlendi. Tek çalıştırmada görüldüğü için kuralın etkisi mi, rastgelelik mi, ayırt edilemiyor.
