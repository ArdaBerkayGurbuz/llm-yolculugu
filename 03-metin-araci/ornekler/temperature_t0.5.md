## Düzenli Dil
- Regex ile yazılabilen dil.

## Regex
- Yıldız işareti: sıfır veya daha fazla tekrar.
- |: veya.
- Örnek: `(a|b)*abb` sonu abb ile biten stringler.
- Regex den nfa ya: thompson yöntemi.

## DFA
- Her durumda her sembol için tek geçiş var.
- Epsilon geçişi yok.
- `dfa = (Q, Σ, δ, q0, F)`
- Kelime F deki bir durumda biterse kabul.

## NFA
- Her durumda her sembol için birden fazla geçiş olabilir.
- Epsilon geçişi olabiliyor.

## DFA ve NFA Karşılaştırması
- NFA ve DFA aynı dil sınıfını tanır!! güç farkı yok.

## NFA dan DFA ya Çevirme
- Yöntem: alt küme yöntemi (subset construction).
- Alt küme yönteminde n durumlu nfa -> en fazla `2^n` durumlu dfa.

## DFA Minimizasyonu
- Ayırt edilemeyen durumlar birleştirilir.
- Minimizasyondan önce ulaşılamayan durumları sil.

## Pumping Lemma
- Bir dilin düzenli OLMADIĞINI göstermek için.
- Örnek: `a^n b^n` düzenli değil.

## Kontrol et
- "kleene teoremi ile ilgili bir şey vardı tam yazamadım" - Notta bilgi eksik.
- "table filling?? minimizasyon için olabilir, bakılacak" - Bilgi net değil, teyit edilmeli.
