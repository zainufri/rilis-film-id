# Kalender Rilis Film Bioskop Indonesia (.ics)

Feed kalender yang diperbarui otomatis dari TMDB, di-host gratis di GitHub Pages.

## Setup (sekali saja)

1. **API key TMDB**: daftar di themoviedb.org → Settings → API → minta key (gratis, non-komersial).
2. **Buat repo GitHub** (publik), upload semua file di folder ini.
3. Repo → *Settings → Secrets and variables → Actions → New repository secret*
   - Name: `TMDB_API_KEY`, Value: key dari langkah 1 (API key v3 atau Read Access Token v4 sama-sama bisa).
4. Repo → *Settings → Pages → Source: GitHub Actions*.
5. Tab *Actions* → jalankan workflow **Update kalender rilis** (Run workflow). Setelah hijau, feed tersedia di:
   - Halaman: `https://USERNAME.github.io/NAMA-REPO/`
   - Feed: `https://USERNAME.github.io/NAMA-REPO/rilis-film-id.ics`
   - Subscribe langsung: `webcal://USERNAME.github.io/NAMA-REPO/rilis-film-id.ics`

Setelah itu workflow berjalan sendiri tiap 12 jam.

## Cara subscribe (untuk pengguna)

- **Google Calendar**: Other calendars (+) → From URL → tempel URL `.ics`.
- **Apple Calendar**: File → New Calendar Subscription → tempel URL (atau buka link `webcal://`).
- **Outlook**: Add calendar → Subscribe from web.

Catatan: Google Calendar menyegarkan feed langganan sendiri tiap beberapa jam sampai ~sehari; tidak bisa dipaksa dari sisi feed.

## Kustomisasi

Atur lewat environment variable di workflow (`env:` pada langkah Generate ICS):
`REGION` (default `ID`), `LANGUAGE` (`id-ID`), `DAYS_BACK` (30), `DAYS_AHEAD` (365).

## Catatan

- Tanggal diambil dari tipe rilis *Theatrical* / *Theatrical (limited)* untuk region ID. Film yang belum punya tanggal di TMDB tidak akan muncul.
- Tiap film punya UID tetap, jadi kalau tanggalnya berubah, event di kalender pengguna ikut bergeser (tidak duplikat).
- Syarat TMDB: untuk penggunaan non-komersial dan wajib mencantumkan atribusi (sudah ada di halaman dan deskripsi event).
