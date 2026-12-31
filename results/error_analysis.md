### İlişki sayısına göre doğruluk

| Model | Koşul | 2 ilişki | 3 ilişki | 4 ilişki |
|---|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 3/21 | 9/21 | 8/14 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 2/21 | 10/21 | 6/14 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 1/21 | 13/21 | 3/14 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 0/21 | 13/21 | 5/14 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 3/21 | 10/21 | 2/14 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 3/21 | 11/21 | 3/14 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 3/21 | 9/21 | 7/14 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 3/21 | 6/21 | 5/14 |

### Doğru cevabın türüne göre doğruluk

| Model | Koşul | Düz yön (kuzey, güney, doğu, batı) | Çapraz yön |
|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 2/28 | 18/28 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 3/28 | 15/28 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 1/28 | 16/28 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 1/28 | 17/28 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 0/28 | 15/28 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 1/28 | 16/28 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 2/28 | 17/28 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 1/28 | 13/28 |

### Son gerekli cümledeki yönü tekrarlama

Bu davranış 56 sorunun yalnızca 16 tanesinde doğru cevabı verir.

| Model | Koşul | Cevabı son gerekli cümledeki yönle aynı olan soru |
|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 23/56 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 36/56 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 15/56 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 17/56 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 18/56 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 32/56 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 34/56 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 30/56 |

### Eşleştirilmiş karşılaştırma

| Model | Karşılaştırma | Doğru → yanlış | Yanlış → doğru | p (McNemar, tam) |
|---|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean → tr_irrelevant | 6 | 4 | 0.754 |
| qwen2.5-7b-instruct-q4_k_m | en_clean → en_irrelevant | 1 | 2 | 1.000 |
| qwen2.5-7b-instruct-q4_k_m | en_clean → tr_clean | 6 | 9 | 0.607 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant → tr_irrelevant | 5 | 5 | 1.000 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean → tr_irrelevant | 4 | 6 | 0.754 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean → en_irrelevant | 7 | 2 | 0.180 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean → tr_clean | 12 | 8 | 0.503 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant → tr_irrelevant | 5 | 8 | 0.581 |

### Hata türleri (doğru yönle verilen yön arasındaki açı)

| Model | Koşul | 45° (komşu yön) | 90° | 135° | 180° (ters yön) | Geçersiz | Hata toplamı |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 20 | 8 | 7 | 1 | 0 | 36 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 20 | 10 | 6 | 2 | 0 | 38 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 16 | 11 | 11 | 1 | 0 | 39 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 21 | 8 | 6 | 1 | 2 | 38 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 20 | 13 | 8 | 0 | 0 | 41 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 25 | 8 | 4 | 2 | 0 | 39 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 24 | 8 | 5 | 0 | 0 | 37 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 28 | 7 | 7 | 0 | 0 | 42 |

### Modelin verdiği yönlerin dağılımı (doğrusu her yön için 7)

| Model | Koşul | N | S | E | W | NE | NW | SE | SW |
|---|---|---|---|---|---|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 4 | 0 | 2 | 1 | 16 | 16 | 10 | 7 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 7 | 3 | 6 | 0 | 12 | 14 | 5 | 9 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 1 | 0 | 0 | 0 | 24 | 6 | 0 | 25 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 0 | 0 | 1 | 0 | 20 | 9 | 0 | 24 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 0 | 0 | 0 | 0 | 31 | 6 | 13 | 6 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 2 | 3 | 2 | 0 | 25 | 9 | 8 | 7 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 6 | 0 | 4 | 1 | 4 | 13 | 4 | 24 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 7 | 3 | 1 | 2 | 0 | 16 | 2 | 25 |
