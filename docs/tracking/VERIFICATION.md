# Takip aracı doğrulaması — 2026-11-26

## Kaynak ve üretim
- scripts/build_project_hub.py ile tek HTML üretildi; --check güncellik kontrolü geçti.
- HTML içindeki uygulama script'i Node --check ile sözdizimi kontrolünden geçti.
- 47 karar/tarihsel kayıt, 16 açık/kapalı konu, 7 öneri faz, 3 teknik soru-cevap kaynaktan derlendi.
- JSON dosyaları okundu; yerel belge bağlantıları, plan kaynakları ve soru U kimlikleri doğrulandı.
- Haricî script/font/CSS yüklemesi yok; tarayıcı kaynak istekleri boş gözlendi.

## Tarayıcı gözlemi
Playwright bağlantısı gerçek çağrıyla doğrulandı. Yerel HTTP sunucusu sandbox tarafından engellendi; file:// navigasyonu araç tarafından engellendi. Aynı index.html içeriği about:blank belgesine document.write ile yüklenerek gerçek tarayıcıda render ve etkileşim testi yapıldı. Kullanıcının yerel tarayıcısında dosyaya çift tıklama ayrıca gözlenmedi. Kaynak dosya bağlantıları filesystem üzerinden doğrulandı; about:blank içinde tıklama testi yapılmadı.

- 1440 × 1050: genel bakış ve UML ekran görüntüleri incelendi; okunabilir hiyerarşi ve masaüstü yerleşimi görüldü.
- 390 × 844: genel bakış ekran görüntüsü incelendi; sayfa yatay taşmadı.
- 320px genişlikte altı görünümün tamamında document.scrollWidth <= viewport doğrulandı.
- Telefonda UML alanı kendi içinde yatay kayıyor; sayfanın tamamı taşmıyor.
- Faz planı açıldı, ikinci faz ayrıntısı tıklanarak açıldı; 7 faz mevcut.
- Teknik aramada Supabase tek sonuç verdi; eşleşmeyen metin açıklama gösterdi; temizleme ve LangGraph kategori filtresi tek doğru sonucu verdi.
- Tarihsel karar filtresi K-003, K-010, K-023 kayıtlarını gösterdi.
- Üç UML görünümü değiştirildi: sınıf görünümünde 9 kavramsal kutu; durum görünümünde iptal; aktivitede boş havuz açık notu var.
- Açık konularda kapanan filtresi 5 kaydı gösterdi; hepsinde çözüldü etiketi gözlendi.
- Gerçek Tab ile klavye focus-visible ve 3px solid outline gözlendi; Enter ile menü geçişi test edildi.
- Tarayıcı konsolunda hata/uyarı gözlenmedi.

Yerel kanıtlar: .work/hub-desktop.png, .work/hub-uml.png, .work/hub-mobile.png. Ekran görüntüleri ilk doğrulanmış yerleşimden; son küçük tarih/metin/model düzeltmeleri kaynak ve render kontrolünden geçti.

## Sınırlar
LCP/CLS/INP veya saha performansı ölçülmedi. Kullanıcı görsel kabulü henüz yok. Canlı yayın yok. Gerçek telefonda/başka tarayıcı motorunda test yapılmadı. Claude doctor AUTH_REQUIRED döndürdü; Claude incelemesi yapılmış sayılmaz. Tarif uygulaması için kod, servis kurulumu, test veya üretim yayını yapılmadı.

## U-27 ek kontrol — Gelecek fikirleri
Yeni menü 7. görünüm olarak açıldı; 6 fikir ve hepsinde MVP dışında etiketi var. Ortak dolap ayrıntısı eski/yeni kaynak geçmişiyle açıldı. Sosyal paylaşım filtresi 2, Hesap araması 1 sonuç verdi. Eşleşmeyen arama açıklama gösterdi; temizleyince 6 kayıt döndü. 1440 × 1000 ve 390 × 844 render incelendi; sayfa taşması yok. Konsolda hata/uyarı yok. Kanıtlar .work/future-ideas-desktop.png, .work/future-ideas-mobile.png. Aynı about:blank içerik yükleme yöntemi kullanıldı; file:// erişimi ayrıca denenmedi. Önceki bölümler tarihsel ilk doğrulama sayılarıdır; güncel karar sayısı 49, görünüm sayısı 7.
