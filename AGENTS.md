# Proje çalışma rehberi

Astra kullanımı gerekiyorsa yönetici gerekçesiyle önce kullanıcıya danışır; onay gelmeden Astra ajanı çalıştırılmaz (U-45/K-064).

## Her yeni oturumda önce oku
1. Bu dosya: çalışma kuralları ve bilgi haritası.
2. [NOW.md](NOW.md): son durum, son işlem ve sıradaki işler.
3. [Belge dizini](docs/README.md): bütün proje kayıtlarına erişim.
4. İşinle ilgili güncel ürün/teknik dosyaları ve [kararlar](docs/decisions/DECISIONS.md).

## Her zaman geçerli kurallar
- Kullanıcıyla Türkçe konuş. Tercih edilen hitap adı henüz belirtilmedi; varsayma.
- Ürün fikrini kullanıcı belirler. Açık soruları, önerileri ve örnekleri kullanıcı kararı gibi kesinleştirme.
- Kullanıcının söylediği karar olmayan fikirleri, soruları, tereddütleri ve süreç talimatlarını da kaydet.
- Her yeni bilgi/değişiklikte ilgili güncel belgeyi, gerekiyorsa karar kaydını, kaynak günlüğünü, değişiklik günlüğünü ve NOW.md'yi aynı çalışma içinde güncelle. Kullanıcının tekrar istemesi gerekmez.
- Bilgi ararken önce bu haritayı ve ilgili dosyaları oku; gerekirse `rg` ile tüm `docs/` içinde ara. Geçerli cevap yoksa kullanıcıya sor. Yanıt gelene kadar açık olarak işaretle; cevap gelince uygun dosyaya işle.
- Bir kararı değiştirirken eski kaydı silme: eski kararın durumunu `değiştirildi` yap, yerine geçen kararın kimliğini ekle; yeni kararın kaynağını ve gerekçesini kaydet. Güncel belgeler yalnız geçerli davranışı açıkça anlatsın.
- Kaynak günlüğü geçmişin kanıtıdır; tarihsel ifadeler güncel kararların yerine geçmez. Çelişki varsa son açık kullanıcı kararı geçerlidir. Anlam belirsizse sor.
- Yeni bir oturumda sohbet hafızasına güvenme; proje bağlamını dosyalardan kur. Tam geçmiş gerekiyorsa kaynak günlüğü, karar geçmişi ve arşivi de oku.
- Tarif uygulamasının geliştirmesine kullanıcı istemeden başlama. U-26 ile yalnız ayrı HTML proje takip arayüzü ve öneri faz/UML planı oluşturma yetkilendirildi; bu ana uygulamayı kodlama veya yayınlama yetkisi değildir.
- HTML takip aracını güncel tut: her ilgili plan/karar/teknik cevap değişikliğinde docs/tracking/README.md akışını uygula. Yalnız öğretici, sonradan yeniden okunabilir teknik kavram sorularını (ör. Supabase nedir, veri modeli nedir) cevap özeti ve kaynaklarıyla docs/technical/QUESTIONS.json dosyasına ekle; durum/ilerleme/engel/sonraki adım sorularını bu bölüme ekleme, NOW.md/açık konular/konuşma geçmişinde tut; eski yanıtları revisions ile koru. python3 scripts/build_project_hub.py çalıştır, --check ile doğrula. Kullanıcının yeniden hatırlatmasını bekleme.
- Kullanıcı MVP sonrası fikir söylediğinde docs/product/FUTURE-IDEAS.json ve docs/product/IDEAS.md içinde kaydet; HTML sol menüsündeki Gelecek fikirleri bölümünü yeniden üret. Fikirleri MVP işine, onaylı takvime veya otomatik geliştirme talebine çevirme. Mevcut fikrin ayrıntısı değişirse history alanında eski kaynağı koru.
- Teknik tercihler, görsel tasarım, test sonucu, cihaz gözlemi, kullanıcı kabulü ve üretim durumunu birbirinden ayır; yapılmamış işi tamamlandı sayma.

