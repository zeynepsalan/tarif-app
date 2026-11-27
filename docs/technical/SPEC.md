# Teknik davranış ve veri gereksinimleri

Bu dosya kullanıcı tarafından istenen davranışları teknik açıdan sınıflandırır. Kullanıcı 2026-11-25'te LangGraph kullanmak istediğini belirtti (K-036). U-22 ile TypeScript, LangGraph TypeScript ve veritabanı için Supabase seçildi (K-037/K-038). U-25 ile Next.js/React ve Supabase Auth onaylandı; model/sağlayıcı, sayısal bütçe ve barındırma sonraya bırakıldı. U-23 ile giriş e-posta/şifre olarak belirlendi, Realtime şimdilik kapsam dışı. Şema/API/mimari uygulanmadı. Hiçbir özellik geliştirilmedi.

## Hesap ve veri erişimi
Hesap açma/giriş gereklidir. Aynı hesaba başka cihazdan girildiğinde aynı dolap görülebilir. Ortak dolap MVP'de yok. Veritabanı platformu Supabase olarak seçildi; altta PostgreSQL sağlar. U-23 ile giriş ekranında e-posta ve şifre sorulması kararlaştırıldı. Realtime şimdilik kullanılmayacak. Aynı hesabın verilerinin farklı cihazlardan yüklenmesi ve aktif tarifin korunması gereksinimi devam eder; canlı güncelleme zorunluluğu yoktur. Supabase Auth altyapısı U-25 ile onaylandı. E-posta/şifre kullanılacak; kayıt/doğrulama ve parola sıfırlama ayrıntıları henüz seçilmedi. [K-014](../decisions/DECISIONS.md)

## Envanter ve birimler
Malzemenin adı, miktarı ve birimi tutulur; ekleme, silme, miktar düzeltme desteklenir. Aynı ürün aynı birimle tekrar eklenince miktarlar toplanır: 200 g un + 300 g un = 500 g (K-035). Elle miktar düzeltme ayrı işlemdir.

### Arama önerisi ve ürün kimliği farklıdır — U-29
Kullanıcı yazarken arama alanının altında malzeme önerileri çıkar. Basit yazım farklılıkları ve ı/i gibi farklar benzer öneriler vermelidir: yumurta ve yumurtaa için önerilen ürün yumurta olabilir. Kullanıcı öneriye tıklayarak kayıtlı ürünü seçer. Benzer arama sonucu otomatik ürün birleştirme anlamına gelmez.

K-046 kimlik kuralı korunur: öneriyi seçmeden yazılan ad mevcut adla büyük/küçük harf duyarsız tam eşleşiyorsa aynı üründür. Yumurta/yumurta aynı; yumurtaa öneri seçilmeden yeni ürün olarak eklenirse ayrıdır. Yeni ürünü kullanıcı hâlâ ekleyebilir; bu ürün yalnız kendisinde görünür, diğer kullanıcıların kataloğuna/önerilerine otomatik girmez (K-051). Aynı kullanıcı daha sonra bu özel ürünü harf büyüklüğü farkıyla yazdığında aynı ürüne eşleşir. Ortak katalogda eksik olduğu düşünülen ürünler için ürün önerisi bölümü gelecek fikridir; MVP'de bu başvuru akışı yok.

### Ürün bazında izinli birimler — U-29
Bir üründe hangi birimlerin girilebileceğini biz belirleyeceğiz; genel birim listesinin tamamı her üründe sunulmaz. Yumurta yalnız **adet** ile tutulur ve tarifte de bu birimle kullanılır; yumurta için adet/gram dönüşümü gerektiren önceki örnek bu kuralla çözülür. Diğer ürünlerin izinli birim listeleri ve kullanıcıya özel yeni üründe birimin nasıl belirleneceği henüz verilmedi. Uygulama bu listeyi kendiliğinden genişletmiş sayılmayacak.

