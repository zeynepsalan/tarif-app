#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build an offline project tracker from the repository's recorded context."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def collect():
    decisions = []
    group = ''
    for line in (ROOT / 'docs/decisions/DECISIONS.md').read_text().splitlines():
        if line.startswith('## '):
            group = line[3:]
        match = re.match(r'- \*\*(K-\d+) — (.*?)\*\*:?\s*(.*)', line)
        if match:
            key, title, body = match.groups()
            historical = 'değiştirildi' in title.lower() or 'tarihsel' in title.lower()
            decisions.append(dict(id=key, title=title, body=body, group=group,
                                  status='historical' if historical else 'approved'))
    questions = []
    topics = {
        'A-01': 'Tek tarif mi, birkaç alternatif mi?',
        'A-02': 'Aktif tarifin korunması', 'A-03': 'Eş zamanlı pişirme',
        'A-04': 'Bitirme onayından vazgeçme', 'A-05': 'Adım ilerlemesi',
        'A-06': 'Birimler ve yaklaşık ölçüler', 'A-07': 'Malzeme adı eşleme',
        'A-08': 'Temel malzemeler ve baharat', 'A-09': 'Miktar yeterliliği',
        'A-10': 'Tekrar önerme sınırları', 'A-11': 'Filtre başlangıç değerleri',
        'A-12': 'Yapım geçmişinin gösterimi', 'A-13': 'Kalan teknik ayrıntılar',
        'A-14': 'İsim ve görsel sunum', 'A-15': 'İptal sonrası ortak tarif kaydı',
        'A-16': 'Üretim engeli ve boş tarif havuzu'
    }
    for line in (ROOT / 'docs/OPEN-QUESTIONS.md').read_text().splitlines():
        match = re.match(r'- \*\*(A-\d+) — (.*?)\*\*:?\s*(.*)', line)
        if match:
            key, title, body = match.groups()
            closed = title.startswith('Kapandı') or title.startswith('Temel gösterim kapandı')
            questions.append(dict(id=key, title=topics.get(key, title),
                                  recordedTitle=title, body=body, closed=closed))
    return dict(plan=json.loads((ROOT/'docs/tracking/plan.json').read_text()),
                qa=json.loads((ROOT/'docs/technical/QUESTIONS.json').read_text()),
                futureIdeas=json.loads((ROOT/'docs/product/FUTURE-IDEAS.json').read_text()),
                decisions=decisions, questions=questions,
                files=[dict(label=label, path=path) for label, path in [
                    ('Şu an / sıradaki işler', 'NOW.md'),
                    ('Ürün ve MVP kapsamı', 'docs/product/PRODUCT.md'),
                    ('Kullanıcı akışları', 'docs/product/FLOWS.md'),
                    ('Teknik gereksinimler', 'docs/technical/SPEC.md'),
                    ('Karar geçmişi', 'docs/decisions/DECISIONS.md'),
                    ('Açık sorular', 'docs/OPEN-QUESTIONS.md'),
                    ('Gelecek fikirleri', 'docs/product/IDEAS.md'),
                    ('Kullanıcı ifadeleri', 'docs/history/USER-INPUTS.md'),
                    ('Değişiklik günlüğü', 'docs/history/CHANGELOG.md'),
                    ('Takip arayüzü rehberi', 'docs/tracking/README.md')]])


def build():
    data = collect()
    encoded = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    template = (ROOT/'project-hub/template.html').read_text()
    return template.replace('__PROJECT_DATA__', encoded)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = ROOT/'project-hub/index.html'
    html = build()
    if args.check:
        if not output.exists() or output.read_text() != html:
            raise SystemExit('Takip sayfası güncel değil: python3 scripts/build_project_hub.py')
        print('Takip sayfası kaynak belgelerle güncel.')
    else:
        output.write_text(html)
        print(f'{output} ({len(html.encode())} bytes)')
