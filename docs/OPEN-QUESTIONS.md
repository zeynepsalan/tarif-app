# Açık sorular ve ertelenen kararlar

Buradaki hiçbir seçenek onaylanmış özellik değildir. Yanıtlanınca ilgili güncel belge/karar güncellenir; bu kayıt cevap ve karar bağlantısıyla kapatılır.

## Ertelenen
- **A-01 — Tek tarif mi birkaç alternatif mi?** Kullanıcı zamanı geldiğinde yeniden açılmasını istedi. Tarif önerisi ekranının akışını tasarlamadan önce sor. Yanıt yok. Kaynak U-10.

## Yakın akış soruları
- **A-02 — Kapandı:** U-19 ile aktif tarif ve adım işaretleri siteyi kapatıp açma, sayfa yenileme ve aynı hesapla başka cihazdan giriş sonrasında korunur. K-034.
- **A-03 — Kapandı:** Aynı anda tek aktif tarif. Sıra özelliği fikir; eklenirse manuel başlatma. K-026, U-17.
- **A-04 — Kapandı:** U-17'de anlaşılamayan soru örnekle açıklandı. U-18: Düşüm onayından vazgeçilirse mevcut tarif ekranına dönülür; düşüm ve tamamlanma kaydı yoktur. Pişirmeyi iptal etmek ayrı eylemdir. K-032/K-033.
- **A-05 — Adım ilerlemesi:** Yüzde hesabı eşit adım sayısıyla mı; tik geri alınabilir mi? Hesap ayrıntısı belirtilmedi.

## Eksik bağlam değerlendirmesi — 2026-11-24
Kullanıcı U-16 ile mevcut eksikleri sordu. Aşağıdaki önceliklendirme U-16 anındaki asistan değerlendirmesidir; yeni kullanıcı kararı değildir. Sonraki U-17 ile kapanan/daralan konular kendi kayıtlarında güncellendi; bu bölüm geçmiş değerlendirmeyi korur.

- Önce ürün davranışı: A-02/A-03 (aktif pişirme), A-06/A-07/A-08/A-09 (malzeme ve miktar doğruluğu), A-10 (öneri seçimi), A-04 (bitirme onayından vazgeçme).
- Tasarıma geçerken: ertelenen A-01, A-11/A-12/A-14 ve A-05. Kullanıcıya şimdi topluca cevaplatmak gerekmiyor.
- Teknik hazırlıkta: A-13; ayrıca tarif bulunamaması/üretimin başarısız olması davranışı, yapay zekâ kullanım bütçesi ve varsa kullanım sınırı henüz belirlenmedi. Bunlar onaylanmış ek kapsam değildir.
- Ana fikir, MVP hedefi, dolap işlemleri, favoriler/geçmiş ve tamamla/iptal/düşümün temel akışı kayıtlıdır; bu başlıkların yeniden kararlaştırılması gerekmiyor.

## Geliştirme öncesi netleştirilecekler
- **A-06 — Daraltıldı:** Envanterde kaşık/bardak yok; yaklaşık karşılıklar yalnız tarifte. Düşüm gram/adet/ml temel miktarlarıyla. U-29/K-052 ile birimler ürün bazında bizim tarafımızdan belirlenir; yumurta yalnız adet. Bu nedenle yumurta için gram/adet dönüşümü sorusu kapandı. Diğer ürünlerin izinli birimleri, özel ürünün birim seçimi ve yaklaşık karşılıkların hesabı açık. K-027 korunur.
- **A-07 — Kısmen kapandı:** Aynı malzeme aynı birimle tekrar eklenince miktar toplanır; 200 g un + 300 g un = 500 g un (K-035, U-20). U-25/K-046 ile ad eşleme de çözüldü: önerilerden seçme veya harf duyarsız tam eşleşmeyle aynı ürün; eşleşmeyen yeni ürün. U-29/K-050/K-051: yazım/ı-i farkları benzer öneri verir, özel yeni ürün yalnız sahibinde görünür. Katalog kapsamı ve arama davranışı çözüldü; tam eşleşmeyle kimlik korunur. Benzer öneri sıralama/eşik yöntemi ve kimlikte teknik harf/boşluk ayrıntıları uygulama seçimidir; yeni ürün için tekrar ortak/kişisel kapsam sorusu sorulmaz.
- **A-08 — Kapandı:** Dördü yalnız var/yok; sayısal miktar takibi/düşümü yok. U-25/K-045 ile baharat şimdilik su/tuz/yağ gibi esnek tek var/yok seçeneğidir; tür ayrımı sorusu kapandı. K-029 korunur.
- **A-09 — Kapandı:** Seçilen kişi sayısı için miktar yeterli olmalı. K-028, U-17.
- **A-10 — Kısmen kapandı:** Uygun ve dışlanmamış her kayıtlı tarif + bir yeni üretim seçeneği eşit ağırlıklı. Reddedilen kayıtlı/yeni tarif dışlanır; üretilen tarif veritabanında saklanır. U-25/K-044: Yeniden öner kullanımı dışında tekrar önerilebilir. Kalıcı ret yok. Aynı zincirin sayfa/filtre değişimindeki teknik sınırı ve benzer tarif tanımı açık. K-030 korunur.
- **A-11 — Başlangıç değerleri:** Kişi sayısı sınırları/başlangıcı; zorluk filtresinin başlangıcı ve tek/çok seçim.
- **A-12 — Temel gösterim kapandı:** U-18 ile aynı tarif tek başlık altında yapım tarihleriyle gösterilir (K-031). Gün/saat ayrıntısının biçimi henüz seçilmedi; bu görsel ayrıntı sonradan ele alınabilir.
- **A-13 — Kısmen netleşti (2026-11-25):** U-22 ile TypeScript, LangGraph TypeScript ve veritabanı platformu Supabase seçildi (K-037/K-038). U-25 ile Next.js/React ve Supabase Auth onaylandı (K-041/K-042). U-23 ile e-posta/şifre girişi seçildi ve Realtime şimdilik dışlandı (K-039/K-040). Kayıt/doğrulama/parola sıfırlama ayrıntıları, sayısal bütçe, barındırma ve veri yükleme tekniği açık. Model/sağlayıcı seçimi kullanıcı tarafından deployment öncesine ertelendi; geliştirme denemesi tariflerini Codex hazırlayacak, başlangıç seti birlikte seçilecek (K-043). Ayrıntılar technical/SPEC.md içindeki teknoloji görüşmesinde.
- **A-14 — Sunum:** Uygulama adı, Dolabım/Envanterim kesin adı, görsel dil; eksik malzemelerin nasıl gösterileceği.
- **A-15 — İptal saklama sınırı:** Kullanıcının iptal ettiği tarifin kişisel kaydı oluşmaz; ortak tarif veritabanı saklama/silme politikası ayrıca belirtilmedi.

