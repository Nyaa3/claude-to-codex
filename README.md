# claude-to-codex

Skill Codex untuk membantu mengonversi plugin Claude Code ke struktur plugin Codex. Versi ini menyertakan evaluasi kegagalan dan panduan perbaikan berbasis bukti.

## Kemampuan

- Menginventarisasi manifest, commands, agents, skills, MCP, hooks, dan sumber pendukung.
- Mengubah commands menjadi skills dan mengadaptasi instruksi agents.
- Menyiapkan manifest `.codex-plugin/plugin.json` serta konfigurasi MCP yang dapat dipetakan.
- Menulis hasil ke folder baru dan mencatat batas kompatibilitas dalam `CONVERSION.md`.
- Memvalidasi struktur secara statis dan mengevaluasi kegagalan untuk perbaikan berikutnya.

## Instalasi

Clone repositori ini, lalu salin folder skill ke direktori skills proyek Anda. Contoh untuk Linux atau macOS dari folder proyek tujuan:

```bash
git clone https://github.com/Nyaa3/claude-to-codex.git /tmp/claude-to-codex
mkdir -p .agents/skills
cp -R /tmp/claude-to-codex/skill .agents/skills/claude-to-codex
```

Di Windows, salin isi folder `skill` ke `.agents/skills/claude-to-codex` dalam proyek tujuan. Mulai sesi Codex baru bila skill belum muncul.

## Penggunaan

Dalam Codex, berikan path plugin sumber:

```text
$claude-to-codex Konversi plugin ./my-claude-plugin ke Codex
```

Secara default hasil disimpan di folder saudara `my-claude-plugin-codex`. Periksa `CONVERSION.md` untuk fitur yang belum didukung dan pemeriksaan manual.

## Evaluasi dan validasi

Skill mengarahkan Codex untuk mendiagnosis kegagalan, memperbaiki hasil, dan menguji ulang. Saat merawat skill, perbaikan instruksi atau validator harus didukung kasus yang dapat direproduksi. Perubahan permanen memerlukan akses tulis ke skill. Skill tidak berjalan sendiri di latar belakang.

Validator dapat dijalankan dengan Python 3.9 atau lebih baru:

```bash
python3 .agents/skills/claude-to-codex/scripts/validate_plugin.py ./my-claude-plugin-codex
```

Validasi bersifat statis. Periksa perilaku hasil konversi dan konfigurasi MCP secara manual sebelum penggunaan. Hooks dan fitur yang tidak dapat dipetakan dicatat untuk peninjauan.

## Struktur

```text
skill/
├── SKILL.md
├── references/
│   ├── mapping.md
│   └── feedback.md
└── scripts/
    └── validate_plugin.py
```
