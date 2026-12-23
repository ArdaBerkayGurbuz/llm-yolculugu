## NFA
- `M_NFA = {Q, Σ, δ, q0, F}`
- `δ = Q × Σ = 2^Q`

## Özellikler
- a) `δ*(q, Λ) = {q}`: Hiç bir harf okumazsan olduğun yerde kalırsın.
- b) `δ*(q, ya) = ∪_(r ∈ δ*(q, y)) δ(r, a)`: ya gibi bir kelimeyi okumak demek, önce y kısmını okuyup ulaştığın tüm r durumlarını bulmak, sonra o durumların her birinden son harf olan "a" ile gidilebilecek yerlerin birleşimi alınır.

## Örnek 1
- Regüler ifadesi: `(0+1)*(00+11)(0+1)*`
- Anlamı: Başında ve sonunda ne olursa olsun 00 veya 11 geçen tüm diziler kabuldür.
- Diyagram: q0'dan 0,1 ile q0'a; 0 ile q1'e; 1 ile q2'ye. q1'den 0 ile q3'e. q2'den 1 ile q3'e. q3 kabul durumudur, 0,1 ile kendine döner.

## Örnek 2
- Diyagram: q0 -> 0,1 ile q0, 1 ile q1 | q1 -> 0,1 ile q2 | q2 -> 0,1 ile q3 [kabul durumu]
- Örnek Geçiş Tablosu:

| q | δ(q, 0) | δ(q, 1) |
| :--- | :--- | :--- |
| q0 | {q0} | {q0, q1} |
| q1 | {q2} | {q2} |
| q2 | {q3} | {q3} |
| q3 | ∅ | ∅ |

- Soru: w = 11 tanınır mı?
- Adımlar: 
    - 1. adım: q0'dan 1 ile nereye gidilir? `δ*(q0, 1) = {q0, q1}`
    - 2. adım: (q0, q1) durumlarının her birinden 1 ile gidilen yerleri birleştir. `δ*(q0, 11) = δ(q0, 1) ∪ δ(q1, 1) = {q0, q1} ∪ {q2} = {q0, q1, q2}`
- Sonuç: Bulduğumuz bu son kümede "q3" olmadığı için tanınmaz. Neden? Çünkü q3 olmalı, q3 durumumuz kabul durumudur.

- Soru: w = 111 tanınır mı?
- Adımlar: `δ*(q0, 111) = δ(q0, 1) ∪ δ(q1, 1) ∪ δ(q2, 1) = {q0, q1} ∪ {q2} ∪ {q3} = {q0, q1, q2, q3}`
- Sonuç: tanınır.

## Kontrol et
- `δ = Q × Σ = 2^Q` ifadesinde birleşim veya eşleme hatası olabilir; geçiş fonksiyonunun tanımı ile küme gösterimi çelişiyor gibi görünüyor.
- `w = 111` çözümündeki `δ(q0, 1) ∪ δ(q1, 1) ∪ δ(q2, 1)` adımı, bir önceki adımın sonuçları üzerinden gidildiği varsayılarak yazılmış; doğrudan `δ*(q0, 111)` açılımı olarak yazılmamış.
