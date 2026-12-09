Siapkan **teks sumber Syarah asy-Syarqawi 'ala al-Hikam** di repo `udox14/hikam` (branch `main`). Tugas ini butuh internet terbuka dan kemampuan membaca gambar scan, jadi dijalankan di Antigravity / laptop Udox, bukan di sandbox Claude. Kualitas transkripsi menentukan mutu seluruh buku: **teliti, lengkap, tidak ada yang terlewat.**

Matan 264 hikmah sudah ada (`sumber/openiti-hikam-IAC.txt`; lihat dengan `python3 cari.py hikmah 1-5`). Yang dicari adalah **syarah asy-Syarqawi** (w. 1227 H), plus matan al-Mukatabat dan al-Munajat dari cetakan yang sama.

## 1. Cari teks digital dulu (lebih cepat dan lebih bersih daripada OCR)
Telusuri: al-Maktabah asy-Syamilah (shamela.ws), al-maktaba.org, ketab.org, waqfeya.net, dan teks OCR di archive.org (berkas `_djvu.txt`). Kata kunci: `شرح الحكم العطائية للشرقاوي`, `شرح الشرقاوي على الحكم`, `الشرقاوي عبد الله بن حجازي الحكم`.
- Bila ada teks digital yang lengkap dan bersih: pakai itu, **lalu cocokkan 5 halaman acak dengan scan cetakannya**.
- Bila tidak ada: lanjut ke langkah 2.

## 2. Dapatkan scan cetakan
Bila Udox sudah menaruh PDF di `sumber/scan/`, pakai itu. Bila belum, cari di archive.org dan sejenisnya. Cetakan yang diketahui:
- Syarqawi di **hamisy** (pinggir) syarah Ibnu 'Abbad: al-Mathba'ah al-Maimaniyyah 1304 H (1887 M); Dar al-Kutub al-'Arabiyyah al-Kubra, Mesir 1331 H.
- Cetakan **mandiri** Syarqawi (lebih mudah dibaca), misalnya terbitan Dar Ihya' al-Kutub al-'Arabiyyah atau cetakan pesantren Indonesia (al-Haramain, Toha Putra, dll.).

Utamakan cetakan mandiri yang jelas. Bila hanya ada cetakan hamisy, **hati-hati: yang ditranskripsi hanya teks asy-Syarqawi di pinggir halaman, jangan sampai tercampur teks Ibnu 'Abbad di tengah.** PDF disimpan di `sumber/scan/` (tidak di-commit; sudah di `.gitignore`). Catat judul cetakan, penerbit, tahun, dan URL di `PROGRES.md` → *Catatan Sumber*.

## 3. Transkripsi ke `sumber/syarqawi.txt`
Formatnya (dibaca oleh `sumber/parse.py`):
```
=== MUQADDIMAH | hlm 2
<khutbah & pengantar asy-Syarqawi; satu paragraf satu baris>
=== BAB 1 | <judul bab Arab bila tercetak>          ← hanya bila cetakan memang punya pembagian bab
=== HIKMAH 1 | hlm 3
--- MATAN
<teks hikmah sebagaimana tercetak>
--- SYARAH
<syarah; satu paragraf satu baris; pergantian halaman ditandai [[hlm 4]] di tempatnya>
=== HIKMAH 2 | hlm 5
…
=== MUKATABAT 1 | hlm 210
--- MATAN
--- SYARAH
=== MUNAJAT 1 | hlm 230
--- MATAN
--- SYARAH                                          ← boleh kosong bila Syarqawi tidak mensyarahnya
=== PENUTUP | hlm 240
<penutup/kolofon asy-Syarqawi>
```
Aturan transkripsi:
- **Lengkap dan apa adanya.** Tidak meringkas, tidak menambah, tidak "membetulkan" gaya bahasa. Tanda kurung yang mengapit lafaz matan di dalam syarah **dipertahankan**, misalnya `(من علامة الاعتماد على العمل) أي …`.
- **Tanpa harakat** (hapus harakat cetakan bila ada), tanpa tatwil. Huruf ditulis sesuai kaidah imla' yang benar (ى/ي, ة/ه, hamzah) bila cetakan jelas maksudnya.
- **Buang**: nomor halaman cetak, kepala halaman (*running header*), catatan kaki penerbit, tanda tangan penyalin, dan teks hamisy yang bukan Syarqawi.
- Salah OCR dibetulkan saat transkripsi. Salah cetak **asli** dari penerbit dibiarkan; nanti dikoreksi lewat `sumber/koreksi/` oleh penulis syarah.
- **Penomoran hikmah memakai penomoran standar 1–264** (urutan `python3 cari.py hikmah N`). Bila cetakan memberi nomor lain atau menggabungkan dua hikmah dalam satu syarah:
  - pisahkan syarahnya pada titik mulai hikmah berikutnya (biasanya ditandai kurung lafaz matan hikmah berikutnya);
  - bila benar-benar tidak bisa dipisah, taruh seluruh syarah di nomor pertama dan biarkan `--- SYARAH` nomor berikutnya kosong; catat di `PROGRES.md`.
