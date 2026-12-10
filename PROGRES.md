# PROGRES Syarah al-Hikam

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-10 05:25 WIB · sumber: syarqawi_

- **Total: 5 / 316 unit** · buku.json: ✓ · tokoh: 24
- Bab 0 (muqaddimah): 1 / 1 unit · bab.json ✓
- Bab 1 (hikmah): 4 / 21 unit · bab.json ✓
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
- Bab 15 (mukatabat): 0 / 8 unit
- Bab 16 (munajat): 0 / 41 unit
- Bab 17 (penutup): 0 / 1 unit

Status per agen:
- (belum ada)
<!-- OTOMATIS:SELESAI -->

## Posisi Terakhir
- **2026-12-10** — **Sampel disetujui Udox; `PANDUAN.md` dikunci v1.0 & pengerjaan penuh dimulai (`PROMPT-PENUH.md`).** Memasuki Tahap 0 (penuntasan bahan bersama: `bab.json` Bab 2–17, Penutup `p1`, tokoh inti) diikuti fan-out paralel seluruh 310 unit tersisa dan audit akhir.
- **2026-12-09** — **Sumber selesai (`94c4b77`) & sampel kalibrasi selesai.** Transkripsi lengkap Syarah asy-Syarqawi (cetakan Dar al-Fikr, 190 halaman isi, 51.137 kata, 0 hikmah tanpa syarah) dan rujukan Ibnu 'Abbad & Ibnu 'Ajibah rampung. Seluruh bahan sampel (`buku.json`, `Bab 0`, `Bab 1`, `tokoh.json` 24 tokoh, `m1`, `h1` + SVG `cermin`, `h12` + koreksi salah cetak, `h16a`–`h16b` multi-bagian) telah lulus `cek_mutu.py` = 0, `cek_svg.py h1 --foto` = 0, inspeksi visual pembaca terang/gelap (desktop & HP 390px), dan **audit silang independen** (seluruh 5 temuan kritis & 5 penyempurnaan sudah diperbaiki).