Genel birim havuzu adet/gram/kg/ml/litre olarak korunur, ürünün izinli alt kümesi kullanılır. Envantere kaşık/bardak girişi yok. Tariflerde asıl miktar yanında parantez içinde yaklaşık su bardağı/çay bardağı/kaşık/çay kaşığı/yemek kaşığı karşılığı olabilir. Düşüm asıl birimle yapılır; yaklaşık ölçü hesap kaynağı değildir. Gram/kg ve ml/litre gibi aynı tür birimler arasındaki kayıt standardı, yaklaşık karşılıkların hesabı ve tam ürün-birim listeleri uygulama hazırlığında netleştirilecek.

Su, tuz, yağ, baharat varsayılan mevcut; kullanıcı değiştirebilir. Yalnız var/yok tutulur, sayısal miktar/tüketim düşümü yok. Baharat şimdilik su/tuz/yağ gibi esnek tek var/yok seçeneğidir (U-25). Son kullanma tarihi MVP'de takip edilmez.

## Tarif üretimi ve seçim
- Tarifler yapay zekâyla üretilebilir; üretilenler veritabanına kaydedilir.
- Uygun kayıtlı tarif varsa yeniden kullanılabilir. Her istek için yeni üretim zorunluluğu kararlaştırılmadı; ilk ifade sonraki yeniden kullanım fikriyle birlikte okunmalıdır.
- Geçerli seçim kuralı K-030: Uygun ve dışlanmamış N kayıtlı tarifin her biri ve bir yeni tarif üretme seçeneği eşit ağırlık taşır; her seçeneğin olasılığı 1/(N+1). N=2 ise A, B ve yeni üretim ayrı ayrı 1/3; A reddedilirse B ve yeni üretim ayrı ayrı 1/2. Hiç uygun kayıtlı tarif kalmazsa yeni üretim tek seçenektir (kuralın matematiksel sonucu).
- Yeniden öner ile reddedilen tarif sanki yokmuş gibi çekiliş dışında kalır. Yeni üretim veritabanına kaydedilir; kullanıcı onu da reddederse sonraki çekilişe eklenmez. U-25: Yeniden öner kullanımı dışında tarifler tekrar önerilebilir; kalıcı reddetme/günlük bekletme yok. Yeniden öner zincirinde geçilen tarifler dışlanır. Zincirin sayfa yenileme veya filtre değişiminde tam sınırı ayrıca teknik akışta netleştirilebilir; bu cevap cihazlar arası kalıcı ret kararı değildir. Tarif benzerliği tanımı açık.
- U-04'teki zar örneği U-17 ile açık seçim kuralı oldu. U-25 normal tekrar önerisini ve üretim başarısızlığında mevcut uygun tariflerden devam etmeyi netleştirir; normal çekilişin eşit ağırlık kuralı korunur.
- Bütçe kısıtı veya yeni tarif üretilememesi durumunda mevcut uygun tariflerle devam edilir. Filtre ve Yeniden öner dışlamaları korunur. Hiç uygun kayıt yoksa gösterilecek davranış henüz belirlenmedi; mevcut olmayan tarif varmış gibi önerilmez. Sayısal bütçe verilmedi.
- Geliştirme/projeyi birlikte deneme aşamasında tarif verilerini Codex hazırlayacak. Deployment öncesinde başlangıç (seed) tarifleri birlikte belirlenecek. Üretim sağlayıcısı/modeli yolda değerlendirilecek; bu karar uygulamanın çalışma anında bu sohbeti/Codex oturumunu API olarak çağırabildiği anlamına gelmez. Henüz test tarifi veya seed veri üretilmedi.
- Yalnız eldeki malzemeler seçeneği varsayılan açık; kapalıyken envanter seçimi sınırlamaz. Açıksa her malzemenin miktarı seçilen kişi sayısına yetmelidir; yalnız malzeme adının bulunması yetmez. Var/yok tutulan temel malzemeler için sayısal miktar aranmaz.
- Kişi sayısına göre tarif miktarları hesaplanır. Kişi sayısı sınırları/başlangıç değeri açık.

