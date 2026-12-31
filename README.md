# İlgisiz bilgi, dil modellerinin Türkçe ve İngilizce yön sorularındaki doğruluğunu etkiliyor mu?

**Hazırlayan:** Ahmet Şamil Kırkgöz · **Ders:** SEC 401.2 Artificial Intelligence, ALKÜ Bilgisayar Mühendisliği
**Video:** _bağlantı eklenecek_

## Özet
Bu çalışma, soruyla ilgisi olmayan iki cümle eklemenin dil modellerinin yön sorularındaki doğruluğunu değiştirip değiştirmediğini inceler. 56 temel durum dört koşulda yazıldı: Türkçe ve İngilizce, ilgisiz cümleli ve cümlesiz. Çok dilli Qwen2.5-7B ile Türkçeye uyarlanmış Turkish-Llama-8b modellerine toplam 448 soru soruldu. Doğruluk bütün koşullarda %25,0 ile %35,7 arasında kaldı. İlgisiz cümlelerin doğruluğu değiştirdiğine dair güvenilir bir kanıt bulunmadı. Asıl belirgin sonuç başka: iki model de cevabı çapraz bir yön olan soruların yarısından fazlasını bilirken, cevabı düz bir yön olan soruları neredeyse hiç bilemedi (127/224'e karşı 11/224).

## Araştırma sorusu
Soruyla ilgisi olmayan iki ilişki cümlesi eklemek modelin doğruluğunu değiştiriyor mu ve bu değişim Türkçe ile İngilizcede farklı mı?

## İlgili çalışmalar
- **StepGame** [1], metin üzerinden çok adımlı uzamsal akıl yürütmeyi ölçen bir veri kümesidir ve soruya ilgisiz bilgi de ekler. Bu projedeki soru üretme yaklaşımı ona dayanır.
- **SpaRC ve SpaRP** [2], büyük dil modellerinin uzamsal akıl yürütmede genel olarak zayıf kaldığını ve başarının model büyüdükçe arttığını bildirir.
- **GSM-IC** [3], matematik problemlerine ilgisiz bilgi eklendiğinde dil modellerinin kolayca yanıldığını gösterir. Bu proje benzer bir soruyu yön problemlerinde ve iki dilde sorar.

## Test kümesi ve yöntem
Her temel durum 2, 3 veya 4 adet tek karelik hareketten oluşur. Durumlar cümle olarak değil, `(Bora, SW, Burcu)` gibi yapılar olarak saklanır. `src/spatial.py` hareketleri toplayıp doğru yönü hesaplar; üst üste gelen, bağlantısız veya tam çapraz olmayan durumları reddeder. Sonra aynı durum dört biçimde yazılır:

| Koşul | Dil | İlgisiz iki cümle |
|---|---|---|
| `tr_clean` | Türkçe | yok |
| `tr_irrelevant` | Türkçe | var |
| `en_clean` | İngilizce | yok |
| `en_irrelevant` | İngilizce | var |

İlgisiz cümleler, sorulan kişilerle bağlantısı olmayan üç kişiyi anlatır ve gerekli cümlelerin arasına rastgele yerleştirilir. Doğru cevap değişmez. Sekiz yönün her biri tam 7 kez doğru cevaptır.

**Örnek (`pilot-004`), doğru cevap batı / west:**
> Bora, Burcu'nun bir kare güneybatısındadır. Ada, Bora'nın bir kare kuzeyindedir. Umut, Can'ın bir kare doğusundadır. Derya, Umut'un bir kare doğusundadır. Ada, Burcu'ya göre hangi yöndedir? Yalnızca yönün adını yaz. Seçenekler: kuzey, güney, doğu, batı, kuzeydoğu, kuzeybatı, güneydoğu, güneybatı.

> Bora is one square southwest of Burcu. Ada is one square north of Bora. Umut is one square east of Can. Derya is one square east of Umut. In which direction is Ada from Burcu? Write only the direction. Options: north, south, east, west, northeast, northwest, southeast, southwest.

Bu örnekte Umut, Can ve Derya ile ilgili iki cümle ilgisizdir.

**Denetim:** `tests/` içindeki testler ders sitesindeki örnekleri çözer, geçersiz durumların reddedildiğini, Türkçe ekleri ve puanlamayı sınar. Ayrı bir test, Türkçe ve İngilizce cümleleri yeniden yapıya çevirip ikisinin aynı bilgiyi verdiğini doğrular.

**Pilot:** Deneyden önce 8 ayrı durumla pilot yapıldı ([sonuçlar](results/pilot_summary.md)). Puanlama kuralının "güneydir" biçimini tanımadığı görüldü ve düzeltildi. Qwen2.5-3B, doğruluğu 0/8 ile 1/8 arasında kaldığı için asıl deneye alınmadı. Bundan sonra sorular, istemler, ayarlar ve puanlama değiştirilmedi.

## Modeller, istem, ayarlar ve puanlama
| | Qwen2.5-7B-Instruct | Turkish-Llama-8b-Instruct-v0.1 |
|---|---|---|
| Tür | Çok dilli | Türkçeye uyarlanmış (YTÜ COSMOS) |
| Sürüm | Q4_K_M GGUF | Q4_K_M GGUF |
| Kaynak | Docker Hub `ai/qwen2.5:7B-Q4_K_M` | Hugging Face `ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1-GGUF` |
| SHA-256 (ilk 12) | `7848e617403f` | `e483f791cf67` |

- **Erişim:** İki model de llama-cpp-python 0.3.38 sunucusuyla, yalnızca işlemci kullanılarak çalıştırıldı.
- **Ayarlar:** temperature 0, seed 401, en fazla 64 token, bağlam 2048 token, sistem istemi yok.
- **İstem:** Cümleler, ardından "Yalnızca yönün adını yaz." yönergesi ve sekiz seçenek. İstemlerin tamamı [`data/full.jsonl`](data/full.jsonl) içindedir.
- **Puanlama:** Kurallar [`src/score.py`](src/score.py) dosyasının başındadır. Tam kelime eşleşmesi aranır, yani `kuzeybatı` içindeki `kuzey` sayılmaz. Hiç yön içermeyen veya birden fazla yön içeren cevap geçersizdir; toplamda kalır ve yanlış sayılır.
- **Yarıda kesilme:** Qwen çalışırken sunucu kapandı ve 19 soru cevapsız kaldı. Yalnızca bu 19 soru aynı ayarlarla yeniden soruldu. Alınmış hiçbir cevap yeniden sorulmadı veya değiştirilmedi.

## Sonuçlar
![Model ve koşula göre doğruluk](results/accuracy.svg)

Doğru cevap dağılımı: {'N': 7, 'S': 7, 'E': 7, 'W': 7, 'NE': 7, 'NW': 7, 'SE': 7, 'SW': 7}. En sık etiketi hep seçmenin doğruluğu: 12.5%

| Model | Koşul | Doğru / toplam | Doğruluk | Geçersiz |
|---|---|---|---|---|
| Qwen2.5-7B | tr_clean | 20/56 | 35.7% | 0 |
| Qwen2.5-7B | tr_irrelevant | 18/56 | 32.1% | 0 |
| Qwen2.5-7B | en_clean | 17/56 | 30.4% | 0 |
| Qwen2.5-7B | en_irrelevant | 18/56 | 32.1% | 2 |
| Turkish-Llama-8b | tr_clean | 15/56 | 26.8% | 0 |
| Turkish-Llama-8b | tr_irrelevant | 17/56 | 30.4% | 0 |
| Turkish-Llama-8b | en_clean | 19/56 | 33.9% | 0 |
| Turkish-Llama-8b | en_irrelevant | 14/56 | 25.0% | 0 |

**İlgisiz cümlelerin etkisi.** Aynı 56 durum eşleştirilerek karşılaştırıldı:

| Model | Dil | Doğru → yanlış | Yanlış → doğru | p (McNemar) |
|---|---|---|---|---|
| Qwen2.5-7B | Türkçe | 6 | 4 | 0,754 |
| Qwen2.5-7B | İngilizce | 1 | 2 | 1,000 |
| Turkish-Llama-8b | Türkçe | 4 | 6 | 0,754 |
| Turkish-Llama-8b | İngilizce | 7 | 2 | 0,180 |

Hiçbir fark istatistiksel olarak anlamlı değildir. En büyük düşüş Turkish-Llama'nın İngilizce sorularındadır (19/56'dan 14/56'ya), ama bu da rastlantıyla açıklanabilir. Türkçe ile İngilizce arasındaki farklar da anlamlı değildir (bütün p değerleri 0,5'in üstünde). Hangi soruların değiştiği [`results/summary.md`](results/summary.md) içinde listelenmiştir.

