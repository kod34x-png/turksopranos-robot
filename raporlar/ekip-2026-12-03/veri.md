# türksopranos — Veri Denetimi (3 Aralık 2026)

Kaynak: `/home/claude/turksopranos-robot`. Depo yalnız okundu. Tablo: `reels.csv` (38 Reel, 49 sütun).
Betikler (yeniden çalıştırmak için): `/home/claude/ekip/veri_scripts/kur.py`, `analiz.py`, ham çıktı `analiz_cikti.txt`.

**Analiz kümesi:** Sokak Dersi #1–#32. Bu Reel'lerin hepsi en az 94 saatlik (n=32).
- "Patlama" ölçütü: en yüksek views ≥1.000. Bu kümede 7 Reel patladı (%22): #1, #6, #7, #9, #15, #22, #32.
- #33, #34 ve #35 henüz olgunlaşmadı. Yaşları sırasıyla 47, 23 ve 21 saat.
- Patlayan Reel'ler 1.000 izlenmeye 7 ile 36 saat arasında ulaştı. Bu yüzden 72 saatten genç Reel'ler testlere alınmadı.
- Kabadayı Girseydi #2 ve #3 ile "Cry, Universe" tabloda duruyor ama testlere girmedi.
- Kanıt gücü şöyle etiketlendi: p<0,01 ve sonradan seçilmemiş → güçlü; p<0,05 → orta; daha yüksek p ya da sonradan kurulmuş hipotez → zayıf. Yaklaşık 15 test yapıldı. Tek başına p≈0,05 bir sonucun %50'si şansla çıkabilir.

---

## En önemli 5 bulgu

**1. Patlamayı açıklayan sağlam bir özellik yok. Dağılım iki uçlu ve büyük ölçüde rastgele görünüyor.** (n=32, 7 patlama)
- Patlamayan Reel'lerin ortancası 160 izlenme. Patlayanlar 1.427 ile 3.366 arasında. Arada neredeyse hiç Reel yok: yalnız #26 (721).
- Bu özelliklerin hiçbiri p<0,1 vermedi: biçim, ses, ASMR, süre, kelime sayısı, satır sayısı, gün, yayın saati, ilk kare tipi.
- **Kanıt: güçlü bir "etki yok" kanıtı değil.** Örneklem bu kadar küçükken orta büyüklükteki etkiler de görünmez.

**2. İlk kare: patlayan 7 Reel'in 7'si de öğüt cümlesiyle açılıyor. Ama öğüt zaten varsayılan biçim.** (n=32)
- Öğütle açılan Reel'ler: 7/24 patladı. Gündemle açılanlar: 0/7. Fisher p=0,16. **Kanıt: zayıf.**
- Öğütlerin alt tipleri:
  - "çerçeve" ("X zayıflık değil" türü): 3/14
  - "emir" ("Düştüğünde etrafına bakma"): 2/3
  - "tespit": 2/5
  - Alt tipler arası fark için p=0,20. **Kanıt: zayıf.**
- İtirafla açılan ilk kare yalnız #34 ve #35'te var. İkisi de olgunlaşmadı, test edilemez.
- K31'deki hatanın sayısal teyidi:
  - Açıklama (caption) ilk satırı itiraf olan Reel'ler: 6/22 patladı. Diğerleri: 1/9. p=0,53.
  - Açıklamaların neredeyse hepsi itiraf. Bu yüzden ayırt edici olamaz.
  - K32'nin geri alma kararı doğru.

**3. "Gündem" ve "Özgür klon sesi" birbirinden ayrılamıyor. "Klon ses tutmadı" sonucu bu veriden çıkarılamaz.** (n=7)
- Gündem Reel'leri (#24, #26–#31): 0/7 patladı, ortanca 168. Diğerleri: 7/25. Gündem için p=0,30, klon ses için p=0,15. **Kanıt: zayıf.**
- Klonla okunan 7 Reel'in 7'si de gündem Reel'i. İki değişken tamamen iç içe.
- Klon sesi gündem dışı bir metinde hiç denenmedi.

