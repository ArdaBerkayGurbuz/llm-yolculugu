# LLM Yolculuğu

LLM Proje Yol Haritası kapsamındaki projeler. Her klasörün kendi README'sinde nasıl çalıştırılacağı ve "Ne öğrendim?" bölümü var.

| Klasör | Proje |
|---|---|
| [02-prompt-atolyesi](02-prompt-atolyesi/) | Prompt Mühendisliği Atölyesi: aynı görevi 4 farklı promptla yaptırıp ölçmek |
| [03-metin-araci](03-metin-araci/) | Metin Dönüştürücü Araç: dağınık ders notlarını düzenli notlara çeviren komut satırı aracı |

Projeler Gemini API ile çalışır ve ek paket gerektirmez. API anahtarı her klasördeki `.env` dosyasında `GEMINI_API_KEY=...` satırıyla tutulur; bu dosya `.gitignore` içindedir ve repoya girmez.
