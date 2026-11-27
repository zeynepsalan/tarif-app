# Proje takip arayüzü

Kullanıcının U-26 talebiyle oluşturulan, tarif uygulamasından ayrı yerel HTML takip aracıdır. İnternetsiz açılır; haricî font, CDN, paket veya model çağrısı yoktur. Yayınlanmadı.

## Açma ve güncelleme
- Açılacak dosya: [project-hub/index.html](../../project-hub/index.html).
- Sayfa güncel verilerin oluşturulduğu ana ait anlık görüntüdür. Dosyalar değiştiğinde kendiliğinden canlı güncellenmez; Codex aşağıdaki üretimi her ilgili değişiklikte çalıştırır. Açık tarayıcıda sayfa yenilenir.
- Yeniden üret: `python3 scripts/build_project_hub.py`.
- Güncellik kontrolü: `python3 scripts/build_project_hub.py --check`.
- Elle düzenlenecek arayüz kaynağı: [template.html](../../project-hub/template.html). Oluşturulan index.html doğrudan düzenlenmez.

## İçerik kaynakları
- Önerilen fazlar/çıktılar/kabul ölçütleri: [plan.json](plan.json). Bunlar kullanıcı tarafından onaylanmış takvim veya tamamlanmış uygulama iddiası değildir.
- Gelecek fikirleri: [FUTURE-IDEAS.json](../product/FUTURE-IDEAS.json), açıklama kaydı [IDEAS.md](../product/IDEAS.md). Yeni kullanıcı fikrini sabit F kimliği, kaynak U kimliği ve MVP dışı kapsamıyla ekle. Eski fikir genişletilirse history içinde önceki kaynağı koru. Asistan önerilerini veya henüz değerlendirilmemiş alternatifleri kullanıcı tarafından istenen gelecek özellikleri gibi gösterme.
- Teknik soru-cevaplar: [QUESTIONS.json](../technical/QUESTIONS.json). Yalnız öğretici ve gelecekte yeniden okunabilecek teknik kavramları sakla (Supabase, LangGraph, veri modeli gibi). Proje ilerlemesi, açık konu kalıp kalmadığı ve devam engeli soruları burada yer almaz; NOW.md/açık konular/konuşma geçmişine kaydedilir. Kullanıcının gerçek öğretici sorusunu, cevabın okunabilir özetini, U kimliğini, tarihi ve kaynakları sakla. Eski cevabı silme; sonradan netleşeni `revisions` içinde ekle. Birebir transkript olmadığı arayüzde belirtilir.
- Kararlar: [DECISIONS.md](../decisions/DECISIONS.md), açık sorular: [OPEN-QUESTIONS.md](../OPEN-QUESTIONS.md). Üretici bu kayıtlardan okur.
- UML: template.html içindeki `classDiagram`, `stateDiagram`, `activityDiagram`. Diyagramlar mevcut kararlardan türetilmiş kavramsal taslaklardır; gerçek migration veya onaylı veri modeli değildir.

## Her ilgili değişiklikte
1. Asıl ürün/teknik/karar belgelerini güncelle. Kullanıcının yeni gelecek fikrini FUTURE-IDEAS.json ve IDEAS.md içinde işle; MVP kapsamına taşıma.
2. Öğretici teknik soru geldiyse QUESTIONS.json'a cevabıyla ekle; durum/ilerleme sorularını bu listeye alma; yeni kararlara göre önceki yanıtların revisions alanını güncelle.
3. Faz durumunu yalnız gerçekten yapılan işe göre değiştir; tahmini takvim veya sahte ilerleme yüzdesi ekleme.
4. Veri/akış değiştiyse ilgili UML çizimini güncelle. Gizli bir ürün kararını UML üzerinden dayatma; açık konuları belirt.
5. plan.json içindeki updated tarihini ve gerektiğinde teknoloji listesini güncelle.
6. Üreticiyi çalıştır ve --check ile doğrula. Arayüz davranışı değiştiyse tarayıcıda masaüstü ve telefon genişliğinde gözle.
7. NOW.md ve değişiklik günlüğüne ne yapıldığını kaydet.

U-32 ile yanlış sınıflandırılmış TQ-004/TQ-005 durum soruları [STATUS-QUESTIONS.json](../history/STATUS-QUESTIONS.json) geçmiş kaydına taşındı; HTML öğretici arşivinde gösterilmez. Kayıt kimlikleri yeniden numaralandırılmaz.

## Sınır
Bu arayüz geliştirme planını ve bağlamı izler; gerçek Supabase, kullanıcı girişi, tarif üretimi veya canlı proje yönetimi sunucusu kurmaz. Arama/seçim/açılır içerikler tarayıcıda çalışır; sayfada karar veya faz durumunu değiştiren yazma düğmeleri yoktur. Asıl kayıtlar depodaki dosyalardır.
