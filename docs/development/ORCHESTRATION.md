# Geliştirme orkestrasyonu

Astra kullanımı gerekiyorsa yönetici gerekçesiyle önce kullanıcıya danışır; onay gelmeden Astra ajanı çalıştırılmaz (U-45/K-064).

## Durum — 2026-11-27
U-38/K-055 ile açılan görüşmede U-44 ile yönetici, uygulayıcı ve Terra rollerinin dağılımı kararlaştırıldı (K-058–K-063). Rol yönergeleri ve görev şablonu dosyalarda hazır. Çalışan ajan altyapısı, worktree veya merge işlemi kurulmuş/denenmiş değildir; ana uygulama geliştirmesi başlamadı.

## Roller ve modeller
- **Yönetici:** Kullanıcının doğrudan konuştuğu ajan. İstenen model `6.1-sol` (U-46/K-065). Görevleri böler, dağıtır; mevcut kararlar içinde karar verir, raporları değerlendirir, gerekirse revize ister, uygunsa onaylar ve sonuçları birleştirir. Sorunları ve gerekli karar sorularını kullanıcıya taşır. [Yönerge](agents/manager.md).
- **Uygulayıcı:** Varsayılan `6-luna` (bu oturumdaki kimlik: `gpt-6-luna`). Sınırları belli kod değişiklikleri, unit/integration testleri ve revizeler. Kendi görev dalında ve worktree'sinde çalışır. [Yönerge](agents/implementer.md).
- **Tasarım ve görsel test:** `6.1-terra` (bu oturumdaki kimlik: `gpt-6.1-terra`). Yöneticinin görevleriyle arayüz tasarımı, tarayıcı kontrolleri, responsive görünüm, form akışları ve tasarımın uygulanmasını doğrular. Kendi tasarımını da kontrol edebilir. [Yönerge](agents/terra.md).
- **Geçici uzman / bağımsız inceleyici:** Yönetici karmaşık kodlama, bağımsız kod doğrulaması veya tanımlanmamış gerekli iş için uygun modelde geçici ajan seçebilir. Bu seçim yeni varsayılan oluşturmaz. Bağımsız doğrulama istendiğinde ayrı ajan atanır. [Yönerge](agents/reviewer.md).

## Yöneticinin karar sınırları
1. Deployment kararlarını kullanıcıya sorar. U-41/K-057 ile iptal edilmiş proje defteri yayını yeniden yetkilendirilmiş sayılmaz.
2. Contextte değişiklik gerektiren konuda ilgili değişikliği kapsayan kayıtlı kullanıcı kararı yoksa kullanıcıya sorar.
3. Veri şeması veya program akışı değişikliğinde de ilgili kayıtlı karar yoksa kullanıcıya sorar. Kararı dosyalardan arar; eski veya ilgisiz bir kaydı dayanak göstermez.
4. Kabul kriterleri karşılanıp gerekli testler geçtiğinde kullanıcıya her merge için yeniden sormadan kabul verir ve ana dala merge yapabilir.
5. Merge sonrası ana daldaki birleşik ürünü yeniden test ettirir. Görev dalındaki başarılı test birleşik ürünün testinin yerine geçmez.
6. Mevcut karar kapsamındaki teknik uygulama tercihlerini yönetir; ürün karar yetkisi kullanıcıda kalır. Genel AGENTS.md ilkeleri geçerlidir.

## Worktree ve dosya sahipliği
- Farklı işleri yapan uygulayıcılar farklı worktree ve görev dalları kullanır.
- Normal düzen bir worktree için uygulayıcı ve tester'dır. Merge öncesi tester'ı yönetici belirler. Bağımsız doğrulama istendiğinde ayrı ajan şarttır.
- Yoğun koordinasyonda yönetici aynı worktree'ye birden fazla uygulayıcı ve bir yerel yönetici atayabilir.
- İstisnada da dosya başına tek yazar korunur; üst yönetici işin genel lideri olarak kalır. Görevlerde dosya sahipliği ve bağımlılıklar yazılır.
- Worktree oluşturma ve merge için gerçek Git deposu/yazma erişimi gerekir. U-39 sırasında `.git` yazma kısıtı görüldü; U-59 ile bu kısıt kalktı ve yerel main deposu oluşturuldu. Gerçek worktree/merge akışı henüz denenmedi.

