# Kullanıcı kararları

Karar sahibi kullanıcıdır. Kaynaklar [kullanıcı günlüğündedir](../history/USER-INPUTS.md). `geçerli` şu an uygulanacak kararı, `değiştirildi` yerine yeni kayıt geldiğini gösterir. `tarihsel fikir` başta kesin karar olmayan ifadedir. Kayıtlar 2026-11-24'te sohbetten derlenmiştir; sıralama konuşma sırasıdır.

## Fikir, hedef ve kapsam
- **K-001 — Geçerli — Platform/hedef:** İlk sürüm web; ilk MVP kendisi ve yakın çevresi için. Kaynak U-03.
- **K-002 — Geçerli — Dolap:** Malzeme/miktar/birim; ekleme, silme, miktar güncelleme. Kaynak U-02.
- **K-003 — Tarihsel fikir, kesinleşti → K-013/K-018:** Yapılan tarifler Mutfağım gibi bir bölümde tutulabilir. İlk ifade olasılıktı. Kaynak U-02.
- **K-004 — Geçerli — Kategoriler:** Çorba, Kahvaltılık, Salata, Ana yemek, Tatlı, Aperatif. Ek öneriler yapılabilir; kabul edilmiş sayılmaz. Kaynak U-03.
- **K-012 — Geçerli — MVP dışı:** Ortak dolap MVP'de yok, gelecekte değerlendirilecek. Kaynak U-06.
- **K-015 — Geçerli — MVP dışı:** Son kullanma tarihi takip edilmeyecek. Kaynak U-07.
- **K-016 — Geçerli — MVP dışı:** Alerji/beslenme filtreleri yok; gelecek fikirleri olarak kayıtlı. Kaynak U-08.

## Öneri ve tarif içeriği
- **K-005 — Geçerli — Envanter filtresi:** MVP'de “Sadece elimdeki malzemeler”; varsayılan açık. Kapalıyken envanter uygunluğu önemsenmez. Yüzde alanı alternatif fikir, MVP tercihi değil. Kaynak U-04/U-05.
- **K-006 — Geçerli — Temel malzemeler:** Tuz, yağ, su, baharat için envanter başında ayrı satırlar, hepsi varsayılan işaretli. Kullanıcı değiştirene kadar öyle kalır. Kaynak U-04.
- **K-007 — Geçerli, seçim K-030 ile kesinleşti — Tarif kaynağı:** Yapay zekâyla üretim, veritabanına kaydetme, uygun kayıtlı tarifleri kullanabilme; rastgelelik/çeşitlilik. U-04 aşamasında zar yalnız örnekti; U-17 ile seçim kuralı K-030 olarak kesinleşti. Kaynak U-04/U-17.
- **K-008 — Geçerli — Yeniden öner:** İlk öneriden sonra düğme Yeniden öner olur; ikinci öneride ilk tarif gelmez. Kaynak U-04.
- **K-009 — Geçerli — Kişi sayısı:** İstek öncesinde seçilir, tarif miktarları ve tüketim buna göre hesaplanır. Kullanıcı envanter miktarlarını elle düzeltebilir. Kaynak U-05.
- **K-017 — Geçerli — Tarif detayları/filtre:** Malzemeler, miktarlar, adımlar, hazırlık/pişirme süreleri, zorluk. Kolay/Orta/Zor filtresi; şimdilik daha ayrıntılı filtre yok. Kaynak U-10.

## Envanter ve teknik davranış
- **K-010 — Değiştirildi → K-011, K-020/K-021:** İlk akışta doğrudan Tarifi yaptım, kullanıcıya sorarak tüketimi düşme vardı. Kaynak U-02. Yeni akışta önce Tarifi yap vardır.
- **K-011 — Geçerli, akış K-021 ile kesinleşti — Düşüm onayı:** Tarif miktarları öneri sırasında gösterilir. Bitirmede kısa düşüm onayı çıkar. U-06'da doğrudan veya onaylı seçenekler konuşuldu; U-07'de kısa onay seçildi. Kaynak U-06/U-07/U-15.
- **K-014 — Geçerli — Hesap:** Hesap açma/giriş; farklı cihazdan aynı hesapla aynı dolaba erişim. Giriş yöntemi seçilmedi. Kaynak U-08.
- **K-019 — Geçerli, zamanlama K-021 ile tamamlandı — Yetersiz miktar:** Envanterde bulunmayanı atla; mevcut için `Math.max(mevcut-kullanılan, 0)`. Pişirme sırasında eklenen miktarı güncel envantere kat. Önce U-09'da ertelenmişti; U-12/U-15 ile çözüldü. İlk erteleme silinmedi, geçmişte korunuyor.
- **K-023 — Birim kapsamı değiştirildi → K-027; listeden/elle giriş geçerli — Malzeme girişi/birimler:** Hazır listeden ve elle giriş. Günlük mutfak ölçüleri; adet/gram/kg/ml/litre açıkça dahil. Kaşık/bardak alt türleri/dönüşüm ayrıntıları açık. Kaynak U-06/U-12.

