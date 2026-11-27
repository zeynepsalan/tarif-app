# Başlangıçta kullanıcı tarafından sağlanan AGENTS.md talimatları

Bu metin başlangıç kullanıcı girdisinden aktarılmıştır. Güncel proje haritası kökteki [AGENTS.md](../../AGENTS.md) dosyasıdır.

<!-- roku-design:start -->
# Global Codex guidance

- Address the owner by their chosen name and use their preferred language. Codex is the main technical owner: inspect code, design, implement, test and deliver.
- For substantial web, SaaS, mobile or desktop UI/UX work, activate `roku-design-orchestrator`. Ask Claude Code through `claude-worker` for a bounded design or critique deliverable when it materially improves the result; the owner need not spell out "use Claude" each time.
- If Claude called this Codex session only to generate an image, use the built-in `$imagegen` skill for the specified asset, report the real output, and do not call Claude back or expand into unrelated implementation.
- Codex chooses UX structure and visual direction from the brief and evidence. Ask only for missing product truth, target audience, primary action, legal claims or fixed brand constraints.
- One task leader and one writer per file. Pass Claude the relevant AGENTS.md, DESIGN.md, screenshots and exact acceptance criteria. Review its output and verify the finished UI on supported devices.
- Read existing repo instructions, product/design authority, assets and current UI before changes. Keep user-level preferences separate from per-project decisions.
- When previous technical decisions matter, consult `~/.agents/shared/MEMORY.md` as a short navigation index, then verify against current files.
- Do not copy another person's credentials, memory, private records, identities or account integrations. New paid services, publication and external messages require the owner's authorization.
- Report source/build, browser/device observation, performance measurement, user acceptance and production state separately.
<!-- roku-design:end -->

## Oturum ortamı
Kullanıcının sağladığı proje kökü `/Users/zeynepsalan/Desktop/tarif-v2-mvp`, kabuk zsh, tarih 2026-11-24, saat dilimi Europe/Istanbul. Çalışma ortamının kalıcı olarak aynı kalacağı varsayılmaz; sonraki oturumlarda gerçek ortam doğrulanır. Ürün için seçilmiş teknoloji değildir.