## Keputusan Udox (2026-12-09)
- Kitab: *al-Hikam al-'Atha'iyyah* (Ibnu 'Athaillah as-Sakandari).
- Syarah yang **ditampilkan lengkap**: **asy-Syarqawi** (berpasangan Arab berharakat + terjemah, lafaz matan disorot).
- Penjelasan diperkaya dari **Ibnu 'Abbad, Ibnu 'Ajibah, dan Zarruq**; syarah al-Buthi dilewati (masih berhak cipta).
- Struktur per bahasan: matan & terjemah → (inti hikmah) → kosakata/istilah tasawuf → syarah asy-Syarqawi → penjelasan → dalil → catatan kritis → miskonsepsi → pelajaran & amalan → muhasabah; SVG hanya bila perlu; popup tokoh.
- **Satu bahasan per hikmah** (penomoran standar 264); syarah panjang dipecah menjadi beberapa bagian. Muqaddimah (biografi Ibnu 'Athaillah & asy-Syarqawi, kedudukan al-Hikam, cara membaca kitab tasawuf) di `buku.json`.
- Tema warna diserahkan ke Claude → **abu-abu batu (slate) + emas pudar**.
- Alat & alur kerja mengikuti `udox14/mughtarrin` (sub-agen paralel tidak saling menunggu, cek mandiri, SVG opsional diaudit di akhir).
- Sampel: **hikmah ke-1**.
- Jumlah jilid: **1 jilid tunggal** (`dist/Syarah-al-Hikam.html`, tetap memakai `jilid.json` bawaan; proyeksi seluruh kitab ~5,2–7,9 MB, di bawah batas Kitabuna 10 MB).

## Sampel
- **Status**: **disetujui Udox (2026-12-10)** (dibangun di `dist/Syarah-al-Hikam.html`, 0,83 MB, 0 galat).
- **Bahan bersama**: `syarah/buku.json` (Pengantar, Biografi Ibnu 'Athaillah & asy-Syarqawi, Rujukan, Cara Membaca & 5 Kaidah Sikap Ilmiah, Kamus 20 Istilah Tasawuf, Peta 18 Bab), `syarah/000/bab.json`, `syarah/001/bab.json`, `syarah/tokoh.json` (24 tokoh lengkap, kunci seragam `Abu al-…`).
- **Pilihan bahasan sampel** (semua di Bab 0 & Bab 1):
  - `m1`: Muqaddimah asy-Syarqawi (60 kata sumber) — menguji format `muqaddimah`.
  - `h1`: Hikmah ke-1 (272 kata sumber, 1 bagian) — wajib; memuat istilah rawan (*fana'*, *mukasyafat*, *riyadhah*, kalimat *"la farqa 'indahu bainal halain"*) serta **1 SVG `cermin`** (`h1.ex`, lolos `cek_svg.py h1 --foto` = 0 terang & gelap).
  - `h12`: Hikmah ke-12 (233 kata sumber, 1 bagian) — ditambahkan untuk menguji **hadits dha'if/maudhu'** (*"tafakkur sesaat lebih baik dari ibadah 70 tahun"*), atsar sahabat (Abu ad-Darda'/Ummu ad-Darda'), istilah rawan (*al-abdal*, *"tidak melihat selain Allah"*), dan **koreksi salah cetak** (`sumber/koreksi/h12.json`: `وحال قلبه` → `وجال قلبه`).
  - `h16` (`h16a` + `h16b`, total 706 kata sumber, **2 bagian**) — ditambahkan karena `h1` hanya 1 bagian; menguji **pemecahan multi-bagian** (`pm`/`ik` hanya di `h16a`, pengingat matan otomatis di `h16b`, `dl`/`nt`/`am`/`mh` hanya di `h16b`) sekaligus pelurusan ungkapan paling rawan (*wahdatul wujud* / *hulul* vs *wahdat asy-syuhud*).
- **Audit silang independen**: dilakukan oleh agen terpisah yang tidak ikut menulis. Seluruh 5 temuan kritis (ejaan *Fath al-Mubdi*, pelurusan hadits & akidah *al-abdal* di `h12`, terjemah `دُونَ` di `h16b`, sinkronisasi sanad Khalwatiyah al-Hifni–Mahmud al-Kurdi, kelengkapan tag tokoh di `h12`) dan 5 kelompok penyempurnaan (kehalusan terjemah, harakat washal `أَيِ`, penyeragaman kunci `Abu al-Hasan an-Nuri`, penyeragaman ejaan `akidah`/`dzikir`/`ma'rifah`/`muqaddimah`/`tafakkur`/`madzhab`/`-iyah`, diksi pesantren) serta duplikasi label judul Bab 1 dari uji layar sudah dibereskan. Seluruh `cek_mutu.py` = 0 dan `cek_svg.py h1` = 0.
- **Ukuran hasil & perkiraan seluruh kitab**:
  - 5 unit sampel (`1.271` kata sumber) menghasilkan **`118.440` byte** payload JSON → **`93,2 byte/kata sumber`** (rata-rata `23.688 byte/unit`).
  - Proyeksi seluruh kitab (`316` unit, `51.137` kata sumber, + ~`0,46 MB` overhead tetap template/CSS/buku/bab/tokoh/ayat): **~5,23 MB** (basis proporsi kata), **~7,38 MB** (basis campuran tetap per unit + proporsi kata), hingga **~7,95 MB** (batas atas basis rata-rata unit sampel yang relatif panjang).
  - **Keputusan `jilid.json`**: **1 jilid tunggal** (`Syarah-al-Hikam.html`), sesuai keputusan Udox.

## Acuan Emas
Setiap agen wajib membaca acuan emas ini sebelum menulis untuk menyelaraskan mutu terjemah, harakat, kedalaman penjelasan, kejujuran hadits, gaya bahasa pesantren, dan format HTML:
- **Bahasan 1 bagian + SVG + istilah rawan**: `syarah/001/h1.json`
- **Bahasan 1 bagian + hadits dha'if/maudhu' + koreksi cetak**: `syarah/001/h12.json`
- **Bahasan multi-bagian + pelurusan akidah**: `syarah/001/h16a.json`, `syarah/001/h16b.json`
- **Prosa pensyarah (Muqaddimah/Penutup)**: `syarah/000/m1.json`
- **Pengantar Bab**: `syarah/000/bab.json`, `syarah/001/bab.json`
- **Standar popup tokoh & kunci ejaan (`Abu al-…`)**: `syarah/tokoh.json`
- **Kaidah sikap & kamus istilah (dirujuk, tidak diulang panjang)**: `syarah/buku.json`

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
