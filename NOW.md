# Şimdi

## Güncel aşama — 2026-11-27
Bağlam/gereksinim toplama ve teknoloji seçimi aşamasındayız. Depoda bağlam belgeleri ve ayrı bir yerel HTML proje takip aracı var. Tarif uygulamasının tasarımı, kodu, paket/servis kurulumu, testi veya yayını henüz yapılmadı. Takip aracı U-26 kapsamında oluşturulup tarayıcıda kontrol edildi.

## Kesinleşenler
- Web MVP, kullanıcı ve yakın çevresi için. Dolap işlemleri, kategori/kişi sayısı/zorluk, yalnız eldeki malzemeler ve miktar yeterliliği kayıtlı.
- Tarif seçimi: uygun ve dışlanmamış her kayıtlı tarif + yeni üretim seçeneği eşit ağırlıklı; reddedilenler dışlanır, üretilenler saklanır.
- Tek aktif tarif, alt bar/adım takibi, cihazlar arası kaldığı yerden devam, onaylı bitirme/düşüm ve onaylı iptal.
- Mutfağım: Favorilerim ve tek tarif altında yapım tarihleriyle Geçmiş Tariflerim.
- TypeScript + Next.js/React + LangGraph TypeScript + Supabase PostgreSQL ve Auth. E-posta/şifre girişi; Realtime şimdilik yok.
- Arama önerileri basit yazım/ı-i farklarına toleranslıdır; yumurta/yumurtaa aynı uygun önerileri gösterebilir. Kimlikte harf duyarsız tam eşleşme korunur; kullanıcı ayrı ürün oluşturursa yalnız kendisinde görünür. Baharat esnek tek var/yok.
- Birimler ürün bazında belirlenir; yumurta yalnız adet. Tam ürün-birim listesi ve özel ürün birimi henüz hazırlanmadı.
- Yeniden öner zinciri dışında tekrar önerme serbest. Üretim/bütçe engelinde uygun mevcut tarifler kullanılır; geliştirme tariflerini Codex hazırlayacak, deployment başlangıç seti birlikte seçilecek.
- Ayrıntılar: [ürün](docs/product/PRODUCT.md), [akışlar](docs/product/FLOWS.md), [teknik](docs/technical/SPEC.md), [kararlar](docs/decisions/DECISIONS.md).

## Son işlem
2026-11-27, U-59 — Push başarılı: `origin` https://github.com/zeynepsalan/tarif-app.git olarak bağlandı. İlk commit `369ee6c`, `git push -u origin main` ile GitHub'a gönderildi; main artık origin/main'i takip ediyor. Bu başarılı sonucu belgeleyen son kayıt ayrıca commit/push edilecek. Takip sayfası --check, JSON doğrulaması, kimlik bilgisi desen taraması ve git diff --cached --check geçti. Ana tarif uygulaması veya deployment başlamadı. Sonraki pushlar mevcut izinler korunursa bu konuşmadan yapılabilir; her seferinde güncel Git/remote durumu kontrol edilir.

2026-11-27, U-59: Erişim düzeldi. GitHub CLI oturumu başarılı, GitHub ağı erişilebilir; uzak depo boş refs döndürdü. Yerel `main` Git deposu oluşturuldu, K-066 hedefi için ilk commit/push hazırlanıyor. Önceki erişim engelleri tarihseldir. Orkestrasyonun gerçek ajan/worktree akışı henüz kurulmadı; ana uygulama geliştirmesi başlamadı.

2026-11-27, U-58: Kullanıcı erişimin bu konuşmada düzeltilmesini ve ileride push isteğinde Codex'in işlemi yapabilmesini istiyor. Yeni oturum önerisi yerine mevcut Codex CLI konuşmasında /permissions ekranını açıp seçenekleri paylaşması istendi. Etkin sandbox sınırları henüz değişmedi; izinler kullanıcı arayüzünden değişince önce Git/ağ erişimi doğrulanacak, sonra K-066 hedefinde mevcut push yetkisiyle devam edilecek.

2026-11-27, U-57: Kullanıcı CLI resume sırasında konuşmanın başka uygulamada açık olduğunu bildirdi. Aynı konuşmayı zorlamak yerine proje dizininde yeni CLI oturumu açma ve AGENTS.md/NOW.md'den bağlamı kurup K-066 hedefindeki pushu tamamlama yönergesi verildi. Yeni oturumun izinleri henüz doğrulanmadı; commit/push hâlâ yapılmadı. Önceki resume komutu güncel öneri değildir.

2026-11-27, U-56: Kullanıcı Codex CLI kullandığını belirtti. On-request ve user reviewer ile proje dizinindeki mevcut oturumu yeniden açma komutu verildi; kurulu CLI yardımında seçenekler doğrulandı. Kullanıcı komutu çalıştırınca etkin izinler yeniden kontrol edilecek; yönetilen üst politika nedeniyle reddedilirse hata incelenecek. Henüz izin değişikliği veya push yok.

