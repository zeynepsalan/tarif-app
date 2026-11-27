# Güncel kullanıcı akışları ve UI tanımları

Bu belge kullanıcının tarif ettiği davranışları kaydeder; çizilmiş veya doğrulanmış bir arayüz değildir.

## Giriş
Giriş ekranında e-posta ve şifre alanları bulunur. Kullanıcı aynı hesapla başka cihazdan kayıtlı dolabına ve aktif tarifine erişebilir. Realtime şimdilik kullanılmaz. Hesap altyapısı Supabase Auth olarak onaylandı; kayıt/doğrulama ve parola sıfırlama ayrıntıları henüz belirlenmedi.

## Dolap
Kullanıcı malzeme ekler, siler veya miktarını değiştirir. Ekleme hem hazır listeden hem elle ad yazarak mümkündür. Kullanıcı yazarken arama alanının altında malzeme önerileri çıkar ve tıklayarak seçilebilir. Basit yazım farklılıkları (yumurta/yumurtaa) ve ı/i gibi farklar aynı uygun önerileri gösterebilir. Bu arama benzerliği ürünleri otomatik birleştirmez. Tıklamasa da yazdığı ad kayıtlı adla harf büyüklüğü dışında tam eşleşiyorsa aynı üründür: Yumurta/yumurta aynı; yumurtaa farklı. Kullanıcı öneriyi seçmeden yeni ürün ekleyebilir; bu ürün yalnız kendisinde görünür. Tam eşleşme yoksa yeni ürün oluşur; sonraki Yumurta/yumurta girişleri bu yeni ürüne eşleşir. Aynı malzeme aynı birimle yeniden eklendiğinde miktar mevcut miktara eklenir; örneğin 200 g un + 300 g un = 500 g un. Bu, mevcut miktarı elle düzeltme işleminden ayrıdır. Birimleri ürün bazında biz belirleriz; yumurtada yalnız adet kullanılabilir. Her ürün genel birim havuzunun izinli alt kümesini sunar. Genel havuzda adet, gram, kg, ml ve litre vardır; kaşık/bardak ile malzeme girişi yoktur. Tariflerde asıl miktarın yanında parantez içinde yaklaşık su bardağı, çay bardağı, kaşık, çay kaşığı veya yemek kaşığı karşılığı gösterilebilir. Bu yaklaşık karşılıklar tüketim hesabında kullanılmaz.

Su, tuz, yağ ve baharat envanterin başında ayrı satırlardadır; hepsi varsayılan işaretlidir. Yalnız var/yok olarak tutulurlar; sayısal miktar takibi ve miktar düşümü yapılmaz. Baharat şimdilik su/tuz/yağ gibi esnek, tek var/yok seçeneğidir; türlere bölünmez.

## Öneri isteme
1. Kullanıcı kategori ve kişi sayısını belirler; zorluk için Kolay / Orta / Zor seçenekleri vardır.
2. “Sadece elimdeki malzemeler” başlangıçta açıktır. Açıksa malzemeler seçilen kişi sayısına yetecek miktarda bulunmalıdır. Kapalıysa tarif eldeki malzemelerin tamamını, bir kısmını veya hiçbirini kullanabilir.
3. “Tarif öner” ile öneri ister. Tek tarif/birkaç alternatif kararı ertelenmiştir.
4. Tarifte kişi sayısına göre malzeme miktarları, adımlar, süreler ve zorluk görünür.
5. İlk öneriden sonra düğme “Yeniden öner” olur. Reddedilen tarif sonraki çekilişten çıkarılır. Uygun ve dışlanmamış her kayıtlı tarif ile yeni tarif üretme seçeneği eşit ağırlıktadır. Yeni üretilen tarif veritabanına kaydedilir; reddedilirse o da çekiliş dışında kalır. Yeniden öner akışı dışında bu tarifler tekrar önerilebilir; kalıcı ret yoktur. Bütçe kısıtı veya yeni üretim başarısızlığında uygun mevcut tariflerden devam edilir; uygun kayıt da yoksa davranış henüz açık.
6. Kullanıcı henüz yapmadığı tarifi de favorilere kaydedebilir.

## Aktif pişirme — tüm tariflerde
Aktif tarif ve işaretlenen adımlar sayfa yenileme, siteyi kapatıp açma ve aynı hesapla başka cihazdan giriş sonrasında korunur.

Aynı anda yalnız bir aktif tarif olabilir. Sıra fikri henüz kararlaştırılmadı; eklenirse sıradaki tarif otomatik başlamaz, kullanıcı başlatır.
1. İlk eylem **“Tarifi yap”**tır; doğrudan “Tarifi yaptım” ile başlanmaz.
2. Tarif, Spotify benzeri ekran altındaki bara küçülür. Barda tarifin adı, sağında **||** görünür. Kullanıcı bunun tarifin mevcut olarak yapılmakta olduğunu göstermesini istedi; sembole bir duraklatma işlevi tanımlamadı.
3. Kullanıcı diğer bölümlerde dolaşıp envantere malzeme ekleyebilir.
4. Bara tıklanınca adım adım tarif sayfası açılır. Sol üstte ters ^, yani aşağı şevron vardır; tarif tekrar alt bara küçültülebilir.
5. Her adımın solunda küçük boş yuvarlak vardır. Tıklanınca dolu ve içinde tik olan duruma geçer. Kullanıcı tamamlanma yüzdesini görür. Yüzdenin hesaplama yöntemi ve işareti geri alma ayrıntıları henüz kararlaştırılmadı.
6. Adımları işaretlemek zorunlu değildir. Anlatımın en altındaki **“Tarifi yaptım”**, işaretlerden bağımsız olarak bütün tarifi tamamlanmış sayar.
7. Malzemelerin envanterden düşüleceğini söyleyen kısa onay alınır. Onay sonrası güncel envanterden bir kez düşülür. Pişirme sırasında eklenen malzemeler güncel miktara dahildir. [K-021](../decisions/DECISIONS.md)
8. Düşüm onayında vazgeçilirse mevcut tarif ekranına dönülür; bu işlem pişirmeyi iptal etmez, düşüm veya tamamlanma geçmişi oluşturmaz.
9. Tamamlanan tarif Geçmiş Tariflerim'de tek tarif başlığı altında, yapıldığı tarihlerle gösterilir; tekrar yapımlar ayrı tarif kartları oluşturmaz.

## İptal
Başlanan tarif iptal edilebilir. İptalde kullanıcıya onay sorulur. Tarifi yaptım demeden pişirmeyi iptal etmek, düşüm onayından vazgeçmekten ayrıdır. Onaylanan iptalde envanterden düşüm, malzeme tutma/rezervasyonu ve yapılmış tarif geçmişine kayıt yoktur. Favori olarak kaydedilmişse favori kaydı kalır; değilse ayrıca saklanması gerekmez. Gerçekte tüketilmiş malzeme varsa kullanıcı elle düşebilir.

Bu, üretilen tarifin ortak veritabanı kaydını silme kararı değildir; ortak kayıtların saklama/silme politikası belirtilmedi.