**Bu doğruluk ne kadar iyi?** Rastgele tahmin %12,5 verir ve modeller bunun üstündedir. Ama hiç hesap yapmadan yalnızca son gerekli cümledeki yönü tekrarlamak 16/56 (%28,6) verir. Modellerin başarısı bu basit kısayolun düzeyindedir, bu yüzden adımları gerçekten birleştirdikleri söylenemez.

## Hata analizi
Bütün tablolar [`results/error_analysis.md`](results/error_analysis.md) dosyasındadır. Aşağıdaki gözlemler sonuçlar görüldükten sonra yapılmıştır, önceden kurulmuş hipotezler değildir.

**1. Düz yönler neredeyse hiç bilinemiyor.** Dört koşulun toplamında cevabı çapraz olan sorularda 127/224 doğru, cevabı düz olan sorularda 11/224 doğru vardır. Modeller sorudan bağımsız olarak çapraz yön söylemeye yatkındır. Örneğin Qwen, temiz İngilizce 56 sorunun 49'una yalnızca "northeast" veya "southwest" dedi.
> `full-001`: Deniz, Elif'in bir kare kuzeyindedir. Derya, Deniz'in bir kare kuzeyindedir. Doğru cevap **kuzey**. Türkçe sürümde Qwen "kuzeybatı", Turkish-Llama "kuzeydoğu" dedi.

