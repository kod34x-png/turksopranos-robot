# türksopranos — Platform Uzmanı Raporu (3 Aralık 2026)

Kanıt etiketleri: **[R]** = resmi kaynak (Meta/Instagram blogu, geliştirici dokümanı, Mosseri'nin kendi sözü), **[R-İ]** = resmi açıklama ama ikincil bir sitenin aktarımıyla okundu (asıl sayfa açılamadı ya da silinmişti), **[İ]** = ikincil (haber/SEO blogu), **[T]** = tahmin / kendi verimizden çıkarım, **[K]** = robotun kodu okunarak tespit edildi.

Robot kodu: `robot/yayinla.py`, `robot/uret.py`, `robot/yorum_ekle.py`, `robot/takip.py`, `robot/youtube_yukle.py`, `robot/kabadayi_yayinla.py`, `.github/workflows/*.yml`. Hiçbir dosya değiştirilmedi.

---

## 0. Kendi verimizden kısa tablo (durum/istatistik.json, 2 Aralık ölçümü) [K]

- Reel süreleri 11–20 sn (meta.json). Ortalama izlenme süresi (`ig_reels_avg_watch_time`) **2,4–8,1 sn**. Yani izleyicinin çoğu videonun ilk üçte birinde çıkıyor.
- 1.400+ izlenme alanların hepsi **birinci tekil şahıs, somut bir olayla** açılıyor: "Kırk yaşında yeniden başladım", "Bir gecede evimi kaybettim", "Bir kere sözümü yedim", "Üç kez sıfırdan başladım". En düşükler ise genel atasözü tadında: "Fırtına haber vererek gelir" (123), "Yiyemeyeceğiniz malı…" (125), "Kestirme yollar aradım" (54). **[T]** n≈30 olduğu için kesin değil ama desen tutarlı.
- En iyi Reel (#32, 28 Kasım): 1.544 izlenme, 8,1 sn ortalama izlenme, 32 beğeni, 6 kayıt. İzlenme süresi de en yüksek bu.
- Paylaşım (shares) neredeyse hep 0–2. Mosseri'nin en önemli saydığı sinyal tam da bu ve bizde en zayıf olan o.

---

## 1. 2026 itibarıyla Reels dağıtımı: resmi sinyaller, orijinallik, AI etiketi

### 1a. Sıralama sinyalleri
- **[R-İ]** Mosseri (Ocak 2025): *"The top three signals that matter most for ranking are watch time, likes and sends."* İçgörülerde de "average watch time, likes per reach, and sends per reach" metriklerine bakılmasını öneriyor. Aktaran: [Social Media Today, 22 Ocak 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/).
- **[R]** Küçük hesaplar için: Instagram, uygun içeriği takipçi sayısından bağımsız olarak önce küçük bir kitleye, etkileşim iyiyse daha geniş gruplara gösteren *"a new input to ranking that will give smaller creators more distribution"* özelliğini duyurdu. Kaynak: [Instagram Creators, 30 Nisan 2024](https://creators.instagram.com/blog/recommendations-and-originality).
- **[R-İ]** Mosseri: büyük erişim dalgalanmalarında *"it's probably more likely the world changed"*, yani sıralama sistemi değişmemiş olabilir. Kaynak: [SMT, 8 Nisan 2025](https://www.socialmediatoday.com/news/instagram-chief-answers-creator-questions/744813/).
- 2026'ya ait yeni bir resmi sinyal listesi bulamadım. Ocak 2025'teki üçlü (izlenme süresi, beğeni/erişim, gönderim/erişim) hâlâ bilinen en güncel resmi ifade. **Bilinmiyor:** sinyallerin 2026'daki ağırlıkları.

### 1b. Önerilme (recommendation) uygunluğu
Kaynak: [Instagram Creators, 2022, güncelleme 2023](https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators) **[R]**
- İlk 3 saniye: *"Pull the viewer in within the first 3 seconds."*
- Format: 9:16, yüksek çözünürlük, kenarlık yok, yazı ekranın çoğunu kaplamıyor, filigran yok.
- Yalnızca herkese açık hesaplar önerilir.
- Şiddet: *"may depict violence, such as people fighting"* olan içerik takip etmeyenlere önerilmez. Bu tür içeriği tekrar tekrar paylaşmak **tüm hesabı** önerilerden düşürebilir. Kabadayı/mafya temasında bu önemli bir risk (bkz. bölüm 4).
- Uzunluk: önerilmek için en fazla 3 dk **[R]** ([Creators, Ocak 2025](https://creators.instagram.com/blog/the-latest-with-instagram)). Bizim 11–20 sn'lik Reel'ler sorunsuz.

### 1c. Orijinallik kuralları
- **[R]** Nisan 2024: başkasının içeriğini anlamlı bir değişiklik yapmadan tekrar tekrar paylaşan "aggregator" hesaplar önerilerden çıkarılır. Kopyanın yerine önerilerde orijinal gösterilir ([Creators](https://creators.instagram.com/blog/recommendations-and-originality)).
- **[İ]** 30 Nisan 2026: kural fotoğraf ve karuselleri de kapsayacak şekilde genişletildi. Instagram'ın orijinal tanımı: kişinin kendi ürettiği veya kendi bakışını yansıtan içerik. Üçüncü taraf malzemeye mizah, yorum, özgün metin, kurgu ya da **seslendirme** eklemek orijinal sayılıyor. Filigran eklemek veya hız değiştirmek sayılmıyor ([TechCrunch](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/)).
- **Bizim durum [K]:** görüntüler kendi ürettiğimiz kabadayı kütüphanesinden, müzik `uret.py` içinde sentezleniyor, metin ve seslendirme bize ait. Tanıma göre **orijinal**. Kendi şablonumuzu tekrarlamakla ilgili resmi bir ceza bulamadım (**bilinmiyor**).
- **[R]** Facebook'ta (Mart 2026) durum farklı: *"Creators who are not adding substantial creative value will see their content deprioritized"*. "Narration-only" (yalnızca anlatım) videolar ve küçük düzenlemeler geri planda tutuluyor ([about.fb.com](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)). Facebook'a çapraz paylaşımda bunu göz önünde bulundurmak gerekiyor.

### 1d. AI etiketi kuralları
- **[R]** Meta: *"Meta may require an AI label when content has a photorealistic image or video, or realistic-sounding audio."* Etiketsiz paylaşmanın cezası: *"There may be penalties…"*. Ceza türü belirtilmemiş ([Meta Yardım](https://www.meta.com/en-gb/help/artificial-intelligence/1783222608822690/)). Fotogerçekçi kabadayı ve gerçekçi AI ses bu tanıma giriyor, yani gönderi etiketi **gerekli**.
- **Profil etiketi [İ, Instagram açıklamasının aktarımı]:** "AI creator" etiketinin adı 31 Ağustos 2026'da "AI-generated profile" oldu. Etiketi kullanan hesaplar için: *"Creators who voluntarily apply the label will not have their reach affected."* Yapay zekâ ile üretilmiş bir kişiyi öne çıkarıp etiket kullanmayan hesaplar ise Reels, Keşfet ve akış önerilerinde kısıtlanıyor ([TechRepublic](https://techrepublic.com/article/news-instagram-ai-generated-profile-label-recommendations/), [TechCrunch](https://techcrunch.com/2026/08/31/instagram-puts-new-limits-on-undisclosed-ai-profiles/)). Etiketin ilk sürümü için MediaPost şunu aktarıyor: etiketi açmak öneri algoritmasının dağıtımını değiştirmez ([MediaPost](https://www.mediapost.com/publications/article/414862/instagram-unveils-new-ai-creator-account-label.html)). **Sonuç:** bugün profil etiketini açmak doğru karardı. Etiketsiz kalsaydık asıl risk o olurdu.
- Gönderide AI info etiketi varsa profil etiketi yerine o gösterilir **[İ]**.
- **Gönderi başı etiketin erişime etkisi:** Meta'nın "etiket erişimi düşürür" ya da "düşürmez" dediği resmi bir ifade **bulamadım. Bilinmiyor.** Profil etiketi için "erişim etkilenmez" deniyor, gönderi etiketi için açık bir söz yok.
- **[R]** API: `is_ai_generated` resmi bir parametre (*"self-disclosure of AI usage in the post"*) ([IG User Media dokümanı](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media)).

---

## 2. Graph API ile yayın ve uygulamadan yayın arasındaki farklar

| Özellik | API'de var mı? | Robot yapıyor mu? [K] |
|---|---|---|
| Caption, `share_to_feed` | Var [R] | **Yapıyor** (`share_to_feed=true`) |
| Özel kapak `cover_url` / `thumb_offset` | Var [R] | **Yapıyor** (`cover_url`; reddedilirse kapaksız tekrar deniyor) |
| AI etiketi `is_ai_generated` | Var [R] | **Yapıyor** (Reel'de; `ai_etiket_kontrol: True` dönüyor). `kabadayi_yayinla.py` göndermiyor (şu an yalnızca elle çalıştırılıyor) |
| Müzik kütüphanesi / trend ses | **Audio API** ile mümkün: `audio_configuration` ve `GET /ig_audio`, trend ses de dönüyor. Ancak **yalnızca Facebook Login** ile çalışıyor, *"not supported on the Instagram API with Instagram Login"* [R] ([Audio API](https://developers.facebook.com/docs/instagram-platform/content-publishing/audio-api/)) | **Yapmıyor.** Robot `graph.instagram.com` (Instagram Login) kullandığı için bu yol kapalı. Kendi sentez müziği kullanılıyor |
| Orijinal sese isim `audio_name` | Var, yalnızca bir kez [R] | **Yapmıyor** |
| Konum `location_id` | Var (konumun Sayfa ID'si gerekiyor) [R] | **Yapmıyor** |
| İşbirliği `collaborators` (en fazla 3 kullanıcı) | Var [R]. Aralık 2025'ten beri gelen davetleri listeleme/kabul etme API'si de var [R] ([blog](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/)) | **Yapmıyor** |
| Kişi etiketi `user_tags` | Var [R] | Yapmıyor (gerek yok) |
| **Trial reels** `trial_params` (`MANUAL` / `SS_PERFORMANCE`) | Var [R], Aralık 2025'ten beri Instagram Login dahil | **Yapmıyor.** Ayrıca Yardım Merkezi'ne göre (Planoly aktarımı, **[R-İ]**) şartlar: herkese açık hesap, **işletme/içerik üretici hesabında 200 takipçi**, önerilme uygunluğu. **46 takipçiyle şu an uygun değiliz** |
| Hikâyede Reel paylaşımı (tıklanınca Reel'e giden kart) | **Yok.** Hikâye API'sinde çıkartma (link, anket, konum) yayınlanamıyor, `collaborators` desteklenmiyor [R] | Robot aynı videoyu **ayrı bir hikâye videosu** olarak atıyor. Hikâyeden Reel'e geçiş yok, AI etiketi de hikâyeye gönderilmiyor (doküman hikâye için bunu listelemiyor, **bilinmiyor**) |
| Filtre, efekt, uygulama içi altyazı çıkartması | API'de yok [T: dokümanda geçmiyor] | Altyazı videoya gömülü (`yazi_katmani`), sorun değil |

**API ile yayınlanan Reel'in uygulamadan yayınlanana göre algoritmada cezalandırıldığına dair resmi bir ifade bulamadım. Bilinmiyor.** "API dezavantajlı" iddiaları SEO bloglarında geçiyor ama kanıt yok. Gerçek dezavantaj işlevsel: Instagram Login yüzünden trend ses yok ve hikâyeden Reel'e bağlantı yok.

---

## 3. Küçük hesaplar (<1.000) için büyüme pratikleri

| Konu | Ne biliniyor | Kanıt | Bizim durum [K] |
|---|---|---|---|
| Paylaşım sıklığı | *"post original content consistently"* en etkili büyüme yollarından biri olarak geçiyor | [R] Ocak 2025 | Her gün 20:30 (gerçekleşen 20:34–20:35), tutarlı |
| İlk 1–3 sn | *"Pull the viewer in within the first 3 seconds"* | [R] | Ses 0,15 sn'de başlıyor, ilk iki kesme kabadayı. Ama ortalama izlenme 2,4–8 sn, kanca zayıf. Somut olayla açılan Reel'ler daha iyi gidiyor [T] |
| Süre | Önerilme için en fazla 3 dk | [R] | 11–20 sn. "Kısa daha iyi" diyen resmi bir ifade yok, belirleyici olan oransal izlenme [T] |
| Caption / CTA | "Belirli bir kelime, sayı veya emoji yorumla" gibi istekler ve *"explicitly asks for engagement through shares, comments, tags"* içeren içerik takip etmeyenlere önerilmez. Açık uçlu soru ve CTA *"fair game"* | [R-İ] Instagram videosu (sonra silindi), [SMT, Haz 2024](https://www.socialmediatoday.com/news/instagram-says-using-certain-ctas-can-impact-post-reach/717732/) | **43 caption'ın 36'sında "Bunu … birine gönder" ve "takip et, kaçırma" var.** Açık paylaşım isteği bu tanıma çok yakın. Yalnızca 4'ünde soru var |
| Hashtag | Aralık 2025'ten beri **en fazla 5**. Mosseri: hashtag *"don't improve visibility"*, sadece konuyu anlatıyor | [R-İ] [SMT](https://www.socialmediatoday.com/news/instagrams-implementing-new-limits-on-hashtag-use/808309/) | Tam 5 tane, 4'ü her gün aynı. Kurala uygun, erişime katkısı düşük |
| Yorumlara cevap | Mosseri: etkileşim profil ziyaretini artırabilir ama sistemde doğrudan bir bağ yok | [R-İ] | Yorum zaten yok denecek kadar az |
| Collab | API'de var, resmi bir özellik. Erişime etkisine dair resmi rakam yok | [R] özellik / [İ] etki | Kullanılmıyor |
| Facebook'a çapraz paylaşım | Instagram Login token'ı ile FB'ye yayın yapılamaz, FB Sayfası ve Facebook Reels API gerekir. FB "narration-only" içeriği geri planda tutuyor [R]. Accounts Center'daki otomatik paylaşım ayarının API ile atılan Reel'lere uygulanıp uygulanmadığı **bilinmiyor** | [R]/[T] | Yok |
| YouTube Shorts | Kod hazır (`youtube_yukle.py`, `containsSyntheticMedia: true`, sentetik medya beyanı doğru) | [K] | **Hiç yüklenmemiş**: yayinlanan.json'da 0 youtube_id, hata kaydı yok. Anahtarlar kasada olmadığı için adım sessizce atlanıyor |
| Trial reels | Takip etmeyenlerde test imkânı | [R] | 200 takipçiye kadar kapalı [R-İ] |
| Hikâye ve akış | Mosseri: *"your average creator reaches way more people in feed"* | [R-İ] | Hikâye takipçiye gider, 46 takipçide etkisi küçük |

---

## 4. Hesabı riske atan şeyler: robot hangisine ne kadar yakın?

| Risk | Resmi dayanak | Robotun durumu [K] | Yakınlık |
|---|---|---|---|
| Başkasının içeriğini paylaşmak (aggregator) | [R] | Tüm içerik kendi üretimimiz | **Uzak** |
| Filigran | [R] | Yok | Uzak |
| AI içeriği etiketsiz paylaşmak | [R] | Profil etiketi açık, Reel'lere `is_ai_generated` gidiyor. **İstisnalar:** hikâyelere etiket gitmiyor (API'de listelenmemiş), `kabadayi_yayinla.py` etiket göndermiyor | Düşük. Kabadayı serisi yeniden açılırsa düzeltilmeli |
| Etkileşim yemi CTA ("gönder", "yorumla X") | [R-İ] | 36/43 caption'da "Bunu … birine gönder" ve "takip et" var | **Yakın.** En somut risk bu. Etkisi hesap cezası değil, takip etmeyenlere önerilmeme |
| Şiddet/kavga içeren görüntü | [R] tekrarlanırsa tüm hesap önerilerden düşebilir | Kabadayı klip kütüphanesinin içeriğini görmedim. Silah, kavga ya da kan varsa risk var. **Bilinmiyor**, hesap durumu (Account Status) ekranından kontrol edilmeli | Orta / bilinmiyor |
| Sahte beğeni/takip/yorum, üçüncü taraf otomasyon | [R] 2018: *"third-party apps that generate inauthentic likes, follows and comments violate our Community Guidelines"* | Robot beğeni, takip veya başkasına yorum yapmıyor. `yorum_ekle.py` sadece kendi Reel'imize ilk yorumu atıyor, elle tetikleniyor, log'da toplam 1 yorum var | **Uzak** |
| API kullanım sınırları | [R] 24 saatte 400 container; yayın sınırı ayrı | Günde 2 yayın ve yaklaşık 24 okuma çağrısı (`takip-dongu`), sadece okuma | Uzak |
| Tekrar eden şablon (aynı yapı, 5 satır, aynı ses, aynı hashtag) | Resmi ceza **bulamadım**. Orijinallik kuralı başkasının içeriğiyle ilgili | Her gün aynı TTS sesi (`tr-TR-AhmetNeural`, Microsoft'un herkese açık sesi), aynı caption iskeleti, aynı 4 hashtag. Kliplerde 7 günlük tekrar önleme zaten var | Resmi risk yok. İzleyici yorgunluğu [T]. Aynı TTS sesini kullanan çok sayıda hesap olduğu için ses "orijinal ses" olarak ayırt edici değil [T] |
| Aynı sesin çok kullanılması | Resmi kural yok, **bilinmiyor** | Müzik her gün tohumlu sentezle farklı üretiliyor | Uzak |
| Facebook'a "yalnızca anlatım" videosu | [R] FB'de geri planda tutulur | FB'ye paylaşım yok | Şimdilik geçerli değil |

---

## 5. Öneriler (ücretsiz, hesabı riske atmayan)

1. **Caption'daki "Bunu X'e gönder" ve "takip et, kaçırma" kalıplarını kaldırıp yerine açık uçlu bir soru koymak.** Örnek: "Sen olsan o borcu ister miydin?"
   *Beklenen etki:* takip etmeyenlere önerilme engeli kalkar, orta düzey artış beklenir. *Kanıt:* **[R-İ]** (Instagram'ın kendi videosu, silindi, SMT aktarımı). Değişiklik yalnızca takvim metninde, kod gerekmez.
2. **İlk satırı her zaman somut, birinci tekil şahıs bir olayla açmak** ("Bir gecede evimi kaybettim" tipi). Atasözü veya ders cümlesi sona kalmalı. İlk karede ekrandaki yazı ve sesin aynı anda başlaması korunmalı.
   *Etki:* ortalama izlenme süresi (resmi 1 numaralı sinyal) artar. *Kanıt:* 3 sn kuralı **[R]**, desen kendi verimizden **[T]** (n≈30).
3. **YouTube Shorts adımını gerçekten çalıştırmak.** Kod hazır, eksik olan YT_CLIENT_ID, YT_CLIENT_SECRET ve YT_REFRESH_TOKEN. Bunları yalnızca Özgür sağlayabilir.
   *Etki:* aynı içerik ikinci bir platformda sıfır maliyetle yayınlanır, Instagram'a risk yok. *Kanıt:* **[K]** (kod), etki **[T]**.
4. **`audio_name` ile orijinal sese isim vermek** (ör. "türksopranos – Sokak Dersi"). Tek parametre, bir kez.
   *Etki:* düşük. Sesi kullanan başka biri olursa marka görünür. *Kanıt:* parametre **[R]**, etki **[T]**.
5. **200 takipçiye ulaşınca trial reels'i açmak.** Kodda `trial_params={"graduation_strategy":"SS_PERFORMANCE"}` eklenir, haftada 1–2 deneme Reel'i (farklı kanca) atılır.
   *Etki:* takipçileri yormadan kanca testi yapılır. *Kanıt:* API **[R]**, eşik **[R-İ]**. Şimdi değil.
6. **Hesap Durumu (Ayarlar → Hesap durumu) ekranında "önerilmeye uygun" mu, haftada bir elle bakmak.** Kabadayı kliplerinde kavga, silah veya kan varsa bunları kütüphanede `kapali` yapmak.
   *Etki:* tüm hesabın önerilerden düşmesi riskine karşı sigorta. *Kanıt:* **[R]**.
7. **Hikâyeyi telefondan elle paylaşmak.** Reel → Paylaş → "Hikâyene ekle" (30 sn sürer). Böylece hikâye Reel'e tıklanabilir bağlantı verir. API bunu yapamıyor, robot hikâyesi kapatılabilir ya da yedek olarak kalabilir.
   *Etki:* düşük–orta (46 takipçiyle küçük). *Kanıt:* API kısıtı **[R]**, etki **[T]**.
8. **Benzer küçük Türkçe hesaplarla Collab yapmak** (`collaborators` parametresi, karşı tarafın kabulü gerekiyor). Önce elle 1–2 deneme.
   *Etki:* diğer hesabın takipçilerine erişim. *Kanıt:* özellik **[R]**, erişim etkisi **[İ]/[T]**.

**Önerilmeyenler:** trend müzik için Facebook Login'e geçiş (Sayfa bağlantısı ve yeniden yetkilendirme gerekiyor, şimdilik maliyeti faydasından büyük, **[T]**), Facebook'a otomatik çapraz paylaşım (FB'nin "narration-only" kuralı **[R]**), her türlü otomatik beğeni, takip veya başkasının gönderisine yorum (**[R]** ihlal).

## Bilinmeyenler (kaynak bulunamadı)
- Gönderi başı AI info etiketinin erişime etkisi.
- API ile yayınlanan Reel'in algoritmada uygulamadan atılana göre farklı muamele görüp görmediği.
- 2026'da sıralama sinyallerinin ağırlıkları.
- Hikâye container'ında `is_ai_generated` desteği.
- Accounts Center'daki otomatik FB paylaşımının API Reel'lerine uygulanıp uygulanmadığı.
- Kendi şablonunu tekrar etmenin resmi bir cezası olup olmadığı.
