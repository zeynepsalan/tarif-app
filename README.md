# Tarif

Dolaptaki malzemelerden tarif önermeyi amaçlayan web MVP projesi.

Şu anda ürün bağlamı, teknik kararlar, geliştirme planı ve ekip orkestrasyonu yönergeleri hazırlanmıştır. Tarif uygulamasının kodlanmasına henüz başlanmamıştır.

## Başlangıç
- Çalışma rehberi: [AGENTS.md](AGENTS.md)
- Son durum: [NOW.md](NOW.md)
- Bütün belgeler: [docs/README.md](docs/README.md)
- Ekip düzeni: [ORCHESTRATION.md](docs/development/ORCHESTRATION.md)
- Proje defteri: [project-hub/index.html](project-hub/index.html) dosyasını tarayıcıda aç.

## Proje defterini güncelleme
Python 3 ile çalışır; ek paket kurulumu gerektirmez.

```sh
python3 scripts/build_project_hub.py
python3 scripts/build_project_hub.py --check
```

Arayüz kaynağı `project-hub/template.html`, içerik kaynakları `docs/` altındadır. Üretilen `index.html` doğrudan düzenlenmez.