2026-11-27, U-55: Pushun önündeki çalışma ortamı izinleri açıklandı. GitHub hesabına giriş başarılı; çözüm oturuma .git yazma/GitHub ağ erişimi sağlamak. Doğru izin ekranını tarif etmek için kullanıcının hangi uygulamada bu sohbeti açtığı soruldu. Mevcut kısıtları belirleyen üst politika kaynağı henüz bilinmiyor; değiştirilmiş sayılmadı.

2026-11-27, U-53/U-54: Kullanıcı Codex'in doğrudan push yapmasını istiyor ve yetkilendirmiş durumda. Tekrar git init denendi: .git yazma engeli; git ls-remote DNS/ağ engeli. Gerekli değişiklik kullanıcı girişi değil, oturumun .git yazma ve GitHub ağ izinlerinin sağlanmasıdır (veya yazma yetkili connector). Bu oturum kendi izinlerini yükseltemiyor; izinler değişince mevcut hedefe güvenli push devam edebilir. Commit/push yapılmadı.

2026-11-27, U-52/K-066: Push hedefi https://github.com/zeynepsalan/tarif-app.git olarak belirlendi (main). Yerel Git deposu/origin henüz yok. Terminalde uzak erişim DNS/ağ engeliyle başarısız; GitHub connector depoyu görebiliyor ancak push yetkisi yok. Commit/push yapılamadı. Kullanıcının kendi terminalinde doğrulanmış GitHub CLI oturumu mevcut; terminal komutları paylaşıldı. Push tamamlandı olarak işaretleme; sonuç doğrulanmalı.

2026-11-27, U-51: Kullanıcının terminal ekran görüntüsüyle zeynepsalan GitHub CLI oturumunun başarılı/aktif olduğu doğrulandı (keyring, HTTPS). Önceki kısıtlı ortamın token hatası kullanıcı terminalindeki durumu yansıtmıyordu. GitHub girişi hazır; projede Git deposu/remote/push henüz kurulmuş değil. Önceki geçersiz token ifadeleri tarihsel gözlemlerdir; güncel kullanıcı terminali için geçerli değildir.

2026-11-27, U-50: Bu oturumdaki gh auth status hâlâ tokenı geçersiz bildiriyor. Önceki ağ kısıtları nedeniyle kullanıcının kendi terminalindeki gh auth status sonucu istenecek. Klasör Git deposu değil; bağlantı/push yapılmadı.

2026-11-27, U-49/TQ-009: GitHub CLI giriş ve oturum kontrolü adımları açıklandı. Henüz başarılı giriş doğrulanmadı; proje GitHub'a bağlanmadı.

2026-11-27, U-48: GitHub bağlantısı salt okunur olarak yeniden kontrol edildi. Klasör Git deposu değil, bağlı uzak depo yok. GitHub CLI zeynepsalan hesabını kayıtlı gösteriyor ancak tokenı geçersiz bildiriyor. Proje GitHub’a bağlanmadı, push yapılmadı.

2026-11-27, U-47: Orkestrasyon bilgilerinin dosya konumları kullanıcıya paylaşıldı. Ana kaynak ORCHESTRATION.md; roller agents/ altında, görev/rapor şablonu TASK-TEMPLATE.md içinde. Yeni karar veya kurulum yapılmadı; güncel yönetici tercihi K-065 ile 6.1-sol.

2026-11-27, U-46/K-065: Yönetici model tercihi 6.2-sol yerine 6.1-sol oldu (gpt-6.1-sol mevcut ajan seçeneklerinde var). Güncel rol/orkestrasyon/AGENTS.md kayıtları ve HTML defter güncellendi. K-058 değiştirildi olarak korundu; diğer rol ve Astra ön onay kuralları geçerli. Ana oturumun modeli değiştirilmedi, ajan çalıştırılmadı.

2026-11-27, U-45/K-064: Astra kullanımı öncesinde yöneticinin kullanıcıya danışması ve onay beklemesi şartı eklendi. K-063 değiştirildi olarak korundu; genel geçici model seçme yetkisi Astra istisnasıyla sürüyor. İlgili rol yönergeleri, AGENTS.md ve HTML defter güncellendi. Astra çalıştırılmadı.

2026-11-27, U-43/U-44, K-058–K-063: Ekip rolleri, model tercihleri, yönetici karar sınırları, worktree düzeni, merge öncesi ve sonrası test yükümlülükleri kaydedildi. ORCHESTRATION.md, rol yönergeleri ve görev/rapor şablonu hazırlandı; AGENTS.md bağlandı. İstenen yönetici modeli 6.2-sol bu oturumun ajan seçeneklerinde yok; sessiz alternatif seçilmedi. `.codex` salt okunur; otomatik ajan yapılandırması etkinleştirilmedi. Gerçek ajan/worktree/merge denemesi yapılmadı. Ana uygulama kodu ve P1 başlamadı.