## Mutfağım ve pişirme arayüzü
- **K-013 — Geçerli, K-018 ile genişletildi — Geçmiş:** Mutfağım MVP'de; yapılan tarif ve tarih saklanır. Kaynak U-07.
- **K-018 — Geçerli — Mutfağım bölümleri:** Geçmiş Tariflerim ve Favorilerim. Yapılmamış tarif de kaydedilebilir. Kaynak U-12.
- **K-020 — Geçerli — Aktif pişirme:** Bütün tariflerde Tarifi yap; Spotify benzeri alt bar, ad ve || göstergesi; bara tıklayınca adım adım sayfa, sol üst aşağı şevronla küçültme. Adımlarda boş yuvarlak → dolu/tikli; ilerleme yüzdesi. İşaretleme zorunlu değil, anlatımın altındaki Tarifi yaptım her şeyi tamamlanmış sayar. Kaynak U-12/U-13.
- **K-021 — Geçerli — Düşüm zamanı:** Pişirme sırasında eklemeler yalnız envanteri günceller; Tarifi yaptım ve kısa onaydan sonra güncel miktarlardan bir kez düşülür. Kullanıcı asistanın bu somut sorusuna evet dedi. Kaynak U-15.
- **K-022 — Geçerli — İptal:** İptal için onay; onaylanan iptal geçmişe kaydedilmez, malzeme düşülmez. Favoriyse favori kaydı kalır. Gerçekte eksilen varsa kullanıcı elle düşebilir. Kaynak U-15.

## Son kesinleşen davranışlar — U-17
- **K-026 — Geçerli — Tek aktif tarif:** Şimdilik aynı anda bir tarif. Sıra fikri kesinleşmedi; eklenirse mevcut bitince otomatik başlatma olmaz, kullanıcı elle başlatır.
- **K-027 — Geçerli, K-023 birim kapsamını değiştirir — Ölçüler:** Envantere kaşık/bardak ile giriş yok. Adet/gram/kg/ml/litre korunur; tarifte asıl miktarın yanında yaklaşık su bardağı/çay bardağı/kaşık/çay kaşığı/yemek kaşığı karşılığı parantez içinde olabilir. Düşüm gram/adet/ml temel miktarıyla yapılır.
- **K-028 — Geçerli — Miktar yeterliliği:** Sadece elimdeki malzemeler açıkken malzemeler seçilen kişi sayısına yetecek miktarda olmalıdır.
- **K-029 — Geçerli — Temel malzemeler:** Su, tuz, yağ ve baharat yalnız var/yok tutulur; sayısal miktar takibi yok.
- **K-030 — Geçerli — Eşit ağırlıklı seçim:** Yeni fikir gelene kadar her uygun/dışlanmamış kayıtlı tarif ve yeni üretim birer eşit ağırlıklı seçenek. İki tarifte her biri ve yeni üretim 1/3; biri reddedilince kalan tarif/yeni üretim 1/2. Yeni üretilen tarif veritabanına kaydedilir; reddedilirse o da yokmuş gibi seçim dışında kalır. U-17 anında dışlama süresi açık kaldı; U-25/K-044 ile Yeniden öner kullanımı dışında tekrar öneri serbest olarak netleşti.

Bu beş kaydın kaynağı U-17'dir.

