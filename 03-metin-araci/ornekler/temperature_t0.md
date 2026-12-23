## DFA (Deterministic Finite Automaton)
- Her durumda her sembol için tek geçiş var.
- Epsilon geçişi yok.
- `dfa = (Q, Σ, δ, q0, F)`
- Kelime F'deki bir durumda biterse kabul.
- NFA ile aynı dil sınıfını tanır, güç farkı yok.

## NFA (Nondeterministic Finite Automaton)
- Bir durumda birden fazla geçiş olabilir.
- Epsilon geçişi olabiliyor.
- DFA ile aynı dil sınıfını tanır, güç farkı yok.

## Regex (Regular Expression)
- Düzenli dil: regex ile yazılabilen dil.
- `*`: Sıfır veya daha fazla tekrar.
- `|`: Veya.
- Örnek: `(a|b)*abb` sonu abb ile biten stringler.

## Dönüşümler ve Yöntemler
- NFA'dan DFA'ya çevirme: Alt küme yöntemi (subset construction).
- Alt küme yönteminde n durumlu NFA -> en fazla `2^n` durumlu DFA.
- Regex'ten NFA'ya: Thompson yöntemi.

## DFA Minimizasyonu
- Ayırt edilemeyen durumlar birleştirilir.
- Minimizasyondan önce ulaşılamayan durumları sil.

## Pumping Lemma
- Bir dilin düzenli OLMADIĞINI göstermek için.
- Örnek: `a^n b^n` düzenli değil.

## Kontrol et
- "kleene teoremi ile ilgili bir şey vardı tam yazamadım" - Notta eksik bilgi.
- "table filling?? minimizasyon için olabilir, bakılacak" - Notta belirsiz ifade.