## Görevden kabule akış
1. Yönetici [görev şablonunu](TASK-TEMPLATE.md) mevcut kararlar, kapsam, dal/worktree, dosya sahipliği ve kabul kriterleriyle doldurur; uygun ajanı atar.
2. Uygulayıcı küçük adımlarla kodlar, unit/integration testlerini çalıştırır ve sonucu raporlar. Gerekli revizeleri yapar.
3. Merge öncesindeki ürünü kimin test edeceğini yönetici belirler. Görsel/tarayıcı işleri Terra'ya, bağımsız inceleme gerekiyorsa ayrı inceleyiciye verilir.
4. Yönetici raporu yorumlar. Kabulü engelleyen bulgular varsa revize verir ve ilgili kontroller yeniden çalışır. Gerekli kontroller geçmiş ve kabul kriterleri karşılanmışsa sırf revize vermek için değişiklik istemez.
5. Yönetici kabul eder ve ana dala merge yapar. Sonra birleşik ana dal için uygun testleri atar; sonucu ayrıca kaydeder.
6. Başarısız test/engel varsa yönetici sonucu değerlendirir, görev kapsamındaki düzeltmeyi koordine eder; kullanıcı kararı gereken noktayı kullanıcıya sorar. Başarısız sonucu geçti olarak raporlamaz.

Bu akış talimatıdır; otomatik CI, branch protection veya yazılımsal bir merge engeli kurulmuş değildir.

## Kayıt ve mevcut tasarım rehberi
- Yeni oturumlar AGENTS.md → NOW.md → ilgili kaynaklar üzerinden bağlamı kurar. Her değişiklikte ilgili belgeler ve HTML defter güncellenir.
- Görev raporunda gerçek model, kapsam, değişen dosyalar, test edilen sürüm, test komutları/sonuçları, eksikler ve kabul durumu ayrılır. Yapılmamış kontrol açıkça belirtilir.
- Kullanıcı kabulü, test başarısı, merge ve deployment ayrı durumlardır.
- Tasarım/görsel test sorumlusu U-44 gereği Terra'dır. Önceki genel Roku Design rehberiyle birlikte uygulanır; yardımcı tasarım eleştirisi bu rol atamasını veya bağımsız kontrol şartını değiştirmez.

## Ortam doğrulaması ve açık noktalar
- Bu oturumun ajan aracında `gpt-6.1-sol`, `gpt-6-luna` ve `gpt-6.1-terra` seçenekleri mevcut. U-46/K-065 ile yönetici tercihi `6.1-sol` oldu. Önceki `6.2-sol` erişim engeli artık bu tercih için geçerli değil. Bu dosyaları güncellemek ana konuşmanın modelini değiştirmez; çalıştırılan gerçek model ayrıca raporlanır.
- Ortamın eşzamanlı ajan kapasitesi yönetici dahil dört. Bu bir kullanıcı kararı değildir; daha büyük ekip istenirse mevcut işler sıraya alınır veya uygun çalışma ortamı gerekir.
- U-44 sırasında `.codex` yolu salt okunurdu; U-59 ortamında dosya kısıtı kaldırıldı. Rol dosyaları hâlâ `docs/development/agents/` altında taşınabilir talimatlardır; otomatik ajan yapılandırması kurulmuş değildir. Geçmiş izin kısıtı güncel engel olarak sunulmaz.
- Model/rol tanımları ile gerçek bir görev devri ve worktree/merge akışı henüz uçtan uca denenmedi.
- U-44'te `agentıorunu yorumlayacak` bölümü yazım/kopyalama nedeniyle bozuk. Ham ifade kaynakta aynen korunmuştur; bunun üzerinden ek yetki türetilmedi. Rapor değerlendirme/revize/onay yükümlülüğü mesajın açık kalan diğer cümleleriyle kayıtlıdır.

Resmî ajan yapılandırma kaynağı (2026-11-27 kontrolü): https://learn.chatgpt.com/docs/agent-configuration/subagents . Yerel rol dosyası hazırlamak, çalışan oturumun modelini değiştirdiğinin kanıtı değildir.

## Tarihçe ve kapsam
U-44 ile seçilen yönetici modeli `6.2-sol`, U-46/K-065 ile `6.1-sol` olarak değiştirildi; önceki tercih K-058 ve kaynak günlüğünde korunur.

2026-11-26 U-38 ve 2026-11-27 U-42 sırasında araç/roller henüz seçilmemişti; bu görüşme durumu U-44 kararlarıyla ilerledi. Eski ifadeler kaynak günlüğünde korunur.

Bu orkestrasyon yazılımı geliştiren ekip içindir. Tarif önerisi için seçilen LangGraph akışı ayrıdır; geliştirme orkestrasyonunun LangGraph ile kurulacağı kararlaştırılmadı.