## Tamamlama ve geçmiş ayrıntıları — U-18
- **K-031 — Geçerli — Tekrarlanan tarif geçmişi:** Aynı tarif tek başlık altında gösterilir; yapıldığı tarihler bu başlık altında listelenir. K-013/K-018'in geçmiş davranışını netleştirir.
- **K-032 — Geçerli — Düşüm onayından vazgeçme:** Mevcut tarif ekranına dönülür. Bu, pişirme iptali değildir; onay olmadığı için düşüm ve tamamlanma geçmişi oluşmaz. K-021 ile birlikte geçerli.
- **K-033 — Geçerli — Tamamlamadan iptal:** Tarifi yaptım demeden tarif iptal edilirse malzeme tutulmaz, düşülmez ve yapılmış tarif geçmişi oluşmaz. Önceki K-022 iptal onayı ve favori koruma kararları kaldırılmadı; geçerlidir.

## Aktif pişirmenin kalıcılığı — U-19
- **K-034 — Geçerli — Kaldığı yerden devam:** Aktif tarif ve işaretlenen adımlar sayfa yenilendiğinde, site kapatılıp yeniden açıldığında ve aynı hesapla başka cihazdan giriş yapıldığında korunur. Teknik saklama/senkronizasyon yöntemi henüz seçilmedi.

## Aynı malzemeyi yeniden ekleme — U-20
- **K-035 — Geçerli — Miktarları toplama:** Aynı malzeme aynı birimle tekrar eklenince eklenen miktar mevcut miktara katılır. Kullanıcı 200 gram un + 300 gram un = 500 gram örneğini onayladı. İsim eşleme ve farklı birimlerin dönüşümü bu cevapla kararlaştırılmadı.

## Teknoloji yönelimi — 2026-11-25, U-21
- **K-036 — Geçerli — LangGraph kullanımı:** Kullanıcı projede LangGraph kullanmak istediğini belirtti ve konseptini öğrenmek istedi. U-21 anında dil ve diğer bileşenler seçilmemişti. U-22 ile dil ve veritabanı K-037/K-038 olarak kesinleşti; U-25 ile Next.js/React K-041 olarak onaylandı; model sağlayıcısı sonraya bırakıldı.

## Teknoloji seçimleri — 2026-11-25, U-22
- **K-037 — Geçerli — Dil ve LangGraph sürümü:** TypeScript ve LangGraph TypeScript ile ilerlenir. U-21'deki dil belirsizliğinin yerini alır; Python servis önerisi bu aşamada seçilmedi.
- **K-038 — Geçerli — Veritabanı platformu:** Kullanıcı Supabase kullanılabileceğini belirtti; veritabanı platformu olarak seçildi. U-22 anında Auth yöntemi, Realtime gereği, hizmet planı ve barındırma açık kalmıştı. U-23 ile giriş yöntemi K-039 ve Realtime kapsamı K-040 olarak netleşti; hizmet planı/barındırma hâlâ açık. U-22'de Next.js/React ifadesi rolünü anlama sorusuydu, o aşamada onay sayılmadı; U-25 ile K-041 olarak onaylandı.

## Giriş ve Realtime — 2026-11-26, U-23
- **K-039 — Geçerli — E-posta/şifre girişi:** Giriş ekranında kullanıcıdan e-posta ve şifre istenir. Sağlayıcı kurulumu, e-posta doğrulama ve parola sıfırlama ayrıntıları bu kararla belirlenmedi.
- **K-040 — Geçerli — Realtime şimdilik yok:** Kullanıcı şu an Realtime gerekmediğini belirtti. K-014 cihazlar arası dolap erişimi ve K-034 aktif tarif/adım kalıcılığı korunur; Realtime kullanmamak verileri yalnız cihazda tutmak anlamına gelmez.

