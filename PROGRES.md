# PROGRES Syarah al-Hikam

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-09 16:53 WIB · sumber: matan-saja_

- **Total: 0 / 305 unit** · buku.json: belum · tokoh: 0
- Bab 0 (muqaddimah): 0 / 0 unit
- Bab 1 (hikmah): 0 / 20 unit
- Bab 2 (hikmah): 0 / 20 unit
- Bab 3 (hikmah): 0 / 20 unit
- Bab 4 (hikmah): 0 / 20 unit
- Bab 5 (hikmah): 0 / 20 unit
- Bab 6 (hikmah): 0 / 20 unit
- Bab 7 (hikmah): 0 / 20 unit
- Bab 8 (hikmah): 0 / 20 unit
- Bab 9 (hikmah): 0 / 20 unit
- Bab 10 (hikmah): 0 / 20 unit
- Bab 11 (hikmah): 0 / 20 unit
- Bab 12 (hikmah): 0 / 20 unit
- Bab 13 (hikmah): 0 / 20 unit
- Bab 14 (hikmah): 0 / 4 unit
- Bab 15 (mukatabat): 0 / 2 unit
- Bab 16 (munajat): 0 / 39 unit

Status per agen:
- (belum ada)
<!-- OTOMATIS:SELESAI -->

## Posisi Terakhir
- **2026-12-09** — Fondasi repo dibuat Claude dari pola `udox14/mughtarrin`: perkakas (`parse`, `ambil`, `cari`, `cek_mutu`, `build`, `audit`, `cek_svg`, `gabung`), template pembaca tema **Abu-abu Batu + Emas Pudar**, aturan, prompt. `data.json` sementara = **kerangka matan saja** (264 hikmah dari OpenITI IAC; al-Mukatabat & al-Munajat dari OCR kasar OpenITI JK) untuk uji alat.
- **Berikutnya**: `PROMPT-SUMBER.md` (transkripsi Syarah asy-Syarqawi → `sumber/syarqawi.txt`), lalu `PROMPT-SAMPEL.md`.

