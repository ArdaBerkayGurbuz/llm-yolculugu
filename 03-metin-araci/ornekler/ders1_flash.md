## Veri Yapıları - BST (Binary Search Tree)
- Kural: Her düğüm için sol alt ağaçtaki tüm değerler düğümden küçük, sağ alt ağaçtaki tüm değerler düğümden büyüktür.
- (Sol < Kök < Sağ)

## Zaman Karmaşıklığı Tablosu
İşlem | Ortalama | En Kötü (Dengesiz)
---|---|---
Arama | `O(log n)` | `O(n)`
Ekleme | `O(log n)` | `O(n)`
Silme | `O(log n)` | `O(n)`
- Neden en kötü durum `O(n)`? Çünkü sayılar sıralı eklenirse ağaç bağlı listeye (linked list) dönüşür.

## Silme (Deletion)
- 1. Durum: Düğüm yaprak (leaf) ise, yani hiç çocuğu yoksa direkt silinir.
- 2. Durum: Silinecek düğümün tek çocuğu varsa, o düğüm silinir ve çocuğu doğrudan üst düğüme (parent) bağlanır.

## Örnek Ekleme
- Soru: 50, 30, 70, 20, 40 sırasıyla eklendiğinde:
- Adımlar: 50 kök olur. 30 < 50 sola, 70 > 50 sağa gider. 20, 30'un soluna; 40, 30'un sağına yerleşir.

## Örnek Dolaşma (Traversal) Çıktıları
- Ağaç: Kök 50, Sol 30, Sağ 70
- Inorder (Sol - Kök - Sağ): 30, 50, 70 -> Her zaman küçükten büyüğe sıralı verir!
- Preorder (Kök - Sol - Sağ): 50, 30, 70
- Postorder (Sol - Sağ - Kök): 30, 70, 50
