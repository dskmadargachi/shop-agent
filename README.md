# Rajesh Agent — rajeshshop.in

One repo, one push, one release: **Windows + Linux + Android** Agent together.

```
core/            shared shop rules (prices, batch/dedupe, limits) + tests
apps/windows/    Windows Agent v2.83 (Python GUI + Node WhatsApp/print server)
apps/android/    Android Agent v2.45 (Java + embedded Node/Baileys bridge)
apps/linux/      Linux Agent (CUPS printing; honest limits in its README)
.github/workflows/release.yml   one push -> 3 builds -> 1 release
VERSION          unified release version
```

Rules that never change:
- Install over the old version. Never uninstall.
- `config/` and `.wa-session/` are never in any package and never deleted.
- Owner UI English-only. Customer WhatsApp copy stays as-is.
- Android keeps the same package + signing key (GitHub Secrets only),
  so the APK installs over the old one.
- Existing repos `windows-agent` / `android-agent` stay untouched as backup
  until this monorepo's first release is device-proven.

Phase 2 (after first monorepo release works): merge the diverged copies of
`wa-baileys.js`, `sig-verify.js`, `pdf-verify-core.js` into `core/` one file
at a time with tests (`pdf-trust-store.js` is already identical).
