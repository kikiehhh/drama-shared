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
| [kikiehhh/nicolas-projek](https://github.com/kikiehhh/nicolas-projek) | Kisah Nicol (Komplek Diamond) → Pararel Story, mulai lagi dari Eps. 1 (`home/episodes/knNN.json`) | `Nicol_yt.yml` (4 tahap sama + rantai), `satpam.yml` |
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
- Statistik channel (`yt_stats.yml`) sekarang menulis branch `loki-stats` di **rahasiadunia** (dulu fb-auto-poster).
- Saklar jadwal: bayu-projek → `drama_auto/config.json` `enabled`; nicolas-projek & rahasiadunia → variabel repo `REPO_ACTIVE=1`.
- Anti dobel posting: tiap repo punya `guard-state` sendiri (riwayat lama disalin saat cutover), `published.json` (Bayu),
  `posted.json` (Rosa), pencarian video di kanal (Nicol). Upload Bayu hanya di slot (06:00/19:00 + Short 18:00 WITA) dari
  release `drama-queue` bayu-projek; produksi jalan terus sampai `max_backlog` (4) episode siap.
- Rantai: job `chain` memicu produksi berikutnya lewat GITHUB_TOKEN; satpam tiap 10 menit sebagai cadangan. Lintas repo
  (bayu → nicol) butuh secret `CHAIN_PAT` (belum ada). Uji rantai tanpa produksi: `drama_yt.yml` `task=produce mode=chaintest`.
- Pembagian kunci Gemini: Bayu 2, 3, 6 (+4, 5) · Nicol 7, 8 (+10, 11) · Rosa GEMINI_API_KEY, 9 (+12, 1). Sisanya cadangan.
  Kunci yang kena 429 dicatat di `drama_auto/key_cooldown.json` sampai reset 16:00 WITA.
- Salinan review Drive (riplexyz45 / Loki Review): Pararel Story, Komplek Diamond (Home), Rahasia Dunia. Job terpisah,
  tidak pernah memblokir. Butuh `LOKI_GDRIVE_CLIENT_ID/SECRET/REFRESH_TOKEN` di tiap repo.
- Arc RS (Iqbal x Komplek Diamond, PR #40) ada di bayu-projek: internal ep17-ep21 = publik Eps.15-19.

## Jadwal tayang Pararel Story (t871u, mulai 10 Des 2026)

| WITA | UTC | Isi | Repo |
|---|---|---|---|
| 06:00 | 22:00 (hari sebelumnya) | episode Bayu baru | bayu-projek |
| 06:30 | 22:30 (hari sebelumnya) | Short episode Bayu itu | bayu-projek |
| 19:00 | 11:00 | episode Nicol baru | nicolas-projek |
| 19:30 | 11:30 | Short episode Nicol itu | nicolas-projek |

Slot 18:00 dihapus. Satu episode baru per serial per hari; episode diproduksi duluan dan ditahan (private + publishAt).
- Naskah Nicol baru: tulis `home/episodes/knNN.json` di nicolas-projek (format: `home/episodes/README.md`). Eps. 1 Diamond
  lama (dihapus pemilik) & draf nd02 lama tidak dihitung dan tidak disentuh.
- Kids Family sudah dihapus pemilik (t870u): tidak ada di repo mana pun yang baru.

## Registri suara (`cast/voices.json`)
Satu sumber suara untuk semua seri: `voice` + `voice_style` per tokoh, model TTS `gemini-2.5-flash-preview-tts`.
`tools/sync_shared.sh` di bayu-projek (dan nicolas-projek lewat mesin yang sama) menimpakan isinya ke roster sebelum
produksi. Ubah suara tokoh di sini saja. `niko` = duplikat Nicol, jangan dipakai. Iqbal = Achird (belum pernah tayang
dengan Puck; mengikuti PR #40).