## Pişirme ve düşüm — geçerli kural
1. Tarifi yap aktif pişirmeyi başlatır. Aynı anda yalnız bir aktif tarif olabilir. Sıra özelliği kesinleşmedi; eklenirse otomatik başlatma yok, kullanıcı manuel başlatır. Alt barda duran tarif sırasında eklenen malzemeler yalnız envanterin güncel durumuna katılır; henüz düşüm yapılmaz.
2. Adımları işaretlemek isteğe bağlıdır. Tarifi yaptım bütün tarifi tamamlanmış sayar.
3. Kısa düşüm onayı sonrası güncel envanterden **bir kez** düşüm yapılır. Onayda vazgeçilirse mevcut tarif ekranına dönülür; pişirme iptal edilmez, düşüm ve tamamlanmış tarif geçmişi oluşmaz.
4. Envanterde kayıtlı malzemeler için, aynı birime dönüştürülmüş miktarların nasıl sağlanacağı netleştirilmek kaydıyla, kullanıcının belirttiği kural:

   `kalan = Math.max(mevcut - kullanılan, 0)`

5. Güncel miktar pişirme sırasında eklenmiş malzemeleri içerir. Örnek hesap (kuralı açıklama, yeni ürün kararı değil): başlangıç 2 yumurta, eklenen 4, tarifte kullanılan 3 → kalan 3.
6. Envanterde kayıtlı olmayan malzeme için işlem yapılmaz. Kullanıcı hatalı miktarı elle düzeltebilir.
7. İptal ayrı onay gerektirir. Tarifi yaptım demeden iptal edilirse malzeme tutulmaz/rezervasyon yapılmaz. Onaylanan iptalde otomatik tüketim ve yapılmış tarif geçmişi oluşmaz. Favoriler korunur; kullanıcı gerçek tüketimi elle düşebilir.

Tekrar tıklama/yeniden deneme aynı bitirme için ikinci düşüm oluşturmamalıdır; bu, kullanıcının “bir kez” kararının gereğidir. Nasıl uygulanacağı seçilmedi.

## Saklanması istenen bilgiler
Kullanıcı hesabı ve dolabı; üretilen tarifler; kullanıcının favorileri; yaptığı tarifler ve tarihleri. Geçmişte her tarif tek başlık altında gösterilir; bütün yapım tarihleri bu tarifin altında listelenir. Bu sunum kararı veri şemasını henüz belirlemez. Aktif tarif ve işaretlenen adımlar hesapla ilişkili olarak korunur: sayfa yenilenince, site kapatılıp açılınca veya aynı hesaba başka cihazdan girilince kullanıcı kaldığı yerden devam edebilir. K-034, U-19. Saklama ve senkronizasyonun teknik uygulaması henüz seçilmedi.

## Teknoloji görüşmesi — 2026-11-25
İlk görüşme kaynağı U-21; başlangıç önerisi aşağıda tarihsel olarak korunur. U-22 ile TypeScript/LangGraph TypeScript/Supabase seçildi; U-25 ile Next.js/React ve Supabase Auth da onaylandı. Aşağıdaki U-21/U-22/U-23 bölümleri o anki durumu tarihsel olarak korur; güncel karar için U-25 bölümünü esas al.

### LangGraph kavramları
LangGraph ortak veri (state), işlem adımları (nodes) ve adımlar arası yollarla (edges) bir iş akışı tanımlamayı sağlar. Koşullu yollar hangi adımın çalışacağını belirler. Normal kodla çalışan adımlar ve dil modeli çağrıları aynı grafikte bulunabilir; her node yapay zekâ veya ayrı bir agent olmak zorunda değildir. LangGraph bir dil modeli değildir; kullanılacak model/sağlayıcı ayrıca seçilir. Python ve TypeScript seçenekleri vardır; U-22 ile bu proje için TypeScript seçildi.

Projemiz için örnek uygulama önerisi: istek ve envanteri oku → uygun tarifleri bul → K-030 eşit ağırlıklı seçimi normal kodla yap → kayıtlı tarif seçildiyse getir; yeni üretim seçildiyse modele üret → miktar/biçim/kural kontrolü → uygun yeni tarifi kaydet → öneriyi döndür. Bu, mevcut ürün kurallarının teknik anlatımı için öneridir. Kontrol başarısızlığında düzeltme/yeniden deneme sınırı henüz seçilmedi. Basit akış normal fonksiyonlarla da kurulabilir; kullanıcı LangGraph öğrenmek/kullanmak istediği için bu kapsamda yararlı bir öğrenme alanıdır.

