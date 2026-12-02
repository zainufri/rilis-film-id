Kalender Rilis Film Bioskop Indonesia (`.ics`)
Feed kalender jadwal rilis film bioskop di Indonesia yang diperbarui secara otomatis setiap 12 jam menggunakan data dari TMDB.
Langganan Kalender (Subscribe)
Salin salah satu tautan di bawah ini untuk menyinkronkan jadwal rilis film langsung ke aplikasi kalendermu:
URL Feed (`.ics`): `https://zainufri.github.io/rilis-film-id/rilis-film-id.ics`
Tautan Langsung (`webcal`): `webcal://zainufri.github.io/rilis-film-id/rilis-film-id.ics`
Halaman Web: `https://zainufri.github.io/rilis-film-id/`
Cara Menambahkan ke Aplikasi Kalender
Google Calendar: Buka lewat browser → di panel kiri klik `+` pada bagian Other calendars → pilih From URL → tempel URL `.ics` di atas → klik Add calendar.
Apple Calendar: Buka File → New Calendar Subscription → tempel URL di atas (atau langsung buka tautan `webcal://`).
Outlook: Pilih Add calendar → Subscribe from web → tempel URL `.ics`.
> **Catatan Sinkronisasi:** Google Calendar menyegarkan feed langganan secara berkala (sekitar beberapa jam hingga maksimal 24 jam sekali) dari sisi server mereka, sehingga pembaruan tidak bisa dipicu secara instan dari sisi pengguna.
---
Cara Kerja & Informasi Data
Sumber Tanggal: Diambil dari tipe rilis Theatrical dan Theatrical (limited) khusus region Indonesia (`ID`) di TMDB. Film yang belum memiliki tanggal rilis resmi di basis data TMDB belum akan muncul.
Pembaruan Dinamis: Setiap film memiliki `UID` unik yang tetap. Jika jadwal tayang sebuah film maju atau mundur, jadwal di kalendermu akan otomatis bergeser tanpa membuat acara duplikat.
Atribusi: Proyek ini menggunakan TMDB API untuk keperluan non-komersial (tidak didukung atau disertifikasi oleh TMDB).
---
<details>
<summary><b>Panduan Self-Hosting (Untuk Developer)</b></summary>
Jika kamu ingin menjalankan atau memodifikasi feed serupa di repositori milikmu sendiri:
API Key TMDB: Daftar di themoviedb.org → Settings → API → buat API key gratis (non-komersial).
Fork / Clone Repositori: Salin seluruh file dari repositori ini ke repositori GitHub publik milikmu.
Tambahkan Secret: Buka Settings → Secrets and variables → Actions → New repository secret:
Name: `TMDB_API_KEY`
Value: API key v3 atau Read Access Token v4 milikmu.
Aktifkan GitHub Pages: Buka Settings → Pages → pada bagian Source, pilih GitHub Actions.
Jalankan Workflow Pertama Kali: Buka tab Actions → pilih workflow Update kalender rilis → klik Run workflow.
Kustomisasi (Opsional): Ubah variabel lingkungan (`env:`) pada berkas `.github/workflows/update-ics.yml` untuk menyesuaikan `REGION` (default `ID`), `LANGUAGE` (`id-ID`), `DAYS_BACK` (`30`), dan `DAYS_AHEAD` (`365`).
</details>
