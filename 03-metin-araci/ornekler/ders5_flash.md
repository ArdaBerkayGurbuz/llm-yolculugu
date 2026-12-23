## Bilgisayar Ağları - Taşıma Katmanı (Transport Layer)
- TCP 3-Way Handshake (3-Yollu El Sıkışma) mekanizması ile güvenli bağlantı kurulur.

## TCP 3-Way Handshake (3-Yollu El Sıkışma)
- 1. Adım (İstemci -> Sunucu): İstemci bağlantıyı başlatmak için SYN paketi gönderir. (`seq = x`)
- 2. Adım (Sunucu -> İstemci): Sunucu isteği kabul eder ve SYN-ACK (Synchronize-Acknowledge) paketi yollar. (`seq = y`, `ack = x + 1`)
- 3. Adım (İstemci -> Sunucu): İstemci ACK (Acknowledge) gönderir. Bağlantı kurulmuştur, veri aktarımı başlar. (`ack = y + 1`)

## Karşılaştırma Tablosu
| Özellik | TCP | UDP |
| --- | --- | --- |
| Bağlantı | Bağlantı yönelimli | Bağlantısız |
| Güvenilirlik | Paket garantisi var | Garanti yok (kayıp olabilir) |
| Hız | Daha yavaş | Çok hızlı |
| Kullanım | HTTP, Mail, FTP | Online oyun, DNS, Canlı yayın |

## UDP Tercih Edilme Durumları
- Birkaç paketin kaybolması sorun değilse ama gecikme (latency) kritikse UDP kullanılır.
- Örnek: Sesli görüşmede 1 saniye önceki paketi tekrar istemenin anlamı yok.
