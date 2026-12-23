# Testler

Her satırda çıktıda görülen sorun ve ardından promptta yapılan değişiklik var.

| Metin | Model | Sorun / gözlem | Prompta ne yapıldı |
|---|---|---|---|
| notlar (kısa örnek, 5 metne dahil değil) | flash-lite | Notta olmayan açılım ve tanımlar eklendi | Kurallar sertleştirildi, örnek girdi/çıktı eklendi; düzeldi |
| ders2 (NFA) | flash-lite | İki örnek karıştı, yanlış uyarı, NFA açılmış, tablo bozuk | Örnekleri ayırma, başlıkta açılım yasağı, tablo ve formül biçimi eklendi |
| ders2, 2. deneme | flash-lite | Hesaplar ayrı bölümde, gereksiz uyarı | İki ek kural denendi |
| ders2, 3. deneme | flash-lite | Örnekler yine karıştı | İki ek kural geri alındı |
| ders2, 4. deneme | 3-flash | Örnekler ayrıldı; δ formülündeki hata işaretlenmedi | Değişmedi |
| ders1 (BST) | 3-flash | Tekrar eden cümle birleşti; "Veri Yapıları" ders adı düştü | Değişmedi |
| ders3 (Round Robin) | 3-flash | "Önemli Not" vurgusu düştü, Gantt şeması düz metin görünüyor | Değişmedi |
| ders4 (Normalizasyon) | 3-flash | Bilgi kaybı veya ekleme görülmedi | Değişmedi |
| ders5 (TCP/UDP) | 3-flash | Sıra düzeldi; nottaki "güvenli bağlantı" ifadesi işaretlenmedi | Değişmedi |
