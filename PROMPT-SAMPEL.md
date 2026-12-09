Kerjakan **sampel kalibrasi** *Syarah al-Hikam* di repo `udox14/hikam` (branch `main`). Sampel ini menjadi **acuan emas** seluruh kitab: kualitas di atas kecepatan.

Prasyarat: `python3 ambil.py --daftar` tidak menampilkan peringatan KERANGKA MATAN SAJA (bila masih, jalankan `PROMPT-SUMBER.md` dulu).

1. Baca `AGENTS.md`, `PANDUAN.md`, `PROGRES.md`, `SVG.md`; lihat `contoh-svg/` (`python3 contoh-svg/pratinjau.py` → `contoh-svg/index.html`).
2. Bahan bersama versi sampel (boleh paralel):
   - `syarah/buku.json` → `python3 cek_mutu.py buku` = 0
   - `syarah/001/bab.json` → `python3 cek_mutu.py bab 1` = 0
   - `syarah/tokoh.json`: entri lengkap untuk tokoh yang muncul di bahasan sampel dan `buku.json` (salin/sesuaikan dari `python3 cari.py tokoh …` bila ada) → `python3 cek_mutu.py tokoh` = 0
3. **Hikmah sampel: hikmah ke-1** (*من علامة الاعتماد على العمل نقصان الرجاء عند وجود الزلل*). `python3 ambil.py h1` → `python3 cari.py rujukan h1` → tulis semua bagiannya → `python3 cek_mutu.py <id>` = 0 tiap bagian → `python3 cek_mutu.py h1` = 0. Satu SVG bila memang lolos uji 3 kalimat (SVG.md).
   Bila syarah hikmah 1 ternyata sangat pendek sehingga tidak menguji pemecahan bagian, tambahkan **satu hikmah lagi** yang syarahnya dipecah 2–3 bagian dan memuat hadits/istilah rawan (catat pilihannya di `PROGRES.md` → *Sampel*).
4. Muqaddimah asy-Syarqawi bagian pertama (`m1`) → `python3 cek_mutu.py m1` = 0.
5. `python3 build.py` → buka `dist/Syarah-al-Hikam.html`, periksa pengantar, Bab 1, hikmah sampel, dan `m1` (terang & gelap, layar HP). Bila ada SVG: `python3 cek_svg.py h1 --foto` dan lihat fotonya.
6. Audit silang oleh pihak yang tidak menulis: terjemah matan & syarah setia dan utuh, harakat benar (nahwu-sharf), lafaz matan di syarah tersorot, derajat hadits jujur, penjelasan memperdalam (tidak mengulang terjemah), istilah tasawuf diluruskan dengan tepat, bahasa hangat dan baku.
7. Catat ukuran hasil per kata (byte HTML ÷ kata sumber) dan perkiraan ukuran seluruh kitab di `PROGRES.md`; usulkan `jilid.json` bila > 9,5 MB.
8. Perbarui `PROGRES.md` (posisi: **sampel siap ditinjau Udox**), commit & push. **Jangan** mengunci PANDUAN dan jangan lanjut ke hikmah lain sebelum Udox setuju.