2026-11-27, U-42: Uygulama geliştirmesinden önce ekip orkestrasyonunu kurma konusu yeniden aktif. Mevcut orkestrasyon notları incelendi; sırada ekip üyeleri/araçları ve görev dağılımını kullanıcıyla netleştirmek var. Henüz yeni ajan/otomasyon kurulmadı, P1 başlamadı.

2026-11-26, U-41/K-057: Kullanıcı sunucu yayını talebinden vazgeçti. K-056 değiştirildi olarak korundu; yayın işi iptal edildi. Sunucuda değişiklik yapılmadı, bağlantı/kurulum işine devam edilmeyecek. Önceki engel kayıtları tarihseldir.

2026-11-26, U-40/K-056: Proje defterinin `roku-vds` sunucusunda https://tarif-plan.zeynepsalan.com.tr/ adresine kurulması istendi. SSH bağlantısı bu ortamda `Operation not permitted` ile engellendi; sunucuda dosya/yapılandırma değişikliği yapılmadı. Yayın tamamlanmadı. Bu talep sonradan U-41 ile iptal edildi; [yayın kaydı](docs/development/DEPLOYMENT.md). Ana uygulama ve P0/P1 durumu değişmedi.

2026-11-26, U-39: Orkestrasyon öncesi push istendi. İlk kontrolde yerel Git deposu ve uzak depo yoktu; hedef kullanıcıya soruldu. .gitignore eklendi ve takip sayfasının kaynaklarla güncel olduğu doğrulandı. `git init -b main`, ortamın `.git` yazma kısıtı nedeniyle `Operation not permitted` hatası verdi; commit/push yapılamadı. Ayrıca GitHub CLI mevcut hesabın kimlik doğrulamasını geçersiz bildirdi. Devam için hedef depo, Git yazma erişimi ve gerekirse GitHub oturumu gerekiyor.

2026-11-26, U-38/K-055: Kullanıcı P1 öncesi geliştirme orkestrasyonunu konuşmak istiyor. [ORCHESTRATION.md](docs/development/ORCHESTRATION.md) görüşme kaydı açıldı; mevcut kurallar ve açık rol/araç/görev başlıkları ayrıldı. Henüz araç/ajan mimarisi seçilmedi veya çalıştırılmadı. P0 kapatılmadı, P1 başlamadı. HTML karar kaydı güncellendi. Tam geçmiş: [CHANGELOG.md](docs/history/CHANGELOG.md).

## Sıradaki işler — önerilen sıra, henüz kullanıcı kararı değil
1. Aktif konu U-44 ekip orkestrasyonunun işletilmesi. Rol/model tercihleri kayıtlı; yeniden sorma. 6.1-sol yönetici tercihiyle gerçek ajan yapılandırması/worktree erişimini netleştir. Önceki 6.2-sol kullanılabilirlik engeli bu güncel tercih için geçerli değil. Sonra sınırlı bir görevde atama, rapor, kabul ve merge sonrası test akışını doğrula; henüz denenmiş sayma.
2. Yeni malzeme kapsamı ve birim politikası cevaplandı, tekrar sorma. Veri/ekleme akışı hazırlanırken tam ürün-birim listelerini ve özel ürünün birimini netleştir; sıradaki iş veri modeli/geliştirme planını somutlaştırmak olabilir. Yeniden öner zincirinin teknik sınırı ve uygun tarif de yoksa davranış (A-16) ilgili akış tamamlanmadan önce ele alınacak.
3. Tarif önerisi ekranını tasarlamadan önce tek tarif/birkaç alternatif kararını yeniden aç (A-01). İsim/görsel dil, kişi sayısı/zorluk varsayılanları ve adım yüzdesi ayrıntıları da açık.
4. Projeyi deneme aşamasında tarifleri Codex hazırlayacak; deployment öncesi başlangıç seti kullanıcıyla belirlenecek. Model/sağlayıcı, sayısal bütçe ve barındırmayı o aşamada netleştir. Şimdi ücretli hizmet veya sağlayıcı seçilmiş sayma.

## Çalışma disiplini
Yalnız öğretici teknik kavram sorularını cevap özeti/kaynaklarıyla docs/technical/QUESTIONS.json içinde sakla. Durum/ilerleme/engel soruları bu listeye girmez; NOW.md/açık konular ve konuşma geçmişinde tutulur. Plan/karar/cevap değişince takip sayfasını yeniden üret ve --check çalıştır; bakım rehberi docs/tracking/README.md.

Her yeni oturumda [AGENTS.md](AGENTS.md) ve [belge dizini](docs/README.md) üzerinden bağlamı kur. Yeni bilgiyi ilgili belgeye, gerekiyorsa kararlara, kaynak günlüğüne, değişiklik günlüğüne ve buraya işle. Geçmiş kararları silme; değiştirildi olarak ilişkilendir. Cevaplanmış soruları yeniden sorma. Güncel açık konular: [OPEN-QUESTIONS.md](docs/OPEN-QUESTIONS.md).