## Teknoloji, üretim ve malzeme adı kararları — 2026-11-26, U-25
- **K-041 — Geçerli — Web altyapısı:** Kullanıcı önceki listede 1. maddeyi onayladı: Next.js + React.
- **K-042 — Geçerli — Hesap altyapısı:** Kullanıcı önceki listede 2. maddeyi onayladı: Supabase Auth. E-posta/şifre kararı korunur; doğrulama/sıfırlama ayrıntıları ayrıca seçilmedi.
- **K-043 — Geçerli — Üretim engeli ve geliştirme tarifleri:** Bütçe/üretim engelinde var olan uygun tariflerle devam edilir. Birlikte deneme sırasında tarifleri Codex hazırlayacak; deployment başlangıç tarif seti birlikte belirlenecek. Sağlayıcı/model seçimi yolda ele alınacak; sayısal bütçe belirtilmedi. Henüz örnek tarif oluşturulmuş sayılmaz.
- **K-044 — Geçerli — Tekrar önerme sınırı:** Yeniden öner kullanımı dışındaki durumlarda tarifler tekrar önerilebilir. Mevcut Yeniden öner zincirinde reddedilenler dışlanır; kalıcı ret/günlük bekletme kuralı yoktur. Zincirin teknik sınır durumları ayrıca açık.
- **K-045 — Geçerli — Baharat:** Şimdilik su/tuz/yağ gibi esnek tek var/yok seçeneği; türlere bölünmez. K-029 korunur, kalan baharat kapsamı sorusu kapanır.
- **K-046 — Geçerli — Malzeme arama ve kimlik:** Yazarken öneriler çıkar, öneriye tıklayarak seçilir. Tıklamadan yazılan ad da mevcut adla `equalIgnoreCase` anlamında tam eşleşirse aynı üründür. Yumurta/yumurta aynı; yumurtaa farklı. Kayıtta yokken Yumurta girilirse yeni ürün; sonraki yumurta/Yumurta aynı yeni ürün, yumurtaa ayrı ürün. Otomatik yazım düzeltme kararı yok; U-25 aşamasında katalog kapsamı/dil ayrıntıları açıktı; U-29/K-050/K-051 ile benzer öneri ve kullanıcıya özel yeni ürün kararı eklendi. Tam eşleşmeyle ürün kimliği kuralı korunur, benzerlik otomatik birleştirme değildir.

## Proje takip aracı — 2026-11-26, U-26
- **K-047 — Geçerli — HTML proje defteri:** Kullanıcı projenin planını, UML diyagramlarını ve kurulacak fazları görebileceği HTML arayüzü istedi. Teknik sorular ve cevapları aynı arayüzde kaydedilecek. Arayüz ve soru-cevap kaydı sonraki değişikliklerde güncel tutulur; öneri faz/UML çizimleri kullanıcı tarafından onaylanmış mimari veya tamamlanmış ürün diye sunulmaz. Bu iş tarif uygulamasını kodlamaya başlama talebi değildir.

## Gelecek fikirlerini izleme — 2026-11-26, U-27
- **K-048 — Geçerli — Gelecek fikirleri bölümü:** HTML takip aracının sol menüsüne ayrı bölüm; yeni MVP sonrası fikirler burada kaydedilecek. Fikirler MVP'ye veya onaylı sürüm planına dönüşmüş sayılmaz.
- **K-049 — Gelecek fikirleri için geçerli kapsam, MVP dışında:** Ortak dolap ve ortak tüketim düşümü; 2.1 tamamlarken fotoğraf; 2.2 yaptıktan sonra fotoğraflı/fotoğrafsız uygulama içi paylaşım; hesapsız güncel paylaşımları görme (kişisel dolap/kayıtlı tarif yok); Instagram'a tarif adı/görseli ve uygulamaya bağlantı. Özelliklerin uygulanmasına henüz başlanmaz. F-001–F-005 kayıtları, ortak dolap için önceki U-06 kaynağını da korur.

## Malzeme araması, özel katalog ve birimler — 2026-11-26, U-29
- **K-050 — Geçerli — Benzer arama önerileri:** Arama alanı altında öneriler; yumurta/yumurtaa ve ı/i gibi basit farklar aynı uygun önerileri verebilir. Kullanıcı öneriyi seçer; ürün kimliğinde K-046 tam eşleşme kuralı korunur, benzerlik sessiz birleştirme değildir.
- **K-051 — Geçerli — Kullanıcıya özel yeni ürün:** Kullanıcı yine yeni ürün oluşturabilir; bu yalnız kendisinde görünür. Diğer kullanıcıların kataloğuna/önerilerine otomatik eklenmez. Önceki katalog kapsamı belirsizliği kapandı.
- **K-052 — Geçerli — Ürüne göre izinli birimler:** Bir ürünün hangi birimlerle girileceğini biz belirleyeceğiz. Yumurta yalnız adet (kullanıcının ifadesi: sadece birim). Tarif de ürüne tanımlı birimi kullanır. Diğer ürünlerin tam listesi ve özel yeni ürünlerde birim seçimi henüz belirtilmedi; keyfî birim/gram-adet dönüşümü kararı yok.
- **K-053 — Gelecek fikri, MVP dışında — Ürün önerisi bölümü:** Katalogda gerçekten eksik görülen ürünler için ürün önerisi iletme bölümü daha sonraki sürümlere kaydedildi (F-007). Kişisel yeni ürün ekleme hakkı MVP'de korunur; ortak katalog önerisi akışı şimdi geliştirilmez.