- Bagian `--- MATAN`: bila cetakan menulis hikmah utuh sebelum syarahnya, salin itu. Bila cetakannya **mamzuj** (matan hanya muncul berkeping-keping di dalam kurung syarah), rangkai matan dari keping-keping itu; bila ragu, ambil dari `cari.py hikmah N` lalu sesuaikan dengan lafaz cetakan.

### Kerja paralel (disarankan)
Bagi halaman scan ke beberapa agen. Tiap agen menulis `sumber/transkrip/part-NN.txt` (NN = 01, 02, … urut halaman) dengan format yang sama. Bila sebuah bagian mulai di tengah syarah, langsung tulis teksnya (tanpa `===`) dengan `[[hlm N]]` di awal; bila mulai di tengah matan, awali dengan `--- MATAN`. Setelah semua selesai:
```
cat sumber/transkrip/part-*.txt > sumber/syarqawi.txt
```

## 4. Parse & periksa
1. `python3 sumber/parse.py` → baca `sumber/laporan-parse.txt`:
   - 264 hikmah semuanya ada; **"Hikmah tanpa syarah"** hanya yang memang digabung (dan tercatat);
   - bagian **PERLU DIPERIKSA** kosong atau setiap barisnya sudah dijelaskan (beda lafaz antar-naskah yang wajar boleh, salah nomor tidak boleh);
   - jumlah al-Mukatabat & al-Munajat sesuai cetakan;
   - unit terpanjang wajar (≤ ±600 kata).
2. Cocokkan **5 halaman acak** dengan scan: awal–akhir halaman lengkap, tanpa kepala halaman, tanpa teks hamisy Ibnu 'Abbad.
3. `python3 cari.py kitab "قال ابن عباد"` dan `python3 cari.py kitab "انتهى"`: periksa bahwa temuannya memang ucapan asy-Syarqawi, bukan teks lain yang bocor.
4. `python3 ambil.py --daftar` tidak lagi menampilkan peringatan KERANGKA MATAN SAJA.

## 5. Syarah pembanding (sangat dianjurkan, tidak wajib)
Bila tersedia teks digital yang bersih (Shamela/OpenITI), siapkan `sumber/rujukan/<nama>.txt` dengan penanda yang sama (`=== HIKMAH N`, `=== MUKATABAT N`, `=== MUNAJAT N`, penomoran standar), satu berkas per kitab:
- `ibnu-abbad.txt`: *Ghaits al-Mawahib al-'Aliyyah* (Ibnu 'Abbad an-Nafzi ar-Rundi, w. 792 H)
- `ibnu-ajibah.txt`: *Iqazh al-Himam fi Syarh al-Hikam* (Ibnu 'Ajibah, w. 1224 H)
- `zarruq.txt`: salah satu syarah Ahmad Zarruq (w. 899 H)

Cek: `python3 cari.py rujukan h1`. Tanpa berkas ini, penulis syarah dilarang mengutip lafaz syarah lain secara harfiah.

## 6. Selesai
1. Catat di `PROGRES.md` → *Catatan Sumber*: cetakan yang dipakai (+URL), jumlah halaman, jumlah entri, hikmah yang digabung/bermasalah, isi laporan parse, rujukan yang tersedia, dan **perkiraan ukuran** (jumlah kata total × ±80 byte ≈ ukuran HTML; bila > 9,5 MB, usulkan pembagian jilid per bab).
2. `git add -A && git commit -m "Sumber: syarah asy-Syarqawi + data.json" && git push`
3. Kabari Udox: sumber siap, sampel bisa dimulai.
