# Proje planı

## Grup
Ahmet Şamil Kırkgöz

## Proje
- **Seçilen proje:** Proje 1, Spatial reasoning
- **Çalışma başlığı:** İlgisiz bilgi, dil modellerinin Türkçe ve İngilizce yön sorularındaki doğruluğunu etkiliyor mu?

## Araştırma sorusu
Soruyla ilgisi olmayan iki ilişki cümlesi eklemek modelin doğruluğunu değiştiriyor mu ve bu değişim Türkçe ile İngilizcede farklı mı?

## Temel problem (yapısal biçim)
```
ilişkiler : (Bora, SW, Burcu), (Ada, N, Bora)
soru      : Ada, Burcu'ya göre nerede?
cevap     : W  (batı / west)
```
`(A, SW, B)`, "A, B'nin bir kare güneybatısındadır" demektir.

## Karşılaştırılan koşullar
| | Koşul | Ne değişiyor? | Ne aynı kalıyor? |
|---|---|---|---|
| 1 | `tr_clean` | Temel sürüm, Türkçe | Temel durum, soru, doğru cevap |
| 2 | `tr_irrelevant` | 1'e iki ilgisiz ilişki eklenir | Dil, gerekli ilişkiler ve sıraları |
| 3 | `en_clean` | Temel sürüm, İngilizce | 1 ile aynı bilgiler |
| 4 | `en_irrelevant` | 3'e aynı iki ilgisiz ilişki eklenir | 2 ile aynı bilgiler ve sıra |

## Modeller
| Model ve sürüm | Tür | Erişim |
|---|---|---|
| Qwen2.5-7B-Instruct (Q4_K_M) | Çok dilli | Yerel |
| ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1 (Q4_K_M) | Türkçeye uyarlanmış | Yerel |

## Test kümesi ve puanlama
- **Planlanan temel durum sayısı:** 56 (en az 50 isteniyor; 56 ile her yön tam 7 kez doğru cevap olur)
- **Koşul sayısı:** 4, yani model başına 224 soru
- **Doğru cevap nasıl hesaplanıyor?** `src/spatial.py` tek karelik hareketleri toplar. Üst üste gelen, bağlantısız veya tam çapraz olmayan durumları reddeder.
- **Türkçe ve İngilizce eşitliği nasıl denetleniyor?** İki sürüm aynı yapıdan üretilir. Test, cümleleri geri okuyup iki dilin de aynı ilişkileri verdiğini doğrular.
- **Cevaplar nasıl puanlanıyor?** `src/score.py` içindeki kuralla: tam kelime eşleşmesi, tek yön, sorunun dilinde. Diğerleri geçersizdir, toplamda kalır ve yanlış sayılır.
- **Etiket dağılımı nasıl denetleniyor?** Üretici sekiz yönü sırayla hedefler. Dağılım her sonuç tablosunun üstüne yazılır.

## Planlanan sonuç tablosu
| Model | Koşul | Doğru / toplam | Doğruluk | Geçersiz |
|---|---|---|---|---|
| Qwen2.5-7B | tr_clean | | | |
| Qwen2.5-7B | tr_irrelevant | | | |
| Qwen2.5-7B | en_clean | | | |
| Qwen2.5-7B | en_irrelevant | | | |
| Turkish-Llama-8b | _(aynı dört koşul)_ | | | |

## Tam bir örnek (`pilot-004`)
- **Türkçe:** Bora, Burcu'nun bir kare güneybatısındadır. Ada, Bora'nın bir kare kuzeyindedir. Ada, Burcu'ya göre hangi yöndedir? Yalnızca yönün adını yaz. Seçenekler: kuzey, güney, doğu, batı, kuzeydoğu, kuzeybatı, güneydoğu, güneybatı.
- **İngilizce:** Bora is one square southwest of Burcu. Ada is one square north of Bora. In which direction is Ada from Burcu? Write only the direction. Options: north, south, east, west, northeast, northwest, southeast, southwest.
- **Türkçe, ilgisiz bilgiyle:** Bora, Burcu'nun bir kare güneybatısındadır. Ada, Bora'nın bir kare kuzeyindedir. Umut, Can'ın bir kare doğusundadır. Derya, Umut'un bir kare doğusundadır. Ada, Burcu'ya göre hangi yöndedir? Yalnızca yönün adını yaz. Seçenekler: kuzey, güney, doğu, batı, kuzeydoğu, kuzeybatı, güneydoğu, güneybatı.
- **İngilizce, ilgisiz bilgiyle:** Bora is one square southwest of Burcu. Ada is one square north of Bora. Umut is one square east of Can. Derya is one square east of Umut. In which direction is Ada from Burcu? Write only the direction. Options: north, south, east, west, northeast, northwest, southeast, southwest.
- **Doğru cevap:** batı / west
