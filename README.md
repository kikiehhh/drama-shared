# drama-shared — cast, tempat & bank suara bersama (Bayu ⇄ Nicol)

Satu sumber cast untuk **bayu-projek** (Bayu Vlog / Kos Bu Darmi) dan **nicolas-projek** (Komplek Diamond /
Nicol), supaya crossover selalu nyambung: pemeran, sifat, suara, tampilan, tempat, dan bank suara sama.

## Isi

| Path | Isi |
|---|---|
| `cast/roster.json` | semua tokoh: nama, umur, peran, bio/sifat, catchphrase, suara Gemini, gaya suara |
| `cast/cast_looks.json` | tampilan tokoh (rig) |
| `cast/world/bible.json` | dunia bersama: `places`, `setting`, `komplek` (dipakai dua serial) |
| `cast/world/komplek.json` | Komplek Diamond |
| `cast/chars/`, `cast/loki_art/` | lembar karakter & contoh suara |
| `cast/memory/<seri>.json` | ingatan tokoh per serial (dibaca serial lain untuk crossover) |
| `voice_bank/` | bank suara bersama (append-only, tidak pernah dihapus) + `manifest.json` |
| `tools/` | skrip bersama: `sync_shared.sh`, `drive_review_copy.py`, `satpam_guard.py`, `save_state.sh`, `summary_status.py` |

## Alur sinkron (tanpa token tambahan, semua repo publik)

1. Tiap run produksi di bayu-projek / nicolas-projek menjalankan `tools/sync_shared.sh` → menyalin `cast/` ke repo itu.
2. Workflow `harvest.yml` di sini (tiap 30 menit) mengumpulkan tokoh **baru** dan baris suara **baru** dari kedua repo.
3. Mengubah tokoh yang sudah ada (sifat, suara, tampilan): ubah di **repo ini** (`cast/roster.json`). Tokoh baru boleh
   ditambahkan di repo serial mana pun; harvest akan menariknya ke sini.

# Tata letak baru (9 Des 2026, t859u) — untuk Loki v1 & siapa pun

| Repo | Isi | Workflow utama |
|---|---|---|
| [kikiehhh/bayu-projek](https://github.com/kikiehhh/bayu-projek) | Bayu Vlog / Kos Bu Darmi → Pararel Story | `drama_yt.yml` (1 Plan → 2 Naskah & Suara → 3 Render & Fisika → 4 Publikasi + Drive + rantai), `satpam.yml` (tiap 10 menit) |
| [kikiehhh/nicolas-projek](https://github.com/kikiehhh/nicolas-projek) | Komplek Diamond / Nicol → Pararel Story (playlist Kisah Nicol) | `Nicol_yt.yml` (4 tahap sama), `satpam.yml` |
| [kikiehhh/rahasiadunia](https://github.com/kikiehhh/rahasiadunia) | Rosa / Rahasia Dunia: Shorts, video panjang, FB/IG/TikTok, statistik, penjaga | `post.yml`, `yt_long.yml`, `yt_stats.yml`, `yt_manage.yml`, `watchdog.yml`, `daily_report.yml` |
| [kikiehhh/drama-shared](https://github.com/kikiehhh/drama-shared) | cast & bank suara bersama | `harvest.yml` |
| kikiehhh/fb-auto-poster | repo lama — arsip; jadwal dimatikan setelah cutover | — |

Untuk Loki:
- Skenario / permintaan Bayu: tulis ke `bayu-projek` `main` → `drama_auto/scenarios/`, `drama_auto/requests/<nama>.json`
  (`{"task": "produce"|"publish"|"both", "episode": "ep15"}`) — push memicu `drama_yt.yml`. Dulu: fb-auto-poster branch `drama-yt`.
- Tokoh baru / ubah sifat: `drama-shared` → `cast/roster.json`.
- Status produksi: `bayu-projek/drama_auto/episodes/*.json` (`status`), `published.json`, Issues berlabel `drama-yt-alert`.
- Penomoran: episode yang ditarik (ep10, ep11) tidak dihitung. Internal ep15 = **Eps. 13** (`drama_auto_number.py`).
- Panggil pemilik "bre" atau sesuai gaya chat sekarang, jangan "bree bos".
- Pemicu manual: Actions → workflow → Run workflow. `task=produce` aman diklik berkali-kali; upload hanya di slot jam tayang.
