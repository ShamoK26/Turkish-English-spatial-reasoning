Doğru cevap dağılımı: {'N': 7, 'S': 7, 'E': 7, 'W': 7, 'NE': 7, 'NW': 7, 'SE': 7, 'SW': 7}. En sık etiketi hep seçmenin doğruluğu: 12.5%

| Model | Koşul | Doğru / toplam | Doğruluk | Geçersiz |
|---|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean | 20/56 | 35.7% | 0 |
| qwen2.5-7b-instruct-q4_k_m | tr_irrelevant | 18/56 | 32.1% | 0 |
| qwen2.5-7b-instruct-q4_k_m | en_clean | 17/56 | 30.4% | 0 |
| qwen2.5-7b-instruct-q4_k_m | en_irrelevant | 18/56 | 32.1% | 2 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean | 15/56 | 26.8% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_irrelevant | 17/56 | 30.4% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean | 19/56 | 33.9% | 0 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_irrelevant | 14/56 | 25.0% | 0 |

| Model | Karşılaştırma | Doğrudan yanlışa | Yanlıştan doğruya |
|---|---|---|---|
| qwen2.5-7b-instruct-q4_k_m | tr_clean → tr_irrelevant | full-003, full-013, full-014, full-030, full-047, full-054 | full-019, full-029, full-035, full-053 |
| qwen2.5-7b-instruct-q4_k_m | en_clean → en_irrelevant | full-001 | full-003, full-046 |
| qwen2.5-7b-instruct-q4_k_m | en_clean → tr_clean | full-001, full-008, full-022, full-029, full-048, full-053 | full-003, full-007, full-011, full-014, full-030, full-039, full-046, full-047, full-054 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | tr_clean → tr_irrelevant | full-015, full-031, full-032, full-053 | full-002, full-006, full-016, full-023, full-024, full-039 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean → en_irrelevant | full-005, full-011, full-023, full-029, full-035, full-048, full-055 | full-001, full-007 |
| turkish-llama-8b-instruct-v0.1-q4_k_m | en_clean → tr_clean | full-006, full-008, full-011, full-016, full-022, full-023, full-024, full-030, full-035, full-039, full-048, full-055 | full-007, full-013, full-015, full-021, full-031, full-037, full-045, full-053 |
