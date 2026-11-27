# Proje defteri yayını

## Güncel durum — iptal
U-41 / K-057: Kullanıcı yayın talebinden vazgeçti. Sunucuda değişiklik yapılmadı. Aşağıdaki hedef ve adımlar tarihsel kayıttır; yeni talep olmadan yürütülmez.

## Kullanıcı hedefi — 2026-11-26, U-40 / K-056
- Kaynak: `project-hub/index.html`; üretim kaynağı `project-hub/template.html` ve belge verileri.
- Hedef sunucu: `roku-vds` SSH bağlantı adı.
- Hedef adres: https://tarif-plan.zeynepsalan.com.tr/
- Yetkilendirilen yayın, mevcut HTML proje defteridir. Ana tarif uygulaması henüz geliştirilmedi.

## Doğrulanmış durum
- Yerel SSH bağlantı tanımı mevcut.
- `ssh -o BatchMode=yes -o ConnectTimeout=10 roku-vds ...` bağlantısı ortam tarafından `Operation not permitted` ile engellendi. Sunucuya komut gönderilemedi.
- DNS kontrolü de yerel ağ kısıtıyla engellendi; HTTPS isteği alan adını çözemedi. Bunlar alan adının gerçekte yanlış yapılandırıldığını kanıtlamaz.
- Sunucunun web sunucusu, mevcut siteleri, DNS hedefi ve sertifikası doğrulanmadı. Dosya aktarımı, yapılandırma veya servis yeniden yükleme yapılmadı; yayın tamamlanmadı.

## Tarihsel devam planı — iptal edildi
1. Sunucudaki mevcut reverse proxy/web sunucusunu ve bu alan adına ait yapılandırmayı incele; mevcut siteleri koru.
2. `python3 scripts/build_project_hub.py` ve `--check` çalıştır.
3. Sayfanın `../docs/...`, `../AGENTS.md` ve `../NOW.md` gibi kaynak bağlantılarını denetle; yayın dizinini ve gerekli belge kapsamını buna göre düzenle. Tek HTML dosyasını kopyalamak kaynak bağlantılarını tek başına sağlamaz.
4. Mevcut sunucu düzenine uygun ayrı site ve geri alınabilir dağıtım oluştur; DNS ve HTTPS sertifikasını doğrula.
5. HTTPS ana sayfasını, HTTP yönlendirmesini, kaynak bağlantılarını ve tarayıcıdaki temel gezinmeyi kontrol et. Gerçek yayın sonucunu bu dosyada ve NOW.md içinde kaydet.

Push talebi (U-39) ayrıdır; henüz uzak Git deposuna gönderim yapılmadı.