## Öğretici soru-cevap kapsamı — 2026-11-26, U-32
- **K-054 — Geçerli — Teknik soru-cevap bir öğrenme arşividir:** K-047'nin soru-cevap kapsamı netleştirildi. Yalnız sonradan tekrar okuyup öğrenmeye yarayan teknik kavram açıklamaları (Supabase, LangGraph, veri modeli gibi) gösterilir. Açık konu kalıp kalmadığı veya devam engeli gibi geçici proje durum soruları burada yer almaz; durum/konuşma geçmişi kayıtlarında korunur. Yanlış sınıflandırılan TQ-004/TQ-005 arşive taşındı; diğer öğretici kayıtların kimlikleri değişmedi.

## Geliştirme süreci — 2026-11-26, U-38
- **K-055 — Geçerli — P1 öncesi orkestrasyon görüşmesi:** Kullanıcı geliştirmeyi nasıl yürüteceğimizi konuşmak ve devamı için orkestrasyon kurmak istiyor. Önce çalışma düzeni netleştirilecek; araçlar/ajanlar ve uygulama henüz seçilmedi. Ayrıntılar docs/development/ORCHESTRATION.md içinde.

## Proje defteri yayını — 2026-11-26, U-40
- **K-056 — Değiştirildi (K-057) — HTML proje defterinin yayın hedefi:** Kullanıcı mevcut `project-hub/index.html` dosyasını `roku-vds` sunucusunda https://tarif-plan.zeynepsalan.com.tr/ adresine kurmayı istedi. Bu tarihsel yayın talebi U-41/K-057 ile iptal edildi; yayın gerçekleşmedi. Ana tarif uygulamasının barındırma kararı değildir. Durum: docs/development/DEPLOYMENT.md.

- **K-057 — Geçerli — Sunucu yayını iptal:** Kullanıcı U-41 ile son yayın talebinden vazgeçti. K-056 artık uygulanmaz; yeni talep gelmeden sunucu kurulumuna devam edilmez. Önceki hedef ve başarısız bağlantı geçmişte korunur.

## Ekip orkestrasyonu — 2026-11-27, U-44
- **K-058 — Değiştirildi (K-065) — Yönetici ve model tercihi:** Kullanıcının iletişim kurduğu ajan yöneticidir; istenen model 6.2-sol. Görevleri parçalar/dağıtır, mevcut context içinde karar/onay verir, raporları yorumlar, gerektiğinde revize ister, uygunsa onaylar ve sonuçları birleştirir. Sorunları ve gerekli soruları kullanıcıya taşır. Modelin bu oturumda kullanılabilirliği ayrıca doğrulanmalıdır.
- **K-059 — Geçerli — Yönetici karar sınırları:** Deployment kararlarını kullanıcıya sorar. Context, veri şeması veya program akışı değişikliğini kapsayan ilgili kayıtlı karar yoksa kullanıcıya sorar. Mevcut kararla yetkilendirilmiş kapsamda teknik karar alabilir; ürün kararı uydurmaz.
- **K-060 — Geçerli — Kabul, merge ve birleşik ürün testi:** Kabul kriterleri karşılanıp gerekli testler geçtiğinde yönetici kabul verip ana dala merge yapabilir. Merge sonrasında ana daldaki ürünü ayrıca test ettirir. Merge öncesindeki ürünün tester'ını yönetici seçer; test raporlarına göre gerekli revizeleri uygulayıcıya verir, kontroller geçmiş ve revize gerekmiyorsa kabul eder.
- **K-061 — Geçerli — Uygulayıcı ve worktree düzeni:** Varsayılan 6-luna; kapsamı belli kod ve test işleri, kendi görev dalı, küçük adımlarda kendi kontrolleri ve rapora göre revize. Farklı işler farklı worktree'lerde yürür. Normalde worktree'de tester ve uygulayıcı bulunur. Yoğun koordinasyonda yönetici bir worktree'ye birden fazla uygulayıcı ve yerel yönetici atayabilir; dosya başına tek yazar ilkesi korunur.
- **K-062 — Geçerli — Terra ve test sorumlulukları:** Tasarım, tarayıcı/görsel test, responsive görünüm, form akışları ve tasarımın doğru uygulanması 6.1-terra sorumluluğundadır. Unit/integration testlerini uygulayıcı yazar ve çalıştırır. Terra kendi tasarımını kontrol edebilir; bağımsız doğrulama istenirse ayrı ajan kullanılır. Bağımsız kod doğrulaması için yönetici ayrı inceleyici atayabilir. Önceki genel tasarım rehberinin yanında bu projeye özel rol dağılımı geçerlidir.
- **K-063 — Değiştirildi (K-064) — Geçici uzman/model seçimi:** Karmaşık kodlama veya görev dağılımında belirtilmemiş gerekli işlerde yönetici uygun gördüğü erişilebilir modelde geçici ajan açabilir. Bu seçim varsayılan model/rol politikasını değiştirmez.

