# Proje bilgileri dizini

Başlangıç: [AGENTS.md](../AGENTS.md) → [NOW.md](../NOW.md) → ilgili konu belgesi.

- [HTML proje defteri](../project-hub/index.html) · [güncelleme rehberi](tracking/README.md)
- [Önerilen faz planı](tracking/plan.json) · [teknik soru-cevaplar](technical/QUESTIONS.json)
- [Geliştirme orkestrasyonu ve ekip kuralları](development/ORCHESTRATION.md) · [görev/rapor şablonu](development/TASK-TEMPLATE.md)
- Rol yönergeleri: [Yönetici](development/agents/manager.md), [Uygulayıcı](development/agents/implementer.md), [Terra](development/agents/terra.md), [Bağımsız inceleyici](development/agents/reviewer.md)
- [Proje defteri yayın hedefi ve durumu](development/DEPLOYMENT.md)
- [Ürün fikri ve MVP kapsamı](product/PRODUCT.md)
- [Akışlar ve kullanıcının UI tanımları](product/FLOWS.md)
- [Teknik davranış ve veri kuralları](technical/SPEC.md)
- [Kategorili karar kayıtları](decisions/DECISIONS.md)
- [Açık ve ertelenen sorular](OPEN-QUESTIONS.md)
- [Gelecek fikirleri ve onay bekleyen öneriler](product/IDEAS.md) · [gelecek fikirleri HTML verisi](product/FUTURE-IDEAS.json)
- [Kullanıcı ifadelerinin kaynak günlüğü](history/USER-INPUTS.md)
- [Değişiklik günlüğü](history/CHANGELOG.md)
- [Başlangıç çalışma rehberi](history/INITIAL-GUIDANCE.md)
- [Yeniden düzenleme öncesi JSON](archive/product-context.before-reorganization.json)
- [Eski dosya yolunun yönlendirme kaydı](product-context.json)

## Kayıt düzeni
Güncel ürün ve teknik belgeleri geçerli davranışı anlatır. Kararlar dosyası kararın sahibini, kaynağını ve değişim durumunu gösterir. Kaynak günlüğü karar olmayan sözleri de korur. Değişiklik günlüğü yapılan işleri gösterir. Açık sorular cevaplanmamış konuları, fikirler dosyası MVP dışını ve önerileri tutar.

Kaynak kimlikleri U-01 gibi, karar kimlikleri K-001 gibi, açık soru kimlikleri A-01 gibidir. Bir değişiklikte etkilenen bütün katmanlar güncellenir. Mevcut kaydın üzerine yazarak eski fikri kaybetmek yerine eski karar `değiştirildi` olarak korunur. Henüz yaşanmamış işler geçmişe yapılmış gibi yazılmaz.

2026-11-24: Önceki konuşma bu tarihte eldeki sohbetten geriye dönük kayda geçirildi. Her mesajın gerçek gönderim saati bilinmiyor; kayıt sırası konuşma sırasıdır. Arşiv JSON, bu düzenleme öncesindeki birikmiş durumu değiştirilmeden korur.
