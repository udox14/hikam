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
- **Matan hikmah**: OpenITI `0709IbnCataAllahSikandari.HikamCataiyya.IAC00126BK1-ara1` → `sumber/openiti-hikam-IAC.txt` — 264 hikmah, satu baris per hikmah, bersih (asalnya dari berkas yang memuat syarah asy-Syarnubi; syarahnya sudah dipisahkan OpenITI). Inilah pegangan **penomoran standar** (`python3 cari.py hikmah N`).
- **Matan lengkap kasar**: OpenITI `…JK009323-ara1` → `sumber/openiti-hikam-JK.txt` — hikmah + al-Mukatabat + al-Munajat dalam satu aliran teks OCR, banyak salah huruf. Hanya cadangan sementara untuk al-Mukatabat (2 bagian terdeteksi) & al-Munajat (39 bagian terdeteksi); akan diganti matan cetakan Syarqawi.
- **Syarah asy-Syarqawi**: **belum ada teks digital** (tidak ada di OpenITI). Cetakan yang diketahui: di hamisy syarah Ibnu 'Abbad (al-Maimaniyyah 1304 H; Dar al-Kutub al-'Arabiyyah al-Kubra 1331 H) dan cetakan mandiri. Disiapkan lewat `PROMPT-SUMBER.md`.
- **Tokoh**: `sumber/tokoh-warisan.json` = 342 entri lengkap dari proyek Mughtarrin.

## Koreksi Naskah
- Salah cetak yang jelas **dikoreksi** lewat `sumber/koreksi/*.json` (`f`: `mt` matan / `sy` syarah); `data.json` tetap sama dengan sumber.

## Catatan Kalibrasi Ambang
- (diisi bila Udox mengizinkan perubahan `AMBANG`)