- **K-064 — Geçerli — Geçici model seçimi ve Astra istisnası:** K-063'teki geçici uzman seçme yetkisi Astra istisnasıyla devam eder. Yönetici Astra kullanımını gerekli görürse gerekçesiyle önce kullanıcıya danışır; kullanıcı onayı gelmeden Astra çalıştırılmaz. Diğer geçici model seçimleri mevcut karar sınırlarında yöneticiye aittir; geçici seçim varsayılanı değiştirmez. Kaynak U-45.

- **K-065 — Geçerli — Yönetici modeli 6.1-sol:** Kullanıcı 6.2-sol atanan yerleri 6.1-sol ile değiştirdi. Yönetici modeli artık 6.1-sol (araç kimliği gpt-6.1-sol); K-058'deki yönetici sorumlulukları korunur, model tercihi değiştirilir. Diğer roller ve K-064 Astra ön onay şartı geçerlidir. Kaynak U-46. Bu karar çalışan ana oturumun modelinin değiştirildiğinin kanıtı değildir.

## Git deposu — 2026-11-27, U-52
- **K-066 — Geçerli — Uzak depo hedefi:** Kullanıcı projenin https://github.com/zeynepsalan/tarif-app.git deposuna pushlanmasını istedi. Hedef mevcut depodur; başka depo oluşturulmaz. Hedef belirlemek, origin bağlantısının kurulmuş veya pushun tamamlanmış olduğu anlamına gelmez.

## Çalışma ve kayıt kuralları
- **K-024 — Geçerli — Kullanıcı karar yetkisi:** Fikir hakkında asistan kendi başına karar vermesin; sorular sorup yanıtları kaydetsin. Kaynak U-02.
- **K-025 — Geçerli — Kalıcı bağlam düzeni:** Fikir/teknik ayrımı, kategorili kullanıcı kararları; karar olmayan tüm ifadeleri de uygun yerde saklama. Eski fikir değişse de silme, değiştirildi diye işaretle, yenisini geçerli göster. AGENTS.md okuma haritası, NOW.md son durum/sıradaki adımlar. Yeni oturum her şeyi dosyalardan bulabilsin. Geçerli bilgi bulunamazsa sor, yanıtı kaydet. Her değişiklikte belgeleri güncelle; yeniden talimat bekleme. Kaynak U-14.

## Karar olmayan / ertelenen
- Tek tarif veya birkaç alternatif: U-10'da yeniden konuşmak üzere ertelendi; [A-01](../OPEN-QUESTIONS.md).
- Yetersiz malzeme: U-09'da kararsızdı; sonradan K-019/K-021 ile çözüldü.
- Meze/Hamur işi/İçecek asistan önerileri; kullanıcı onayı yok.
- Yüzde alanı alternatif fikirdir. Teknoloji seçimleri K-037/K-038/K-041/K-042 ile kısmen tamamlandı; model ve barındırma henüz seçilmedi. Zar örneğinin olasılığı U-17 ile K-030 olarak kesinleşti.
- Tarif sırası henüz olası fikir; eklenirse elle başlatma gereği K-026 içinde kayıtlı.