## Keputusan Udox (2026-12-09)
- Kitab: *al-Hikam al-'Atha'iyyah* (Ibnu 'Athaillah as-Sakandari).
- Syarah yang **ditampilkan lengkap**: **asy-Syarqawi** (berpasangan Arab berharakat + terjemah, lafaz matan disorot).
- Penjelasan diperkaya dari **Ibnu 'Abbad, Ibnu 'Ajibah, dan Zarruq**; syarah al-Buthi dilewati (masih berhak cipta).
- Struktur per bahasan: matan & terjemah → (inti hikmah) → kosakata/istilah tasawuf → syarah asy-Syarqawi → penjelasan → dalil → catatan kritis → miskonsepsi → pelajaran & amalan → muhasabah; SVG hanya bila perlu; popup tokoh.
- **Satu bahasan per hikmah** (penomoran standar 264); syarah panjang dipecah menjadi beberapa bagian. Muqaddimah (biografi Ibnu 'Athaillah & asy-Syarqawi, kedudukan al-Hikam, cara membaca kitab tasawuf) di `buku.json`.
- Tema warna diserahkan ke Claude → **abu-abu batu (slate) + emas pudar**.
- Alat & alur kerja mengikuti `udox14/mughtarrin` (sub-agen paralel tidak saling menunggu, cek mandiri, SVG opsional diaudit di akhir).
- Sampel: **hikmah ke-1**.
- Jumlah jilid: ditetapkan setelah sumber diparse dan ukuran sampel diketahui (perkiraan awal 2–3 jilid; batas Kitabuna 10 MB per berkas).

## Sampel
- (belum)

## Acuan Emas
- (ditetapkan setelah sampel disetujui Udox)

## Catatan Sumber
- **Matan hikmah**: OpenITI `0709IbnCataAllahSikandari.HikamCataiyya.IAC00126BK1-ara1` → `sumber/openiti-hikam-IAC.txt` — 264 hikmah, satu baris per hikmah, bersih. Inilah pegangan **penomoran standar** (`python3 cari.py hikmah N`).
- **Syarah asy-Syarqawi (`sumber/syarqawi.txt`)**: ditranskripsi lengkap dan verbatim dari scan cetak **Dar al-Fikr** (Beirut), *Syarh al-Hikam* oleh Ibnu 'Abbad an-Nafzi ar-Rundi (Jilid 1–2 dalam satu volume, 230 hlm.) **wa bi-hamisyihi Syarh asy-Syaikh 'Abdullah asy-Syarqawi** (di bagian bawah garis pemisah pada 190 halaman berisi teks Syarqawi dari total 218 halaman isi: hlm. 3–114 & 121–226; URL: `https://archive.org/details/chorou7hikam`, berkas `charqaoui.pdf`). Dipotong ketat di bawah garis pemisah sehingga **nol** kebocoran teks Ibnu 'Abbad (`cari.py kitab "قال ابن عباد"` = 0; `cari.py kitab "انتهى"` = 3, seluruhnya milik asy-Syarqawi; 5 halaman acak hlm. 24, 65, 114, 160, 215 cocok kata per kata dengan scan).
- **Hasil parse (`sumber/laporan-parse.txt`)**: **18 bab · 311 bahasan induk · 316 unit · 51.137 kata** (matan + syarah): Bab 0 Muqaddimah (1 unit, 60 kata), Bab 1–14 Hikmah 1–264 (264 induk · 265 unit; `h16` dipecah `h16a`+`h16b` di jeda alami agar unit terpanjang wajar), Bab 15 al-Mukatabat (4 surat · 8 unit · 4.256 kata), Bab 16 al-Munajat (41 munajat · 41 unit · 5.672 kata), Bab 17 Penutup/kolofon 13 Syawal 1204 H (1 unit, 67 kata). **Hikmah tanpa syarah: 0.** Semua 33 baris di *PERLU DIPERIKSA* adalah variasi lafaz wajar antar-naskah (mis. `علامات` vs `علامة` di `h1`, `النجح` vs `النجاح` di `h26`, `خدمته` vs `طاعته` di `h196`) atau salah cetak cetakan Dar al-Fikr yang akan dikoreksi lewat `sumber/koreksi/` saat penulisan syarah.
- **Syarah pembanding (`sumber/rujukan/`)**:
  - `ibnu-abbad.txt`: *Ghaits al-Mawahib al-'Aliyyah* (Ibnu 'Abbad ar-Rundi, w. 792 H) — 258/264 hikmah dari teks digital bersih (`ablibrary.net/book_content/b/9625`).
  - `ibnu-ajibah.txt`: *Iqazh al-Himam fi Syarh al-Hikam* (Ibnu 'Ajibah, w. 1224 H) — 248/264 hikmah dari teks digital bersih Shamela (`ketabonline.com/ar/books/18425`).
  - `zarruq.txt`: belum ada teks digital bersih (scan OCR sangat rusak); merujuk pandangan Ahmad Zarruq dengan parafrase ilmiah tanpa mengutip lafaz harfiah.
- **Perkiraan ukuran awal (dari jumlah kata sumber)**: 51.137 kata × ~80 byte ≈ 4,1 MB (di bawah batas 9,5 MB; diperhalus ulang setelah sampel kalibrasi selesai dibangun).
- **Tokoh**: `sumber/tokoh-warisan.json` = 342 entri lengkap dari proyek Mughtarrin.

## Koreksi Naskah
- Salah cetak yang jelas **dikoreksi** lewat `sumber/koreksi/*.json` (`f`: `mt` matan / `sy` syarah); `data.json` tetap sama dengan sumber.

## Catatan Kalibrasi Ambang
- (diisi bila Udox mengizinkan perubahan `AMBANG`)
