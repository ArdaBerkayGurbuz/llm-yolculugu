# 03 - Metin Aracı: Ders Notu Düzenleyici

Bu araç, ders notunu düzenlemek isteyen öğrenci için dağınık ve birbirine girmiş notları, konuları sırayla ilerleyen düzenli notlara çevirir.

## Nasıl kullanılır?

1. Python 3 kurulu olmalı (ek paket gerekmez).
2. Bu klasöre `.env` dosyası koy: `GEMINI_API_KEY=anahtarin`
3. Çalıştır:

       python arac.py ornekler/notlar.txt

Sonuç, girdinin yanına `notlar_duzenli.md` adıyla yazılır.

| Seçenek | Anlamı | Varsayılan |
|---|---|---|
| `-o dosya.md` | çıktı dosyası | `<ad>_duzenli.md` |
| `-t 0.5` | temperature (0-2) | 0 |
| `--model ad` | Gemini modeli (hızlısı: `gemini-3.1-flash-lite`) | `gemini-3-flash-preview` |

Girdi UTF-8 `.txt` veya `.md` olmalı. Boş dosyada ve 30.000 karakterden uzun metinde araç modele istek atmadan hata verir.

`ornekler/` klasöründe 5 ders notu (`dersN.txt`) ve araçtan çıkan düzenli halleri (`dersN_flash.md`, `-o` ile bu adla kaydedildi, `gemini-3-flash-preview`) var.

## Örnek 1

Girdi:

```
stack lifo. queue fifo bu. stackte push pop var
queue enqueue dequeue. stack örnek: geri al tuşu
```

Çıktı (`gemini-3.1-flash-lite`):

```markdown
## Stack
- LIFO
- Push
- Pop
- Örnek: geri al tuşu

## Queue
- FIFO
- Enqueue
- Dequeue
```

## Örnek 2

Girdi (`ornekler/ders4.txt`):

```
3NF (Üçüncü Normal Form):
Tablo 2NF olmalıdır ve geçişli bağımlılık (Transitive Dependency) olmamalıdır.
Örnek: OgrenciID -> BolumID -> BolumAdi
Burada BolumAdi birincil anahtara dolaylı bağlıdır. Çözüm: Bölümleri ayrı tabloya al.
Normalizasyon Neden Yapılır?
Veri tekrarını (redundancy) azaltmak ve şu 3 anomaliyi önlemek için:
- Ekleme anomalisi (Insertion)
- Güncelleme anomalisi (Update)
- Silme anomalisi (Deletion)
1NF (Birinci Normal Form):
Her hücrede tek bir atomik değer bulunmalıdır. Tekrarlayan gruplar veya virgülle ayrılmış listeler (örn: "Matematik, Fizik") aynı hücrede olamaz.
2NF (İkinci Normal Form):
Tablo 1NF olmalıdır ve kısmi bağımlılık (Partial Dependency) olmamalıdır.
-> Yani bileşik anahtar (Composite Key) varsa, anahtar olmayan her sütun anahtarın sadece bir parçasına değil, tamamına bağlı olmalıdır.
Veritabanı - Normalizasyon Kuralları (1NF -> 2NF -> 3NF)
Amaç: Tutarlı, tekrarsız ve bakımı kolay ilişkisel tablolar tasarlamak.
```

Çıktı (`gemini-3-flash-preview`):

```markdown
## Veritabanı - Normalizasyon Kuralları (1NF -> 2NF -> 3NF)
- Amaç: Tutarlı, tekrarsız ve bakımı kolay ilişkisel tablolar tasarlamak.

## Normalizasyon Neden Yapılır?
- Veri tekrarını (redundancy) azaltmak.
- Şu 3 anomaliyi önlemek için:
    - Ekleme anomalisi (Insertion)
    - Güncelleme anomalisi (Update)
    - Silme anomalisi (Deletion)

## 1NF (Birinci Normal Form)
- Her hücrede tek bir atomik değer bulunmalıdır.
- Tekrarlayan gruplar veya virgülle ayrılmış listeler (örn: "Matematik, Fizik") aynı hücrede olamaz.

## 2NF (İkinci Normal Form)
- Tablo 1NF olmalıdır.
- Kısmi bağımlılık (Partial Dependency) olmamalıdır.
- Yani bileşik anahtar (Composite Key) varsa, anahtar olmayan her sütun anahtarın sadece bir parçasına değil, tamamına bağlı olmalıdır.

## 3NF (Üçüncü Normal Form)
- Tablo 2NF olmalıdır.
- Geçişli bağımlılık (Transitive Dependency) olmamalıdır.
- Örnek: OgrenciID -> BolumID -> BolumAdi
- Burada BolumAdi birincil anahtara dolaylı bağlıdır.
- Çözüm: Bölümleri ayrı tabloya al.
```

## Temperature deneyi

`gemini-3.1-flash-lite` ile `ornekler/temperature_deneyi.txt` üzerinde yapıldı.

Kayıtlı çıktılar: `ornekler/temperature_t0.md`, `temperature_t0.5.md`, `temperature_t1_a.md` ve `temperature_t1_b.md` (t=1 iki kez). Bunlar 2. turdaki prompt değişikliklerinden önceki promptla yeniden üretildi; bu kayıtta t=0 ile t=0.5 arasında da başlık sırası ve başlık adları farklı çıktı.

0 ile 0.5 arasında belirgin bir fark görmedim. 1'de ise belirgin fark vardı: model daha fazla detay ekledi. t=1'i iki kez çalıştırdığımda çıktılar biraz farklıydı; detay ekleme, düzenleme ve çıkarma yapmıştı.

Seçim: bu araç için **t=0**, hikâye veya slogan yazdırmak için **t=1**.

Neden t=0: Yüksek değerde model daha fazla ekleme ve değiştirme yapıyordu; t=0 rastgeleliği azalttığı için bu araca daha uygun, ama tek başına ekleme yapılmasını engellemiyor.

## Sınırlamalar

- Notlardaki hataları güvenilir biçimde yakalamıyor.
- `flash-lite`, birbirine karışmış iki örneği ayıramadı; büyük model ayırdı ama daha yavaş.

Test kayıtları: [testler.md](testler.md)

## Ne öğrendim?

1. Dosyaları UTF-8 ile okuyup yazmazsam ş, ğ, ı gibi harflerin bozulacağını, notun üzerine yazarsam da eski notumu kaybedeceğimi öğrendim.
2. Prompta örnek koymanın yalnızca kural yazmaktan daha etkili olduğunu gördüm, çünkü model örnekteki kalıbı takip etti.
3. Temperature yükselince çıktıda daha fazla örnek ve değişiklik gördüm.
4. flash-lite karışık metinleri düzgün düzenleyemiyor ve farklı şeyler ekliyordu; büyük model prompta çok daha iyi uydu.
5. Araç notu eksik veya fazla yazabildiği için çıktıyı kontrol etmeden güvenmemek gerekiyor.