**2. Hataların çoğu komşu yönedir.** 310 hatanın 174'ü doğru yönden 45° sapmıştır (kuzey yerine kuzeydoğu gibi). Tam ters yön yalnızca 7 kez söylendi. Modeller genel tarafı çoğu zaman yakalıyor, iki eksenden birini yanlış hesaplıyor.

**3. Türkçede ilgisiz cümle, son gerekli cümleyi tekrarlamayı artırıyor olabilir.** Cevabı son gerekli cümledeki yönle aynı olan soru sayısı Qwen'de 23'ten 36'ya, Turkish-Llama'da 18'den 32'ye çıktı. İngilizcede benzer bir artış yoktur (15'ten 17'ye ve 34'ten 30'a). Yani doğruluk değişmese de cevap verme biçimi değişmiş olabilir. Bunu doğrulamak için yeni bir deney gerekir.

**4. Geçersiz cevaplar.** 448 cevabın 2'si geçersizdir. Qwen iki kez var olmayan "souththeast" kelimesini yazdı (`full-007`, `full-039`). İkisinin de doğru cevabı southeast idi. Kural gereği yanlış sayıldılar; doğru sayılsalardı o koşul 18/56 yerine 20/56 olurdu ve sonuç değişmezdi.

## Sonuç
İki modelde ve iki dilde, ilgisiz iki cümlenin doğruluğu değiştirdiğine dair güvenilir kanıt bulunmadı. Bu, etkinin olmadığını kanıtlamaz: doğruluk zaten düşüktür ve 56 soru küçük farkları göstermeye yetmez. Türkçeye uyarlanmış model de Türkçede üstünlük göstermedi. Modeller bu soruları adım adım çözmekten çok, çapraz yön söyleme gibi yüzeysel eğilimlerle cevaplıyor görünüyor.