**4. Takipçinin büyük kısmı 4 patlama penceresinden geldi. Patlayan her Reel takip getirmedi.** (hesap düzeyi veri, n=4–5 pencere)
- Takipçi 3'ten 46'ya çıktı (+43). Bunun yaklaşık 39'u dört pencerede geldi:

| Pencere | İzlenme | Takip | 1.000 izlenme başına |
|---|---|---|---|
| #6 + #7 + #9 (2–6 Kas) | ~6.500 | +11 | ~1,7 |
| KG #2 (7–8 Kas; #11 ile aynı pencere) | 1.587 | +7 | ~4,4 |
| #22 (18–19 Kas) | 1.477 | +10 | ~6,8 |
| #32 (28–30 Kas; 29'unda yayın yoktu) | 1.544 | +11 | ~7,1 |
| **#15 (11 Kas, 16:36)** | **1.543** | **0** | **0** |

- Son iki patlama (#22, #32) erken patlamalara göre izlenme başına 4 kat fazla takip getirmiş görünüyor. n=2 olduğu için **kanıt zayıf**.
- Reel başına takip verisi hiç yok. `takip.py` "follows" ve "profile_visits" metriklerini istiyor ama 185 ölçümün hiçbirinde dönmedi.
- Bu nedenle tablodaki eşleştirme yalnız zamana dayanıyor. Ölçümlerin seyrek olduğu günlerde (2–9 Kas) iki Reel aynı pencereye düşüyor.

**5. Zaman içinde düşüş işareti var ama kanıt zayıf.** (ilk 2 hafta n=14, son 2 hafta n=13, bunların 10'u olgun)

| | İlk 2 hafta (28 Eki–10 Kas) | Son 2 hafta (19 Kas–2 Ara) | p |
|---|---|---|---|
| Patlama | 4/14 | 1/10 olgun | Fisher 0,36 |
| İlk 30 saatte ortanca izlenme | 161 | 122 | Mann-Whitney 0,115 |
| Ortalama izlenme süresi | 4,2 sn | 4,1 sn | 1,0 |

- **Kanıt: zayıf.** Bu düşüşün bir kısmı 7 gündem Reel'inden geliyor olabilir.
- #33–#35 (yaşları 21–47 saat) 54–190 izlenmede, beğenileri 0. Bunu izlemek gerekiyor ama hüküm için erken.

---

## Diğer test sonuçları

Hepsi n=32 içinde. Hepsinde kanıt zayıf.

| Özellik | Sonuç | p |
|---|---|---|
| Tema "yeniden başlama" | 4/6, diğerleri 3/26 | 0,012 |
| K17 temaları | 7/13, diğerleri 0/19 | 0,001 |
| Biçim: yazılı / harman | 5/18 / 2/14 | 0,43 |
| Ses (5 grup) | — | perm. 0,58 |
| Ses: Ahmet herhangi | 3/9, diğerleri 4/23 | 0,37 |
| ASMR (yalnız harman #19–#32, #25 hariç) | 0/6, ASMR'siz 2/7 | 0,46 |
| Süre (patlayan / diğer ortanca) | 20,1 / 16,9 sn | MW 0,52 |
| Kelime sayısı (ortanca) | 23 / 23 | 0,95 |
| İlk kare kelime sayısı | 4 / 4 | 0,89 |
| Gün (7 grup) | Çarşamba 3/5; Cuma ve Pazar 0 | perm. 0,36 |
| Hafta sonu | 1/9 | 0,64 |
| 16:35 denemesi (#15–#18) | 1/4 | 1,0 |
| Ortalama izlenme süresi | patlayan 4,9 sn, diğer 4,1 sn | 0,065 |

Tablodaki satırların notları:
- **Tema satırları:** Görünüşte tek anlamlı sonuç bunlar, ama döngüsel. K17'nin tema listesi 22 Kasım'da patlayan Reel'lere bakılarak kuruldu. Tema etiketlerini de ben, sonuçları görerek koydum.
  - K17'den sonra yayınlanan ve olgunlaşan K17 temalı Reel'lerde sonuç 1/3: #32 patladı, #26 ve #33 patlamadı.
  - **Kanıt: zayıf. Bu bir hipotez, doğrulanmış bulgu değil.**
- **ASMR satırı:** ASMR'li Reel'lerin ortancası 285 izlenme, ASMR'sizlerin 512. Log izlenme farkı için perm. p=0,27. K19'daki "varsayılan kapalı" kararıyla çelişmiyor.
- **Süre satırı:** Süre biçimle iç içe. Yazılı Reel'ler 16,5–24,8 sn, harman Reel'ler 11,4–19,9 sn.
- **İzlenme süresi satırı:** #32'nin 8,1 sn'lik değeri bu farkı tek başına büyütüyor.
- Taban seviye (patlamayan Reel'lerin ortancası):

| Grup | Ortanca | n |
|---|---|---|
| Yazılı | 158 | 13 |
| Harman + Ahmet sesi | 454 | 4 |
| Gündem / klon | 149 | — |

  Yazılı ile harman+Ahmet arasında MW p=0,16. Harman+Ahmet tabanı daha yüksek görünüyor ama yalnız 4 Reel var. **Kanıt: zayıf.**

**İlk kare tipi kuralı:**
- Sınıflandırma `takvim[no].reel[0][0]` metnine göre yapıldı ve şu sırayla uygulandı:
  - `bicim=hazir_video` → **diğer**
  - Metin "?" ile bitiyorsa → **soru**
  - Takvimde `gundem` alanı varsa → **gündem**
  - Birinci tekil şahıs varsa ("ben", "-dım", "-acağım") → **itiraf/anlatı**
  - Geri kalanı → **öğüt**
- Öğüt alt tipleri:
  - **çerçeve:** değil, gelmez, küçültmez, tanımlamaz gibi kalıplar
  - **emir:** emir kipi
  - **yarım:** "..." ile biten ve 2. karede devam eden cümle
  - **tespit:** geri kalanı
- Tema etiketleri tek kişinin (benim) elle kodlaması. CSV'de görülebilir ve itiraz edilebilir.

---

## Alanlar gerçekte ne? (koddan doğrulandı)

| Alan | Gerçek anlamı | Kaynak |
|---|---|---|
| `istatistik.json → icerik[].ilk_satir` | **Açıklamanın (caption) ilk satırı**, ilk 80 karakter. Videonun ilk karesi DEĞİL. | `istatistik.py` 44: `caption.split("\n")[0][:80]` |
| `takvim.json → reel[0][0]` | Videonun ilk karesindeki yazı. Harman biçimde aynı zamanda ilk seslendirilen satır. Kapak yazısı da bu. | `uret.py` `kapak()`, `reel()`, `reel_harman()` |
| `istatistik → begeni`, `yorum` | `like_count`, `comments_count` (medya alanı, birikimli) | `istatistik.py` |
| `views, reach, saved, shares, total_interactions` | Media insights, ömür boyu birikimli | aynı |
| `ig_reels_avg_watch_time` | **milisaniye** cinsinden (CSV'de saniyeye çevrildi) | API |
| `istatistik → hesap.son_gun` | Hesabın son 1 günlük reach/views değeri (`period=day`) | aynı |
| `yayinlanan.json → zaman` | sonuc.json'un yazıldığı an. Çoğu gün hikâyeden sonra, ~22:35 TR. **Reel'in yayın anı değil.** Reel anı `istatistik → icerik.zaman` alanında. | `yayinla.py` son satırlar |
| `medya/<tarih>-meta.json → bicim, asmr, sure` | Gerçek üretim sonucu. Harman başarısız olursa yazılı biçime düşer ve bu buraya yazılır. | `uret.py` `__main__` |
| `meta.json → ses` | **Her zaman ortam değişkeni HARMAN_SES değeri (Ahmet).** `hazir_ses` ile Özgür'ün klonu kullanıldığında da Ahmet yazıyor. | `uret.py` `reel_harman()` |
| Gerçek ses türü | Harman biçimde: `takvim.hazir_ses=true` ve `medya/ses/<tarih>/s*.wav` varsa Özgür klonu (tüm satırlar), yoksa Ahmet (tüm satırlar). Yazılı biçimde: `takvim.ses=true` ise Ahmet yalnız ilk satırı okur, değilse yalnız müzik var. | `uret.py` |
| ASMR | Harman'da `takvim.asmr` alanı; alan yoksa tek numaralı Reel'lerde açık. Yazılı biçimde ASMR yok. | `uret.py` 515 |
| Biçim | Takvimde alan yoksa varsayılan "harman". Harman 15 Kasım'da başladı. #1–#18 için meta.json yok, bu Reel'ler yazılı biçim (çıkarım). | K6, `uret.py` |
| `takip_saatlik.json` | Her ölçümde yalnız **en son Reel**: reach, views ve 30 Kasım'dan itibaren likes/saved/shares/izlenme süresi. Bir de hesap takipçi sayısı. | `takip.py` |
| `takip_dongu.txt` | Son döngünün tarihi (tekrar çalışmayı engeller) | `takip-dongu.yml` |

---

## Veri kalitesi sorunları

1. **Alan karışıklığı:** `ilk_satir` caption'dan geliyor. K31 bu yüzden yanlış karar verdi. İlk kare metni istatistikte hiç saklanmıyor.
2. **İlk 30 medya sınırı:** `istatistik.py` medyayı `limit=30` ile, sayfalama yapmadan çekiyor.
   - 25 Kasım'dan beri en eski medyalar ölçülmüyor.
   - Örneğin #1'in son ölçümü 24 Kasım'da.
   - Eski Reel'lerin rakamları o günde donmuş durumda. Fark muhtemelen küçük ama bilinmiyor.
3. **API engeli:** 29 Ekim 22:26 ile 30 Ekim 18:51 arasında 4 ölçüm boş ("API access blocked").
4. **Seyrek ölçüm:**
   - İstatistik cron'u 23:30 TR için kurulu, ama gerçek çalışma 00:30 ile 07:53 arasında değişiyor. Günde tek ölçüm alınıyor.
   - 15–21 Kasım arasında takip ölçeri neredeyse hiç çalışmadı: günde 1–2 ölçüm (K13).
   - 3 Aralık için henüz istatistik ölçümü yok.
5. **Reel başına takip yok:** `follows` ve `profile_visits` 185 ölçümde 0 kez döndü. Hata `except: pass` ile sessizce yutuluyor.
   - API bu metrikleri Reel için vermiyor gibi görünüyor.
   - Bu yüzden takip eşleştirmesi yalnız zamana dayanıyor.
6. **yayinlanan.json kayıtları:**
   - #1 ve #2'nin `reel_id` değeri "elle_teyit" ve "elle_ozgur" yazıyor. Gerçek ID'leri istatistikten zaman eşleştirmesiyle buldum: #1 = 18013082354989067, #2 = 18003824471808394.
   - Bir kayıtta tarih ve no yok: `{"hata": "yayın adımı çalışmadı"}`.
   - `zaman` alanı Reel'in yayın anı değil.
7. **#2 elle ve açıklamasız atıldı.** Depodaki mp4 ile yayınlanan video aynı olmayabilir.
8. **meta.json'daki ses alanı yanlış:** #24 ve #26–#31'de (7 Reel) gerçekte Özgür'ün klonu kullanıldı ama dosyada Ahmet yazıyor.
9. **Karar ile kod uyuşmuyor:** K24'te "Ahmet sesi yalnız ilk satır" yazıyor. Harman kodu ise tüm satırları seslendiriyor. Hangisinin istendiği netleştirilmeli.
10. **Yinelenen ölçümler:** `takip_saatlik.json`'da aynı zaman damgasıyla 6 çift kayıt var. Aynı anda çalışan iki tur bunu yapıyor.
11. **Hikâye performansı hiç ölçülmüyor.** `/me/media` hikâyeleri döndürmüyor ve hikâye insights'ı yalnız 24 saat boyunca alınabiliyor.
12. **Sayfa dışı içerik:** 11 Kasım'daki türkü Reel'i ("Cry, Universe") hesapta duruyor ve medya sayısına giriyor.
13. **Kabadayı Girseydi numaralandırması:** #1 hiç yayınlanmamış, seri #2'den başlıyor.
14. **Saat dilimleri karışık:** Medya zamanı UTC (+0000), ölçüm zamanı +03:00.
15. **Tema ve ilk kare tipi hiçbir yerde kayıtlı değil.** Elle kodlanmak zorunda kalındı.

---

## Robot neyi kaydetmeli? (öneri; koda dokunulmadı)

**1. Her ölçümde medya satırına eklenecek alanlar** (`istatistik.py` takvim/yayinlanan ile `reel_id` üzerinden eşleştirsin):
   - `no`, `seri` (Sokak Dersi / KG / diğer)
   - `ilk_kare_metni` = `takvim.reel[0][0]`
   - `ilk_kare_tipi`, `tema`: takvime elle girilecek alanlar; robot yalnız kopyalar
   - `bicim`, `ses_turu` (gerçek değer: "ahmet_tum", "ahmet_ilk", "ozgur_klon", "yok"), `asmr`, `sure_sn`, `satir_sayisi`, `kelime_sayisi`, `gundem`
   - `reel_yasi_saat`: ölçüm anı eksi yayın anı
   - `ilk_satir` alanının adı **`caption_ilk_satir`** olsun.
2. **Sayfalama:** `limit=30` kaldırılsın, `paging.next` izlensin. Ya da yalnız son 60 günün Reel'leri ölçülsün.
3. **meta.json:** `ses` alanına gerçekten kullanılan ses yazılsın. Hazır ses kullanılınca "ozgur_klon (hazir_ses)" gibi.
4. **yayinlanan.json:** `reel_yayin_zamani` ayrı bir alan olsun (Reel publish yanıtındaki an). Elle atılan Reel'lerin gerçek ID'si yazılsın. Tarihsiz hata kaydı temizlensin ya da tarihli yazılsın.
5. **takip.py:**
   - Dönmeyen metrikler için hata mesajı kaydedilsin. Sessiz `pass` olmasın.
   - Aynı dakikadaki ikinci ölçüm yazılmasın.
   - Takipçi sayısı her ölçümde zaten alınıyor. Buna ek olarak **son 3 Reel'in** views değeri yazılsın. Böylece geç patlayan bir Reel (#32 gibi) ile takip artışı aynı çizelgede görülür.
6. **Hikâye ölçümü:** Hikâye yayınlandıktan sonraki 24 saat içinde `hikaye_id` için insights alınsın (reach, replies, navigation).
7. **Etiket:** `ig_reels_avg_watch_time` için birim (ms) belirtilsin, ya da değer saniyeye çevrilip `ort_izlenme_sn` adıyla yazılsın.

---

## Önerilen sonraki adım (karar değil, test tasarımı)

- Tema hipotezini (K17, "yeniden başlama") ve ilk kare alt tipini ("emir" 2/3) önceden yazıp **sonraki 14 Reel'de** sınayın.
- Klon sesi gündem dışı, Ahmet'le aynı tipte metinlerde gün aşırı deneyin. Yalnız böyle denenirse ses etkisi gündemden ayrılabilir.
- Her olası patlamayı (gün başına yaklaşık %20) 72 saat sonra değerlendirin. Daha erken bakmayın: #15 ve #32 1.000 izlenmeye 33–36 saatte ulaştı.
