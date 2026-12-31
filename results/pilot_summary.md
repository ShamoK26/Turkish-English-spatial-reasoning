Doğru cevap dağılımı: {'N': 1, 'S': 1, 'E': 1, 'W': 1, 'NE': 1, 'NW': 1, 'SE': 1, 'SW': 1}. En sık etiketi hep seçmenin doğruluğu: 12.5%

| Model | Koşul | Doğru / toplam | Doğruluk | Geçersiz |
|---|---|---|---|---|
| qwen2.5-3b-instruct-q4_k_m | tr_clean | 0/8 | 0.0% | 2 |
| qwen2.5-3b-instruct-q4_k_m | tr_irrelevant | 0/8 | 0.0% | 1 |
| qwen2.5-3b-instruct-q4_k_m | en_clean | 1/8 | 12.5% | 0 |
| qwen2.5-3b-instruct-q4_k_m | en_irrelevant | 1/8 | 12.5% | 0 |
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 2/8 | 25.0% | 0 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 0/8 | 0.0% | 0 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 3/8 | 37.5% | 0 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 3/8 | 37.5% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 3/8 | 37.5% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 2/8 | 25.0% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 1/8 | 12.5% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 1/8 | 12.5% | 0 |

| Model | Karşılaştırma | Doğrudan yanlışa | Yanlıştan doğruya |
|---|---|---|---|
| qwen2.5-3b-instruct-q4_k_m | tr_clean → tr_irrelevant | - | - |
| qwen2.5-3b-instruct-q4_k_m | en_clean → en_irrelevant | - | - |
| qwen2.5-3b-instruct-q4_k_m | en_clean → tr_clean | pilot-004 | - |
| qwen2.5-7b-instruct-q4_k_m | tr_clean → tr_irrelevant | pilot-005, pilot-006 | - |
| qwen2.5-7b-instruct-q4_k_m | en_clean → en_irrelevant | - | - |
| qwen2.5-7b-instruct-q4_k_m | en_clean → tr_clean | pilot-008 | - |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean → tr_irrelevant | pilot-007 | - |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean → en_irrelevant | - | - |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean → tr_clean | pilot-006 | pilot-005, pilot-007, pilot-008 |
