# Tasarım sözleşmesi — yerel proje defteri

Bu sözleşme yalnız U-26 ile istenen takip arayüzünündür; tarif uygulamasının marka/tasarım kararı değildir. Tasarım Codex seçimi, kullanıcı görsel kabulü henüz yok.

## İş ve yön
Kullanıcı projede nerede olduğumuzu, sonraki fazı, teknik ilişkileri ve öğrendiklerini hızla bulmak istiyor. Birinci ekran mevcut durum + sonraki iş; navigasyon genel bakış/fazlar/UML/teknik soru-cevap/kararlar/açık konular/gelecek fikirleri. U-27 gelecek fikirleri görünümü aynı details/arama/filtre dilini kullanır; bütün kayıtlar MVP dışında etiketi taşır.

Değerlendirilen yönler: (1) Kanban: iş takibine uygun ama henüz iş listesi/veri yok; (2) teknik wiki: kaynaklara güçlü ama ilk bakışta durum zayıf; (3) editoryal proje defteri: durum, plan ve öğrenme kaydını birleştirir. Üçüncü yön seçildi; ilk ikisi alternatif olarak kayıtlı. Kanban üzerinde sahte tamamlanma işaretleri oluşturulmadı.

## Görsel dil
- Açık nötr zemin #f5f6f7; beyaz yüzey #fff; ana yazı #172722, ikincil #5e6c66; sınır #dce3df.
- Koyu yeşil navigasyon #162b23; işlevsel vurgu #256348; sakin vurgu zemini #e9f1ec. Açık konular #865421 / #faf0e2. Renk yanında durum metni vardır.
- Sistem sans: Inter mevcutsa, -apple-system/BlinkMacSystemFont/Segoe UI/sans-serif. Font indirme yok. Başlık 30–44px; bölüm 23px; metin 16px; detay 14–15px; ikincil metadata 12–13px.
- Alanlar 12/16/20/24/28/32/44px. Ana radius 16px, satır/ayrıntı 8–12px. Gölge/gradient yok.
- Tek çizgili inline SVG navigasyon ikonları; ikonlar dekoratif, metin etiketli. Görsel/haricî varlık yok.
- Masaüstü 240px sidebar; 720px altında üstte yatay kaydırılan gezinme, tek sütun. Diyagramların kendi alanı yatay kayar; sayfanın tamamı taşmaz.
- Odak 3px görünür outline; gerçek button/input/select/details/summary; ekran okuyucu etiketleri; aramada sonuç sayacı.
- Giriş animasyonu yok; doğal kaydırma. Reduced motion medya kuralı. Menü durumları URL hash ile geri/ileri/yenilemede korunur.

## Durum ve doğruluk
Fazlar öneri; P0 devam ediyor, P1–P5 başlanmadı, P6 sonraya bırakıldı. Tarih/süre taahhüdü veya fake yüzde yok. Sayımlar gerçek kayıtlardan hesaplanır. Teknik cevaplar özet olarak etiketlenir. UML kavramsal öneri; fiziksel şema değil.

Arama: eşleşmeme mesajı, kategori/durum filtresi, temizlemeyle geri dönüş. Salt okunur kayıt; veri yazma formu yok. HTML dosyası offline çalışır, güncelleme üreticiyle yapılır.

## Kabul ve doğrulama
Hedef gözlemler: 1440px masaüstü ve 390px telefon; menü, faz açma, 3 diyagram seçimi, teknik arama/kategori, karar arama/tarihsel filtre, açık konular filtresi. Somut sonuçlar docs/tracking/VERIFICATION.md içinde. Kullanıcı kabulü/üretim yayını ayrı; henüz yok.
