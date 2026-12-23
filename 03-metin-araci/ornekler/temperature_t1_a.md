## Düzenli Dil
- Regex ile yazılabilen dil

## Regex
- Yıldız işareti: sıfır veya daha fazla tekrar
- |: veya

### Örnek: (a|b)*abb
- Sonu abb ile biten stringler

## DFA (Deterministic Finite Automaton)
- (Q, Σ, δ, q0, F)
- Her durumda her sembol için tek geçiş var
- Epsilon geçişi yok
- Kelime F'deki bir durumda biterse kabul

## NFA (Nondeterministic Finite Automaton)
- Her durumda her sembol için birden fazla geçiş olabilir
- Epsilon geçişi olabiliyor

## DFA ve NFA Karşılaştırması
- NFA ve DFA aynı dil sınıfını tanır
- Güç farkı yok

## Dönüşüm ve Minimizasyon
- Regex'den NFA'ya: Thompson yöntemi
- NFA'dan DFA'ya: Alt küme yöntemi (subset construction)
- Alt küme yönteminde n durumlu NFA -> en fazla 2^n durumlu DFA
- DFA minimizasyonu: Ayırt edilemeyen durumlar birleştirilir
- Minimizasyondan önce ulaşılamayan durumları sil

## Pumping Lemma
- Bir dilin düzenli OLMADIĞINI göstermek için

### Örnek: a^n b^n
- Düzenli değil

## Kontrol et
- Kleene teoremi ile ilgili bir şey vardı tam yazamadım
- Table filling?? minimizasyon için olabilir, bakılacak