## Ekip orkestrasyonu — U-44, K-058–K-063
- Her görevde [orkestrasyon kurallarını](docs/development/ORCHESTRATION.md) uygula. Kullanıcının doğrudan konuştuğu ajan yöneticidir; istenen model 6.1-sol (U-46/K-065). Uygulayıcı varsayılanı 6-luna; tasarım/tarayıcı/görsel test 6.1-terra. Gerçek model ve erişim durumunu dürüstçe bildir; bulunmayan modeli sessizce değiştirme.
- Yönetici görevleri dağıtır, raporları değerlendirir ve gerektiğinde geçici uzman/bağımsız inceleyici atar. Geçici model seçimi varsayılanı değiştirmez. Farklı işler farklı görev dalı/worktree'de; dosya başına tek yazar. Yoğun koordinasyonda bir worktree'ye birden çok uygulayıcı ve yerel yönetici atanabilir.
- Deployment kararlarını kullanıcıya sor. Context, veri şeması veya program akışı değişikliğini kapsayan kayıtlı karar yoksa kullanıcıya sor. Mevcut karar kapsamındaki uygulama işlerini gereksiz tekrar onaya bağlama.
- Unit/integration testleri uygulayıcıya aittir; merge öncesi tester'ı yönetici seçer. Kriterler karşılanıp gerekli testler geçince yönetici kabul/ana dala merge yapabilir. Ardından birleşik ana dalı ayrıca test ettirir. Bağımsız doğrulama istenirse ayrı ajan kullan; Terra kendi tasarımını test edebilir.
- [Rol yönergeleri](docs/development/agents/manager.md) ve [görev/rapor şablonu](docs/development/TASK-TEMPLATE.md) kullan. Bu belgeler otomatik yüklenen ajan yapılandırması veya çalışan altyapı kanıtı değildir. Ana uygulama kodlaması henüz başlamadı.

## Bilgiyi nerede bulursun?
- GitHub deposu: `https://github.com/zeynepsalan/tarif-app.git` (U-52/K-066). U-59 ile origin bağlandı, main → origin/main ilk pushu başarılı. Yeni depo oluşturma; her işlemde güncel dal/remote durumunu doğrula. Önceki erişim hataları tarihseldir; mevcut izinleri tekrar kontrol et.
- Proje defteri sunucu/subdomain yayını ve erişim durumu: [DEPLOYMENT.md](docs/development/DEPLOYMENT.md)
- Geliştirme orkestrasyonu görüşmesi / roller / görev düzeni: [ORCHESTRATION.md](docs/development/ORCHESTRATION.md)
- Kullanıcı için HTML proje defteri: [index.html](project-hub/index.html); bakım rehberi: [tracking/README.md](docs/tracking/README.md)
- Önerilen faz planı: [plan.json](docs/tracking/plan.json); teknik soru-cevap arşivi: [QUESTIONS.json](docs/technical/QUESTIONS.json)
- Fikir, hedef kullanıcı, kapsam: [PRODUCT.md](docs/product/PRODUCT.md)
- Kullanım akışları ve kullanıcının UI tarifleri: [FLOWS.md](docs/product/FLOWS.md)
- Teknik davranış, veri ve hesap kuralları: [SPEC.md](docs/technical/SPEC.md)
- Kullanıcı kararları ve değiştirilen kararlar: [DECISIONS.md](docs/decisions/DECISIONS.md)
- Açık sorular, ertelenen kararlar: [OPEN-QUESTIONS.md](docs/OPEN-QUESTIONS.md)
- Gelecek fikirleri, onaylanmamış öneriler: [IDEAS.md](docs/product/IDEAS.md); HTML gelecek fikirleri verisi: [FUTURE-IDEAS.json](docs/product/FUTURE-IDEAS.json)
- Kullanıcının ifadeleri: [USER-INPUTS.md](docs/history/USER-INPUTS.md)
- Yapılan belge/kod değişiklikleri: [CHANGELOG.md](docs/history/CHANGELOG.md)
- Eski bağlamın korunmuş hali: [arşiv](docs/archive/product-context.before-reorganization.json)

## Kullanıcının başlangıç çalışma rehberi
- Codex teknik sorumludur; mevcut talimatları, ürün/tasarım kaynaklarını ve varlıkları değişiklikten önce inceler.
- Esaslı UI/UX tasarımı veya uygulaması başladığında `roku-design-orchestrator` kullan; yararlı olduğunda `claude-worker` üzerinden sınırları belli tasarım/eleştiri al. Şu anki kayıt düzenleme işi tasarım başlatmaz.
- Her dosyanın tek yazarı ve işin tek lideri olsun. Başkalarına ait kimlik bilgisi, hafıza veya özel hesap verisini kullanma.
- Geçmiş teknik kararlar gerektiğinde `~/.agents/shared/MEMORY.md` bir gezinme indeksi olabilir; proje dosyalarından doğrula. Proje bağlamının asıl kaynağı bu depodur.
- Yeni ücretli hizmet, yayın ve dış mesajlar için kullanıcı yetkisi gerekir.
- Başlangıçta verilen rehberin tam metni: [INITIAL-GUIDANCE.md](docs/history/INITIAL-GUIDANCE.md).
