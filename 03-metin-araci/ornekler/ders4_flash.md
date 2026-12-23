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
