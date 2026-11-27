# Ürün fikri ve kapsam

## Amaç ve kullanıcı
Kullanıcı evindeki/buzdolabındaki malzemeleri dijital bir dolapta tutar. Böylece dolabı tekrar araştırmadan hangi malzemelerin bulunduğunu görüp onlarla yapabileceği tariflere ulaşır. Odak, dolapta unutulan besinlerin değerlendirilmesidir. [U-01](../history/USER-INPUTS.md#u-01)

İlk platform web sitesidir. İlk MVP kullanıcı ve yakın çevresi içindir. Kullanıcı hesap açıp e-posta ve şifreyle giriş yapar; aynı hesapla farklı cihazdan dolabına erişir. Realtime şimdilik kullanılmayacak; farklı cihazdan kayıtlı verilere erişim kararı korunur. [K-001, K-014](../decisions/DECISIONS.md)

## MVP
- Dolabım/Envanterim: malzeme adı, miktarı ve birimi; ekleme, silme, miktar güncelleme. Bölümün kesin adı seçilmedi.
- Yazarken arama altında önerilen malzemeye tıklayarak seçim veya elle ad yazarak ekleme. Basit yazım/ı-i farkları benzer öneriler verir; bu otomatik ürün birleştirme değildir. Yeni eklenen ürün yalnız o kullanıcıya görünür. Büyük/küçük harf duyarsız tam eşleşen adlar aynı ürün; eşleşmeyen ad yeni ürün (`Yumurta`/`yumurta` aynı, `yumurtaa` farklı). Aynı malzeme aynı birimle tekrar eklenince miktarlar toplanır. İzinli birimler ürün bazında bizim tarafımızdan belirlenir; yumurta yalnız adet. Genel birim havuzu adet/gram/kg/ml/litre; kaşık/bardak girişi yok. Tariflerde parantez içinde yaklaşık mutfak ölçüsü karşılığı olabilir.
- Envanterin başında su, tuz, yağ ve baharat için ayrı var/yok satırları; varsayılan hepsi işaretli, kullanıcı değiştirmedikçe öyle kalır. Yalnız var/yok takibi yapılır. Baharat da şimdilik tek esnek var/yok seçeneği olarak su/tuz/yağ gibi davranır.
- Tarif kategorileri: Çorba, Kahvaltılık, Salata, Ana yemek, Tatlı, Aperatif. Liste genişleyebilir; önerilen ek kategoriler henüz onaylanmadı.
- Tarif öncesinde kişi sayısı; miktarlar buna göre hesaplanır.
- Başlangıçta açık olan “Sadece elimdeki malzemeler” seçeneği. Açıksa miktarlar seçilen kişi sayısına yetmelidir. Kapalıyken envanter tarif önerisini sınırlamaz.
- Kolay / Orta / Zor filtresi. Şimdilik daha ayrıntılı filtreleme yok.
- Yapay zekâ tarif üretimi, üretileni veritabanında saklama ve uygun kayıtlı tarifleri yeniden kullanabilme. Bütçe/üretim engelinde uygun kayıtlı tariflerle devam. Geliştirme denemesi tariflerini Codex hazırlayacak; deployment öncesi başlangıç tarif seti birlikte seçilecek, canlı sağlayıcı sonra belirlenecek.
- Yeniden önerme: reddedilen tarifler çekilişten dışlanır; uygun her kayıtlı tarif ve yeni üretim seçeneği eşit ağırlıktadır. Yeni üretilenler de kaydedilir, reddedilirse dışlanır. Yeniden öner akışı dışında tekrar önerilebilirler.
- Tarif içeriği: malzemeler, kişi sayısına göre miktarlar, yapılış adımları, hazırlık süresi, pişirme süresi, zorluk.
- Tüm tariflerde aktif pişirme, alt bar, isteğe bağlı adım işaretleme, ilerleme yüzdesi ve tamamla/iptal akışları. Aynı anda yalnız bir aktif tarif. Aktif tarif ve adım işaretleri sayfa yenileme, siteyi kapatıp açma ve aynı hesapla cihaz değişimi sonrasında korunur.
- Onaylı envanter düşümü; hatalı miktarlar elle düzeltilebilir.
- Mutfağım: **Geçmiş Tariflerim** (her tarif tek başlık altında, yapıldığı tarihlerle) ve **Favorilerim** (henüz yapılmamış tarifler de kaydedilebilir).

## MVP dışında
- Eksik görülen ürünler için ürün önerisi gönderme bölümü: gelecek fikri. Kişisel ürün ekleme ise MVP'de korunur.
- Ortak ev/ortak dolap: gelecek sürüm fikri; aynı envanterden ortak tüketim düşümü.
- Tarifi tamamlarken fotoğraf, uygulama içinde fotoğraflı/fotoğrafsız paylaşım, hesapsız güncel paylaşımları keşfetme ve Instagram'a ad/görselle paylaşım + uygulamaya bağlantı: gelecek fikirleri. Hesapsız kullanımda kişisel dolap/kayıtlı tarif oluşturulamaz. U-27; ayrıntılar IDEAS.md / FUTURE-IDEAS.json.
- Son kullanma tarihi takibi: MVP dışında; gelecek sürüm için ayrıca kesin taahhüt yok.
- Alerji ve beslenme tercihi filtreleri: gelecek sürüm fikri.
- Yüzdeyle eldeki malzeme kullanımını belirleme: MVP'de düğme/seçenek yaklaşımı tercih edildi; alternatif fikir korunuyor.

Akış ayrıntıları: [FLOWS.md](FLOWS.md). Teknik davranışlar: [SPEC.md](../technical/SPEC.md). Kararsız konular: [açık sorular](../OPEN-QUESTIONS.md).
