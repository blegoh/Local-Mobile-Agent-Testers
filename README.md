# Local Mobile Agent Testers

Versi lokal yang terinspirasi dari [mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers), berjalan langsung di **Android Emulator lokal** dan dieksekusi oleh **Antigravity + ARTEMIS**.

## Struktur Proyek

- `personas.json` — Daftar persona pengguna (lansia font besar, dark mode cepat, low vision 200%, RTL Arabic, pengguna Indonesia).
- `AGENT_BRIEF.md` — Panduan misi dan format laporan bug untuk agen.
- `scripts/apply_persona.py` — Menerapkan `font_scale` dan `theme` (dark/light) persona ke emulator via `adb`.
- `scripts/reset_persona.py` — Mengembalikan setting emulator ke default.
- `scripts/summarize.py` — Menggabungkan laporan per persona menjadi `runs/<timestamp>/SUMMARY.md`.
- `.agents/skills/local-mobile-testers/SKILL.md` — Skill Antigravity agar bisa langsung dijalankan oleh Antigravity.

## Cara Menjalankan dengan Antigravity

1. Pastikan Android Emulator sudah menyala (`adb devices`).
2. Buka folder `/Users/blegoh/vibecode/local-mobile-testers` sebagai workspace di Antigravity.
3. Berikan perintah ke Antigravity, misalnya:
   > *"Jalankan local-mobile-testers untuk aplikasi `com.example.app` dengan persona `anna` dan `grace`"*
4. Antigravity akan otomatis mengatur emulator sesuai persona, menjalankan eksplorasi lewat ARTEMIS, mereset emulator, dan merangkum hasilnya di `runs/<timestamp>/SUMMARY.md`.
