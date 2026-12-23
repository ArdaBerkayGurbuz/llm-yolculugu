## Düzenli Dil
- Regex ile yazılabilen dil

## Regex
- Yıldız işareti: sıfır veya daha fazla tekrar
- |: veya

## DFA
- Her durumda her sembol için tek geçiş var
- (Q, Σ, δ, q0, F)
- Kelime F'deki bir durumda biterse kabul
- NFA ile aynı dil sınıfını tanır; güç farkı yok

## NFA
- Birden fazla geçiş olabilir
- Epsilon geçişi olabiliyor; DFA'da yok
- DFA ile aynı dil sınıfını tanır; güç farkı yok

## Dönüşümler ve Yöntemler
- NFA'dan DFA'ya çevirme: alt küme yöntemi (subset construction)
- Alt küme yönteminde n durumlu NFA -> en fazla 2^n durumlu DFA
- Regex'den NFA'ya: Thompson yöntemi

## DFA Minimizasyonu
- Ayırt edilemeyen durumlar birleştirilir
- Minimizasyondan önce ulaşılamayan durumları sil

## Pumping Lemma
- Bir dilin düzenli OLMADIĞINI göstermek için

## Örnek: Regex
- (a|b)*abb: sonu abb ile biten stringler

## Örnek: Düzenli Olmayan Dil
- a^n b^n düzenli değil

## Kontrol et
- "kleene teoremi ile ilgili bir şey vardı tam yazamadım" - Notta içeriği belirtilmemiş.
- "table filling?? minimizasyon için olabilir, bakılacak" - Bilgi net değil.
- "hoca bunu sorar dedi" - DFA tanım satırındaki bu ifade ders notu içeriği ile ilgili değildir.