Checkpointer ile LangGraph yürütme durumu kalıcılaştırılabilir; kalıcı depolama yapılandırması gerekir. Bu, kullanıcı dolabını veya aktif pişirme adımlarını kendiliğinden saklamaz. Dolap, favori, geçmiş ve aktif pişirme için uygulama veri kayıtları ayrıca gerekir. Sayısal miktar düşümü ve rastgele seçim normal kod/veritabanı işlemleri olmalıdır; bu uygulama sınırı asistan teknik önerisidir.

### U-21 anındaki başlangıç önerisi — tarihsel
U-22 ile TypeScript, LangGraph TypeScript ve Supabase veritabanı seçildi; aşağıdaki eski öneri durumu güncel onay durumunun yerine geçmez.
- **TypeScript:** Web ve LangGraph tarafını tek dilde tutmak için.
- **Next.js (React):** Web arayüzü ve sunucu tarafındaki uygulama uçları için.
- **LangGraph TypeScript:** Tarif bulma/üretme/kontrol akışını yürütmek için; Python isteği olursa ayrı Python servisli alternatif değerlendirilebilir. Next.js seçimi LangGraph'ı zorunlu olarak TypeScript'e bağlamaz.
- **Supabase PostgreSQL + Auth:** Dolap, tarifler, favoriler, yapım tarihleri ve aktif pişirme verisi ile hesap işlemleri için. Cihazlar arası erişim, doğru kullanıcı yetkilendirmesi ve kayıt yükleme/senkronizasyonu uygulamada kurulmalıdır; kendiliğinden tamamlanmış sayılmaz.
- **Dil modeli, stil araçları ve barındırma:** Henüz öneri/karar kesinleşmedi. Model maliyeti ve çalıştırma ortamı sınırları ayrıca değerlendirilecek; servis açılmadı, paket kurulmadı, ücretli işlem yapılmadı.

### U-22: Supabase açıklaması ve güncel seçimler
- TypeScript ve LangGraph TypeScript kullanıcı tarafından seçildi. Veritabanı platformu Supabase seçildi. Bu, servis hesabı açma, proje kurma veya ücretli plan yetkisi değildir.
- Next.js/React için kullanıcı bunları frontend olarak anladığını söyledi. React UI bileşenleri sağlar; Next.js React tabanlı web çatısıdır ve sunucu tarafında HTTP/API uçları da barındırabilir. Sunucu tarafındaki tarif akışını Next.js içinde çalıştırmak asistan önerisidir, kesinleşmiş dağıtım kararı değil.
- Supabase, PostgreSQL veritabanını Auth, Storage, Realtime ve API gibi bileşenlerle sunan bir backend platformudur. Yönetilen hizmetiyle veritabanı sunucusu işletiminin önemli kısmını üstlenebilir; uygulama kurallarını bizim geliştirmemiz gerekir.
- Bizim verilerimiz: kullanıcıya bağlı malzemeler/miktarlar, üretilen tarifler, favoriler, yapım tarihleri, aktif tarif ve adım işaretleri PostgreSQL'de tutulabilir. Şema henüz tasarlanmadı.
- Auth kayıt/giriş/oturum altyapısı sağlar; önerilir ancak kullanıcı giriş yöntemini henüz seçmedi. Her kullanıcının kendi dolabına erişmesi RLS politikaları ve doğru kimlik doğrulama ile kurulmalıdır. Ortak tarif havuzunun erişim politikası ayrıca tasarlanır.
- Başka cihazda aynı hesaba giriş yapınca aynı kayıtlar yüklenebilir. Anlık açık ekran güncellemeleri gerekirse Realtime kullanılabilir; Realtime zorunluluğu veya uygulama kararı yok.
- Storage görsel/dosya saklayabilir; tarif fotoğrafı gibi yeni bir özellik kararı alınmadı.
- Örnek: Tarifi yaptım onayından sonra güncel malzeme miktarlarını düşme, tamamlanma tarihini ekleme ve aktif pişirmeyi kapatma tutarlı bir veritabanı işlemi olarak uygulanabilir. İşlem/tekrar önleme tekniği henüz seçilmedi.