## Sınırlılıklar
- Koşul başına 56 soru vardır. Bu sayı büyük farkları gösterir, küçük farkları güvenle ayırt etmeye yetmez.
- Modellerin yalnızca yönü yazması istendi. Adım adım düşünmelerine izin verilseydi sonuç farklı olabilirdi.
- Yalnızca küçük, 4 bite sıkıştırılmış iki model denendi. Sonuçlar daha büyük modellere genellenemez.
- Etiketler dengelidir, ama ilişki sayısı cevap türüyle dengelenmedi: 2 ilişkili 21 sorunun 14'ünün cevabı düz yöndür, 3 ilişkililerde bu sayı 7'dir. Bu yüzden "ilişki sayısı arttıkça ne oluyor" sorusu bu veriyle cevaplanamaz.
- İngilizce sorularda da Türkçe isimler kullanıldı.
- Turkish-Llama'nın model sayfasında önerilen sistem istemi, iki model aynı koşulda olsun diye kullanılmadı.

## Yapay zekâ kullanım beyanı
Bu projede Anthropic'in Claude asistanı yoğun biçimde kullanıldı. Araştırma sorusunun önerilmesi, soru üretme, puanlama ve analiz kodunun yazılması, deneyin çalıştırılması ve bu raporun taslağı Claude ile yapıldı. Claude değerlendirilen modellerden biri değildir ve cevapları puanlamadı; puanlamayı sabit kurallı program yaptı.

## Yeniden çalıştırma
Python 3.10 veya üstü yeterlidir, ek paket gerekmez.
```bash
python -m unittest discover tests
python src/generate.py --n 56 --seed 2026 --prefix full --out data/full.jsonl
python src/score.py --cases data/full.jsonl results/raw/full-*.jsonl
python src/analyze.py --cases data/full.jsonl
```
Bu komutlar kayıtlı cevaplardan bütün tabloları yeniden üretir. Modellere yeniden sormak için (işlemcide model başına yaklaşık 15 dakika sürdü):
```bash
pip install "llama-cpp-python[server]==0.3.38"
python -m llama_cpp.server --model MODEL.gguf --model_alias MODEL_ADI --n_ctx 2048 --port 8098
python src/run_model.py --model MODEL_ADI --base-url http://localhost:8098/v1 --cases data/full.jsonl --out results/raw/full-MODEL_ADI.jsonl
```

| Yer | İçerik |
|---|---|
| [`PLAN.md`](PLAN.md) | Proje planı |
| `data/` | Yapısal durumlar, doğru cevaplar, Türkçe ve İngilizce sürümler |
| `src/` | Cevap programı, soru üretici, model çalıştırıcı, puanlama, analiz |
| `results/raw/` | Modellerin düzenlenmemiş ham cevapları |
| `results/` | Puanlanmış sonuçlar, tablolar, grafik |

## Kaynaklar
1. Shi, Z., Zhang, Q., Lipani, A. (2022). StepGame: A New Benchmark for Robust Multi-Hop Spatial Reasoning in Texts. AAAI. https://doi.org/10.1609/aaai.v36i10.21383
2. Rizvi, M. I. H., Zhu, X., Gurevych, I. (2024). SpaRC and SpaRP: Spatial Reasoning Characterization and Path Generation for Understanding Spatial Reasoning Capability of Large Language Models. ACL. https://aclanthology.org/2024.acl-long.261/
3. Shi, F., vd. (2023). Large Language Models Can Be Easily Distracted by Irrelevant Context. ICML. https://proceedings.mlr.press/v202/shi23a
