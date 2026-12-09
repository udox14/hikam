# Aturan Wajib Proyek Syarah *al-Hikam* (`udox14/hikam`)

**Perintah singkat Udox:**
- "ambil sumber" / sumber belum ada (`ambil.py` menampilkan peringatan KERANGKA MATAN SAJA) → jalankan `PROMPT-SUMBER.md`.
- sampel belum ada → `PROMPT-SAMPEL.md`, lalu berhenti untuk ditinjau.
- setelah sampel disetujui, "gas lanjut sampai kelar" → `PROMPT-PENUH.md` seluruhnya.

Wajib dibaca di awal sesi: `PANDUAN.md`, `PROGRES.md`, `SVG.md` (bila akan menggambar). Jangan membaca `data.json`, `sumber/*.txt`, atau `dist/*.html` utuh; pakai `ambil.py` dan `cari.py`.

## 1. Gerbang Mutu (mandiri, tidak menunggu siapa pun)
- Setiap unit yang ditulis/diubah **wajib** `python3 cek_mutu.py <id>` → `TOTAL ISSUES: 0`, dijalankan sendiri oleh agen penulisnya, lalu `python3 cek_mutu.py hN` = 0 setelah semua bagian hikmah selesai.
- Ambang (`AMBANG` di `cek_mutu.py`), `SVG.md`, `contoh-svg/`, `data.json`, `jilid.json` hanya diubah atas izin Udox.

## 2. Teks Arab (matan & syarah)
- `pm` (matan Ibnu 'Athaillah, hanya di bagian pertama) dan `ps` (syarah asy-Syarqawi) = potongan `{"ar","id"}` berpasangan. **Gabungan `ar` tanpa harakat = teks `data.json` persis** (huruf & tanda baca tidak boleh berubah satu pun, tidak boleh terlewat/dobel). Harakat **lengkap** di keduanya.
- Lafaz matan yang dikutip di dalam syarah **wajib** `<span class="mtn">…</span>` (di `ar` dan padanannya di `id`).
- Terjemah utuh dan setia, tidak diringkas. Isi kitab tidak dikurangi.
- **Salah cetak yang jelas wajib dikoreksi** lewat `sumber/koreksi/<agen>.json` (`id`, `f` = `mt`/`sy`, `salah`, `benar`, `alasan`), lalu `pm`/`ps` ditulis dengan teks yang benar (PANDUAN §2). Yang tidak pasti → bahas di `kr`, jangan diubah. Jangan pernah mengubah `data.json`; salah pemecahan unit dicatat di `PROGRES.md` → *Catatan Sumber*.

## 3. Isi
- Satu hikmah dikerjakan utuh oleh satu agen. `pm` & `ik` hanya di bagian pertama; `dl`, `am`, `nt`, `mh` wajib di bagian terakhir.
- Penjelasan (`ex`) **memperdalam**, tidak mengulang terjemah syarah. Rujuk Ibnu 'Abbad, Ibnu 'Ajibah, Zarruq lewat `python3 cari.py rujukan hN`. **Kutipan harfiah syarah lain hanya dari `sumber/rujukan/`.**
- Hadits dalam matan/syarah → `kr` jujur tentang derajatnya. **Dilarang mengarang** kutipan Arab, nama kitab, nomor hadits, atau halaman. Amalan (`am`) hanya dari dalil yang sah.
- Istilah rawan (*fana'*, *syuhud*, *jam'/farq*, *sukr*, *tajrid*, karamah, kasyf, "tidak melihat selain Allah") → diluruskan di `kr`/`nt` sesuai kaidah di `buku.json` (dirujuk, tidak diulang panjang). Hikmah tidak boleh dibaca sebagai alasan meninggalkan syariat, usaha, ilmu, atau amal.
- Bahasa Indonesia hangat & baku; tanpa jargon Barat; tanpa kata internal (`unit`, `h12b`, `halaman ini`); **Al-Qur'an**, **taubat**, **Ibnu 'Athaillah**, **asy-Syarqawi**.

## 4. Kerja Paralel
- Agen hanya menyentuh berkas unit paketnya + `syarah/tokoh-tambahan/<agen>.json` + `sumber/koreksi/<agen>.json` + `status/<agen>.json`.
- Tokoh: `<b class="tkh" data-t="Kunci">` pada penyebutan pertama per bahasan; entri lengkap (`ar`, `w`, `ket` ≥ 350, `kt` ≥ 40). Tokoh baru → `tokoh-tambahan/<agen>.json` sendiri (boleh menyalin dari `sumber/tokoh-warisan.json`). **Jangan** menjalankan `gabung.py` saat kerja paralel.
- Dilarang: menunggu agen lain, mengedit `PROGRES.md` bersamaan (orkestrator saja), uji render SVG saat menulis (itu tugas audit akhir).

## 5. SVG
- Opsional, maks. 1 per hikmah, salin kerangka `contoh-svg/`, cek statis lewat `cek_mutu.py`. Claude/auditor berwenang mengganti total atau menghapus saat audit akhir; hasil audit final.

## 6. Larangan keras
`<a href="#…">`, mengubah `data.json` dengan tangan, mencampur teks syarah lain (mis. Ibnu 'Abbad di hamisy) ke dalam syarah asy-Syarqawi, mengurangi isi matan/syarah, menurunkan standar demi lolos ambang (mengisi dengan pengulangan/parafrase kosong).
