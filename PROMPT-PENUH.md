Sampel *Syarah al-Hikam* sudah **disetujui Udox**. Kerjakan **seluruh kitab sampai kelar** di repo `udox14/hikam` (branch `main`) dengan **banyak sub-agen paralel yang tidak saling menunggu** (PANDUAN §7). Kualitas tetap setara acuan emas; kecepatan datang dari alur, bukan dari menurunkan standar.

## 0. Sekali di awal (orkestrator)
1. Ubah kepala `PANDUAN.md` menjadi **DIKUNCI v1.0** + tanggal; catat berkas acuan emas di `PROGRES.md`; pastikan `jilid.json` sesuai keputusan Udox. Commit & push.
2. Baca `AGENTS.md`, `PANDUAN.md`, `PROGRES.md`, `SVG.md`, acuan emas. Setiap sub-agen wajib membaca keempat berkas aturan + acuan emas sebelum menulis.

## 1. Tahap 0: bahan bersama (paralel satu sama lain; selesai sebelum fan-out)
- Semua `syarah/NNN/bab.json` yang belum ada → `cek_mutu.py bab N` = 0.
- Muqaddimah asy-Syarqawi (`m2`, …) dan Penutup (`p1`, …) bila ada → `cek_mutu.py m` / `cek_mutu.py p` = 0.
- Tokoh: `python3 cari.py nama` → bagi tokoh teratas yang belum ada ke 3–5 agen, masing-masing menulis `syarah/tokoh-tambahan/tahap0-N.json` → `python3 gabung.py` → `python3 cek_mutu.py tokoh` = 0.

## 2. Tahap 1: fan-out per jilid
1. `python3 ambil.py --bagi J N` (N = jumlah agen yang tersedia, mis. 12–16) → `paket/jilid-J.json`. Commit.
2. Jalankan **semua** sub-agen sekaligus, satu paket per agen. Isi perintah untuk tiap agen:
   > Kamu agen `jJ-pP`. Baca `AGENTS.md`, `PANDUAN.md`, `SVG.md`, dan acuan emas di `PROGRES.md`. Kerjakan paket P Jilid J (`python3 ambil.py --paket J P`). Untuk tiap hikmah berurutan: `python3 ambil.py hN` → `python3 cari.py rujukan hN` → tulis semua bagiannya → `python3 cek_mutu.py <id>` = 0 tiap bagian (perbaiki sendiri sampai 0) → `python3 cek_mutu.py hN` = 0 → perbarui `status/jJ-pP.json`. Tokoh baru hanya ke `syarah/tokoh-tambahan/jJ-pP.json`; koreksi salah cetak yang jelas hanya ke `sumber/koreksi/jJ-pP.json` (PANDUAN §2). Jangan menyentuh berkas lain, jangan menunggu agen lain, jangan menjalankan `gabung.py`, `build.py`, atau `cek_svg.py`.
3. Orkestrator: commit & push berkala (tiap 20–30 menit) tanpa menghentikan agen. Agen yang macet/gagal → paketnya diberikan ke agen baru (berkas yang sudah lulus tidak ditulis ulang).
4. Begitu semua paket satu jilid selesai, **langsung** bagi & jalankan jilid berikutnya, sambil Tahap 2 jilid sebelumnya berjalan oleh agen lain.

## 3. Tahap 2: akhir tiap jilid (orkestrator + auditor yang tidak ikut menulis)
1. `python3 gabung.py` → `python3 cek_mutu.py --jilid J` = 0 → `python3 build.py J` (tanpa GALAT, < 10 MB).
2. `python3 audit.py J` → auditor memeriksa isi daftar di `audit/jilid-J.md`. Paket yang umumnya di bawah standar → dikerjakan ulang utuh oleh agen baru.
3. `python3 cek_svg.py jilid-J --foto` → lihat foto → perbaiki/hapus SVG yang tidak enak dipandang.
4. Perbarui `PROGRES.md` (ringkasan jilid), commit & push.

## 4. Selesai
`python3 cek_mutu.py --semua` = 0, `python3 build.py` bersih, semua HTML < 10 MB, `PROGRES.md` mencatat **PROYEK TUNTAS** + statistik (hikmah, unit, SVG, tokoh, koreksi). Push ke `main`. Claude dapat mengaudit SVG lagi sesudahnya dengan wewenang mengganti total; jangan menunggu itu.

## Bila sesi terputus
Semua kemajuan sudah ter-push berkala. Sesi berikutnya: baca `PROGRES.md` + `python3 ambil.py --daftar`, lanjutkan dari paket/hikmah yang belum selesai.