- **A-16 — Üretim engeli ve boş uygun havuz:** U-25 ile bütçe/üretim engelinde kayıtlı uygun tariflere dönüş seçildi. Ancak uygun kayıtlı tarif de yoksa kullanıcıya ne gösterileceği henüz belirtilmedi; filtreleri sessizce gevşetme kararı yok.

## Kapanan önemli sorular
- Eksik/yetersiz malzeme düşümü: önce ertelendi; güncel envanterle sıfır alt sınırı, kayıtsızı atlama olarak çözüldü. K-019/K-021, U-12/U-15.
- Alt bar kapsamı: bütün tarifler. K-020, U-13.
- Düşüm zamanı: bitirme ve kısa onay sonrasında bir kez. K-021, U-15.
- İptal: onaylı, düşümsüz, geçmişsiz; favori korunur. K-022, U-15.

## Güncel öncelik değerlendirmesi — 2026-11-26, U-28
Bu sıralama Codex değerlendirmesidir; kullanıcı kararı veya her iş başlamadan tamamlanması gereken onay listesi değildir.

- Şu an belge/plan çalışmasını durduran acil bir engel yok.
- **Veri modelinden önce:** A-07 yeni malzemenin ortak mı kullanıcıya özel mi olduğu; A-06 malzemenin hangi birimlerle tutulup tüketileceği. Örnek açık durum: dolapta yumurta adet, tarifte gram ise eşleme nasıl olacak? Kaşık/bardak yalnız yaklaşık sunum olma kararı korunur.
- **Tarif ekranından önce:** A-01 tek öneri/birkaç alternatif; kullanıcı bunu ilgili aşamada yeniden açmamızı istemişti.
- **Öneri akışı tamamlanmadan önce:** A-16 üretim de uygun kayıt da yokken gösterilecek davranış. Şu an veri modelini planlamayı engellemez.
- **Sonraya bırakılabilen:** adım yüzdesi, filtre başlangıç değerleri, uygulama adı/görsel ayrıntılar. Model/sağlayıcı ve deployment seçimi kullanıcının önceki erteleme kararına göre sonra konuşulacak.
- A-08 baharatın kapsamı zaten U-25/K-045 ile çözüldüğü için açık görünümden çıkarıldı; eski çözüm açıklaması korundu.

U-28 sonrası kullanıcıya katalog kapsamı soruldu. U-29/K-051 ile yalnız kullanıcıya özel olarak yanıtlandı; soru kapandı. U-28 öncelik değerlendirmesi tarihsel olarak korunur. Birim politikası da U-29/K-052 ile ürün bazında belirleme olarak netleşti; tam ürün listesi ayrıca hazırlanacak.

## U-29 sonrası devam değerlendirmesi — U-30
U-29 ile kullanıcıya özel katalog ve ürün bazında birim politikası netleşti. Veri modelini ve geliştirme planını hazırlamayı durduran kritik bir açık karar kalmadığı Codex değerlendirmesidir; ürün kabulü değildir. Tam ürün-birim listeleri ve özel ürün birim seçimi ilgili veri/ekleme akışı hazırlanırken; A-01 tek/birkaç öneri ekranı tasarlanmadan önce; A-16 boş uygun havuz davranışı öneri akışı tamamlanmadan önce ele alınabilir. Kullanıcının model/deployment ertelemesi korunur.