### U-23: Giriş yöntemi ve Realtime — 2026-11-26
- Giriş ekranında e-posta ve şifre alanları olacak (K-039).
- Realtime şimdilik kullanılmayacak (K-040). Önceki aynı hesapla farklı cihazdan verilere erişim ve aktif tarif/adım durumunu koruma kararları devam eder. Realtime olmadan kayıt yükleme/yenileme yöntemi uygulamada belirlenir.
- Supabase Auth sağlayıcısının kullanımı, e-posta doğrulama ve parola sıfırlama ayrıntıları bu cevapla ayrıca kesinleştirilmedi. Henüz ekran veya servis kurulmadı.

### U-25: Güncel teknoloji ve veri kararları — 2026-11-26
- Next.js + React ve Supabase Auth onaylandı. TypeScript/LangGraph TypeScript/Supabase veritabanı/e-posta-şifre/Realtime yok kararları korunur.
- Bütçe veya üretim engelinde uygun kayıtlı tariflerden devam. Sayısal bütçe/model/sağlayıcı henüz seçilmedi; deployment öncesinde tekrar ele alınacak. Geliştirme tariflerini Codex hazırlayacak, başlangıç tarif seti birlikte seçilecek.
- Yeniden öner zinciri dışında tekrar öneri serbest.
- Baharat tek var/yok; malzeme adı kimliği harf duyarsız tam eşleşme, tıklamadan girişte de geçerli. Ayrıntılı örnekler yukarıdaki envanter bölümünde.

### İncelenen resmî kaynaklar
2026-11-25 tarihinde kontrol edildi:
- [LangGraph TypeScript genel bakış](https://docs.langchain.com/oss/javascript/langgraph/overview)
- [Graph API: state, nodes, edges](https://docs.langchain.com/oss/javascript/langgraph/graph-api)
- [LangGraph kalıcılık](https://docs.langchain.com/oss/javascript/langgraph/persistence)
- [LangGraph Python genel bakış](https://docs.langchain.com/oss/python/langgraph/overview)
- [Next.js dokümanları](https://nextjs.org/docs)
- [Supabase dokümanları](https://supabase.com/docs)
- [Supabase PostgreSQL](https://supabase.com/docs/guides/database/overview)
- [Supabase Auth](https://supabase.com/docs/guides/auth)
- [Satır düzeyinde erişim politikaları](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [Supabase Realtime](https://supabase.com/docs/guides/realtime)
- [Next.js sunucu uçları](https://nextjs.org/docs/app/getting-started/route-handlers)

## Yerel proje takip aracı — U-26
Ana tarif uygulamasından ayrı, offline HTML: project-hub/index.html. Kaynak template.html ve docs/tracking/plan.json; kararlar/açık sorular dosyalardan derlenir. Öğretici teknik kavram sorularının okunabilir cevap özeti docs/technical/QUESTIONS.json içinde, önceki cevaplar revisions ile korunur. U-32: durum/ilerleme/engel soruları bu öğrenme arşivine alınmaz; NOW.md/açık konular ve konuşma geçmişinde tutulur. Üretici scripts/build_project_hub.py; her ilgili değişiklikte yeniden üretilir. Haricî servis, gerçek tarif backend'i veya deployment yok. Bakım: [tracking/README.md](../tracking/README.md).

## Gelecek fikirleri görünümü — U-27
Yerel takip aracının sol menüsündeki Gelecek fikirleri, docs/product/FUTURE-IDEAS.json üzerinden derlenir; arama/kategori filtresi ve kaynaklı ayrıntılar sunar. Ortak dolap, fotoğraf, sosyal paylaşım, hesapsız keşif ve Instagram fikirleri ana uygulamanın şu anki veri modeline veya teknik servislerine eklenmedi. Teknik entegrasyonları ileride değerlendirilir.

## Teknik olarak açık
Teknoloji ve servisler, yapay zekâ modeli, veri şeması, hesap kayıt/doğrulama ayrıntıları, birim dönüşümü, hata davranışları, iptal onayından vazgeçme ayrıntıları: [açık sorular](../OPEN-QUESTIONS.md).
