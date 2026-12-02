# Kalender Rilis Film Bioskop Indonesia

[![Update kalender rilis](https://github.com/zainufri/rilis-film-id/actions/workflows/update-ics.yml/badge.svg)](https://github.com/zainufri/rilis-film-id/actions/workflows/update-ics.yml)

Feed kalender (`.ics`) berisi jadwal rilis film di bioskop Indonesia. Diperbarui otomatis setiap 12 jam dengan data dari [TMDB](https://www.themoviedb.org/).

## Langganan kalender

| | |
|---|---|
| **URL feed (`.ics`)** | `https://zainufri.github.io/rilis-film-id/rilis-film-id.ics` |
| **Tautan `webcal`** | `webcal://zainufri.github.io/rilis-film-id/rilis-film-id.ics` |
| **Halaman web** | <https://zainufri.github.io/rilis-film-id/> |

### Cara menambahkan

**Google Calendar** (lewat browser di komputer)
1. Di panel kiri, klik **+** di samping *Other calendars*.
2. Pilih **From URL**.
3. Tempel URL `.ics` di atas, lalu klik **Add calendar**.

Setelah ditambahkan, kalender ikut muncul di aplikasi Google Calendar di HP (pastikan sinkronisasi akunnya aktif).

**Apple Calendar** (iPhone/Mac)
- Buka halaman web di atas lalu tekan tombol **Subscribe**, atau
- Mac: **File → New Calendar Subscription** lalu tempel URL `.ics`.

**Outlook**
- **Add calendar → Subscribe from web**, lalu tempel URL `.ics`.

> **Catatan:** Aplikasi kalender menyegarkan feed langganan sesuai jadwalnya sendiri. Google Calendar biasanya butuh beberapa jam sampai sekitar 24 jam, jadi perubahan tidak langsung terlihat dan tidak bisa dipicu manual.

## Isi kalender

- Setiap film tampil sebagai event seharian penuh pada tanggal tayang di Indonesia.
- Judul memakai bahasa Indonesia (jika tidak ada, memakai judul asli). Deskripsi berisi sinopsis dan tautan ke halaman film di TMDB.
- Rentang waktu: 30 hari ke belakang sampai 365 hari ke depan.
- Tanggal diambil dari tipe rilis *Theatrical* dan *Theatrical (limited)* untuk region Indonesia (`ID`), bukan tanggal rilis global.
- **Tidak termasuk:** serial TV, rilis streaming/digital, dan film yang belum punya tanggal rilis di TMDB. Hasilnya bisa sedikit berbeda dari kalender IMDb.
- Tiap film punya `UID` tetap. Kalau jadwal tayang berubah, event di kalendermu ikut bergeser, bukan dobel.

## Cara kerja

1. GitHub Actions menjalankan `generate_ics.py` setiap 12 jam (juga bisa dijalankan manual).
2. Skrip mengambil daftar film dari TMDB, lalu mengecek tanggal rilis bioskop di Indonesia untuk tiap film.
3. Hasilnya ditulis ke `rilis-film-id.ics` dan dipublikasikan lewat GitHub Pages.

## Self-hosting

Ingin menjalankan feed serupa di repo sendiri?

1. **API key TMDB**: daftar di [themoviedb.org](https://www.themoviedb.org/) → Settings → API → buat key gratis (non-komersial).
2. **Salin repo**: fork repo ini, atau upload semua filenya ke repo publik milikmu.
3. **Tambahkan secret**: *Settings → Secrets and variables → Actions → New repository secret*.
   - Name: `TMDB_API_KEY`
   - Value: API key v3 atau Read Access Token v4.
4. **Aktifkan Pages**: *Settings → Pages → Source: GitHub Actions*.
5. **Jalankan pertama kali**: tab *Actions* → **Update kalender rilis** → **Run workflow**.

Feed-mu akan tersedia di `https://USERNAME.github.io/NAMA-REPO/rilis-film-id.ics`.

> **Penting:** jangan pernah menulis API key langsung di file atau membagikannya di tempat umum. Simpan hanya sebagai secret. Kalau key bocor, buat ulang di TMDB dan perbarui secret-nya.

### Kustomisasi (opsional)

Tambahkan variabel di bagian `env:` pada langkah *Generate ICS* di `.github/workflows/update-ics.yml`:

| Variabel | Default | Fungsi |
|---|---|---|
| `REGION` | `ID` | Kode negara untuk tanggal rilis |
| `LANGUAGE` | `id-ID` | Bahasa judul dan sinopsis |
| `DAYS_BACK` | `30` | Berapa hari ke belakang yang disertakan |
| `DAYS_AHEAD` | `365` | Berapa hari ke depan yang disertakan |

## Struktur repo

```
.
├── generate_ics.py                  # pembuat file .ics dari TMDB
├── site_index.html                  # halaman web dengan tombol subscribe
├── .github/workflows/update-ics.yml # jadwal otomatis + deploy ke Pages
└── README.md
```

## Atribusi

Data film berasal dari TMDB. Proyek ini untuk penggunaan non-komersial.

> This product uses the TMDB API but is not endorsed or certified by TMDB.
