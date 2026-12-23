## İşletim Sistemleri - Round Robin (RR) Zamanlama
- Her sürece eşit bir zaman dilimi (Time Quantum - `q`) verilir. Süresi biten ama işi tamamlanmayan süreç kuyruğun en sonuna atılır.
- **Önemli Not:** Time Quantum (`q`) çok büyük seçilirse algoritma FCFS (İlk Gelen İlk Hizmet) gibi davranır. Çok küçük seçilirse sürekli Context Switch (bağlam değiştirme) olur ve sistem yavaşlar.

### Örnek 1
Süreç Tablosu (Hepsi `t = 0` anında geliyor):

| Süreç | Çalışma Süresi (Burst Time) |
| :--- | :--- |
| P1 | 6 ms |
| P2 | 3 ms |
| P3 | 1 ms |

Gantt Şeması (`q = 4 ms` için):

| P1 (0-4) | P2 (4-7) | P3 (7-8) | P1 (8-10) |

- P2'nin kalan süresi 3 ms olduğu için `4 ms` dolmadan CPU'yu bırakır.

Ortalama Bekleme Süresi Hesabı:
- P1 bekleme: `(0) + (8 - 4) = 4 ms`
- P2 bekleme: `4 ms`
- P3 bekleme: `7 ms`
- Ortalama = `(4 + 4 + 7) / 3 = 5 ms`
