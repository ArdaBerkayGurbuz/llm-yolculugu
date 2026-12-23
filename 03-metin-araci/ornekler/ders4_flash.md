## Veritabanı - Normalizasyon Kuralları (1NF -> 2NF -> 3NF)
- Amaç: Tutarlı, tekrarsız ve bakımı kolay ilişkisel tablolar tasarlamak.
- Veri tekrarını (redundancy) azaltmak ve şu 3 anomaliyi önlemek için yapılır:
    - Ekleme anomalisi (Insertion)
    - Güncelleme anomalisi (Update)
    - Silme anomalisi (Deletion)

## 1NF (Birinci Normal Form)
- Her hücrede tek bir atomik değer bulunmalıdır.
- Tekrarlayan gruplar veya virgülle ayrılmış listeler (örn: "Matematik, Fizik") aynı hücrede olamaz.

## 2NF (İkinci Normal Form)
- Tablo 1NF olmalıdır.
- Kısmi bağımlılık (Partial Dependency) olmamalıdır.
- Bileşik anahtar (Composite Key) varsa, anahtar olmayan her sütun anahtarın sadece bir parçasına değil, tamamına bağlı olmalıdır.

## 3NF (Üçüncü Normal Form)
- Tablo 2NF olmalıdır.
- Geçişli bağımlılık (Transitive Dependency) olmamalıdır.
- Örnek: `OgrenciID -> BolumID -> BolumAdi`
- BolumAdi birincil anahtara dolaylı bağlıdır.
- Çözüm: Bölümleri ayrı tabloya al.
