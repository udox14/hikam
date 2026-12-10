# PANDUAN Syarah *al-Hikam al-'Atha'iyyah*

> **Status: DIKUNCI v1.0 (2026-12-10)**: sampel disetujui Udox; menjadi pedoman tetap pengerjaan seluruh kitab. Diadaptasi dari proyek `udox14/mughtarrin` (alur kerja paralel yang **tidak saling menunggu**) dengan tambahan lapisan **syarah penuh** seperti proyek Bidayatul Hidayah dan Jam'ul Jawami'.

## 1. Tujuan & Sikap Ilmiah

Buku digital *al-Hikam al-'Atha'iyyah* karya al-Imam Tajuddin Abul Fadhl Ahmad bin Muhammad **Ibnu 'Athaillah as-Sakandari** (w. 709 H) **bersama syarahnya yang ditampilkan lengkap**, karya Syaikhul Islam **'Abdullah bin Hijazi asy-Syarqawi** (w. 1227 H), untuk pembaca web Maktabah (Kitabuna). Setiap bahasan berisi: matan hikmah berharakat yang dipasangkan dengan terjemahnya, inti hikmah, kosakata, **syarah asy-Syarqawi lengkap** (Arab berharakat + terjemah, berpasangan per potongan, lafaz matan disorot), penjelasan mendalam yang diperkaya dari syarah-syarah lain, dalil, catatan kritis, miskonsepsi, pelajaran & amalan, dan muhasabah.

Watak kitab: **kitab tasawuf Sunni** madrasah Syadziliyah. Kalimat-kalimatnya padat, berlapis, dan sering memakai istilah kaum sufi (*tajrid, asbab, tadbir, warid, wirid, syuhud, fana', baqa', aghyar, hadhrah*, dll.). Inti ajarannya tauhid dalam amal dan hati: bersandar kepada Allah, bukan kepada amal, sebab, atau diri sendiri, sambil tetap menegakkan syariat dan adab kepada Allah.

Sikap proyek:
- **Isi kitab tidak dikurangi.** Matan Ibnu 'Athaillah dan syarah asy-Syarqawi tampil utuh. Yang ditambahkan adalah terjemah, penjelasan, dan catatan.
- **Hormat dan adil** kepada Ibnu 'Athaillah (faqih Maliki, Asy'ari, murid Abul 'Abbas al-Mursi) dan asy-Syarqawi (Syaikhul Azhar, Syafi'i).
- **Tasawuf diikat dengan syariat.** Ini kaidah para imam tasawuf sendiri (al-Junaid, Ahmad Zarruq dalam *Qawa'id at-Tashawwuf*). Setiap hikmah dijelaskan sehingga tidak bisa dibaca sebagai alasan meninggalkan amal, usaha, ilmu, atau kewajiban.
- **Meluruskan yang rawan disalahpahami**: istilah *fana'*, *syuhud*, *jam'/farq*, *sukr/shahw*, "tidak melihat selain Allah", *tajrid*, *karamah/kasyf*, dan ungkapan yang bisa dikesankan sebagai *wahdatul wujud*, *hulul*, atau fatalisme (*jabr*). Penjelasannya mengikuti ulama yang mu'tabar, tanpa merendahkan pengarang dan tanpa membenarkan yang menyelisihi dalil. Kaidah umumnya dijelaskan **sekali** di `buku.json` (bagian Cara Membaca), lalu cukup dirujuk dan diterapkan.
- **Jujur tentang hadits.** asy-Syarqawi kadang mengutip hadits tanpa sanad, dan sebagian lemah atau tidak dikenal asalnya. Derajatnya disebutkan apa adanya di Catatan Kritis. Amalan hanya dibangun di atas dalil yang sah.
- **Membumi.** Hikmah dibawa ke kehidupan santri, guru, pegawai, orang tua, pedagang: soal rezeki, ikhtiar, kegagalan, doa yang belum dikabulkan, riya' di media sosial, dan sebagainya.

## 2. Sumber Teks

- **Matan hikmah (1–264)**: diambil dari matan yang tercetak bersama syarah asy-Syarqawi (`sumber/syarqawi.txt`, bagian `--- MATAN`), dibandingkan dengan teks OpenITI `0709IbnCataAllahSikandari.HikamCataiyya.IAC00126BK1` (`sumber/openiti-hikam-IAC.txt`). Bila sebuah hikmah belum ada di `syarqawi.txt`, teks IAC yang dipakai. Perbedaan yang mencurigakan dilaporkan `sumber/parse.py`.
- **Syarah asy-Syarqawi**: `sumber/syarqawi.txt`, transkripsi lengkap dari cetakan lama (milik umum; pengarang wafat 1227 H). Cara menyusunnya ada di `PROMPT-SUMBER.md`.
- **al-Mukatabat & al-Munajat**: matannya dari cetakan yang sama. Selama `syarqawi.txt` belum ada, `data.json` memakai teks kasar OpenITI JK (`sumber/openiti-hikam-JK.txt`) **hanya untuk uji alat**.
- **Syarah pembanding** (bahan penjelasan, bukan untuk ditampilkan penuh): Ibnu 'Abbad an-Nafzi ar-Rundi (*Ghaits al-Mawahib al-'Aliyyah*, w. 792 H), Ibnu 'Ajibah (*Iqazh al-Himam*, w. 1224 H), dan Ahmad Zarruq (w. 899 H), bila tersedia di `sumber/rujukan/*.txt` (`python3 cari.py rujukan h12`). **Kutipan harfiah dari syarah lain hanya boleh diambil dari berkas itu.** Tanpa berkas, cukup parafrase pandangan yang benar-benar diketahui, tanpa mengarang lafaz atau halaman. Syarah modern yang masih berhak cipta (mis. al-Buthi) tidak dikutip harfiah.
- `data.json` dibuat oleh `sumber/parse.py`, sama persis dengan sumber, dan **tidak boleh diubah dengan tangan**. Salah pemecahan unit dicatat di `PROGRES.md` → *Catatan Sumber* untuk diperbaiki di `parse.py`.

### Koreksi salah cetak
Salah cetak yang **jelas** di matan atau syarah **dikoreksi**, tidak dibiarkan:
1. Tulis koreksinya di berkas milik agen sendiri, `sumber/koreksi/<agen>.json` (daftar JSON):
   ```json
   [{"id": "h12b", "f": "sy", "salah": "الاعتمد", "benar": "الاعتماد", "alasan": "alif sebelum dal hilang; maknanya al-i'timad, bersandar"}]
   ```
   `f` = `"mt"` (matan; id = bagian pertama hikmah) atau `"sy"` (syarah bagian itu). `salah` harus muncul **tepat sekali** di teks itu (tambahkan kata sekitarnya bila perlu), tanpa harakat.
2. Tulis `pm`/`ps` dengan teks yang **sudah benar**. `cek_mutu.py` membandingkannya dengan teks yang sudah dikoreksi.
3. Pembaca otomatis melihat catatan "Koreksi salah cetak" di bawah matan/syarah (kata yang benar + tulisan cetakannya dicoret).

Yang boleh dikoreksi: huruf hilang/berlebih/tertukar, titik tertukar, kata tergabung/terpisah. Paling banyak ±4 huruf per koreksi.
Yang **tidak** dikoreksi: gaya bahasa pengarang yang masih bisa dibaca benar, perbedaan lafaz matan antar-naskah (sebutkan di Catatan Kritis, tidak diubah).

## 3. Struktur Kitab & Id

| Tingkat | Keterangan | Id |
|---|---|---|
| Bab 0 | Muqaddimah asy-Syarqawi (khutbah & pengantar pensyarah) | `m1`, `m2`, … |
| Bab 1–K | kelompok hikmah: bab sesuai cetakan Syarqawi bila ada penanda bab, selain itu `sumber/kelompok.json`, selain itu per 20 hikmah | `syarah/001/bab.json` … |
| Hikmah | satu hikmah, **penomoran standar 1–264** | `h1` … `h264` |
| Bagian | hikmah yang syarahnya panjang dipecah per paragraf (±380 kata syarah per bagian) | `h12a`, `h12b`, … |
| al-Mukatabat | surat-surat Ibnu 'Athaillah | `mk1`, `mk2`, … |
| al-Munajat | munajat Ibnu 'Athaillah | `mj1`, `mj2`, … |
| Penutup | penutup asy-Syarqawi (bila ada) | `p1`, … |

**Satu hikmah selalu dikerjakan utuh oleh satu agen** (semua bagiannya, berurutan), supaya alur penjelasan antarbagian menyambung dan tidak ada agen yang menunggu agen lain.

Jilid (`jilid.json`, ≤ 10 MB per berkas): ditetapkan setelah sumber diparse dan ukuran sampel diketahui (lihat `PROGRES.md`).

## 4. Format Berkas

### `syarah/NNN/<id>.json` (satu bahasan)
```json
{
  "id": "h12a",
  "title": "Hati yang Penuh Gambar Makhluk",
  "pm": [
    {"ar": "كَيْفَ يُشْرِقُ قَلْبٌ صُوَرُ الْأَكْوَانِ مُنْطَبِعَةٌ فِي مِرْآتِهِ؟", "id": "Bagaimana mungkin hati bisa bercahaya, sementara gambar-gambar makhluk tercetak di cerminnya?"}
  ],
  "ik": "<p>…</p>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr><tr><td><span class=\"lf\">…</span></td><td>…</td><td>…</td></tr></table>",
  "mfn": 5,
  "ps": [
    {"ar": "(<span class=\"mtn\">كَيْفَ يُشْرِقُ قَلْبٌ</span>) أَيْ يَسْتَنِيرُ …", "id": "(<span class=\"mtn\">Bagaimana mungkin hati bisa bercahaya</span>), maksudnya bersinar terang …"}
  ],
  "ex": "<h4>1. …</h4><p>…</p><h4>2. …</h4><p>…</p>",
  "dl": "<ul class=\"dalil\"><li><b>Al-Qur'an</b><p class=\"ayb\"><span class=\"ay\" data-r=\"26:88-89\">﴿…﴾</span></p><p>…</p></li><li><b>Hadits</b><p>…(HR. …, shahih)</p></li></ul>",
  "kr": "<p>…</p>",
  "nt": "<section class=\"nb nb-k\"><h5>Kekeliruan yang sering terjadi</h5><div class=\"kr\"><div class=\"k-x\"><span class=\"tag\">Keliru</span><p>…</p></div><div class=\"k-b\"><span class=\"tag\">Yang benar</span><p>…</p></div></div></section>",
  "am": "<ol class=\"langkah\"><li><b>…</b>…</li></ol>",
  "mh": "<ul class=\"mhs\"><li>…</li><li>…</li><li>…</li><li>…</li></ul>",
  "catatan": "opsional, tidak tampil ke pembaca"
}
```

Urutan tampil di pembaca: **Matan & Terjemah → Inti Hikmah → Kosakata → Syarah asy-Syarqawi → Penjelasan → Dalil → Catatan Kritis → Miskonsepsi → Pelajaran & Amalan → Muhasabah**.

| Field | Tampil sebagai | Aturan |
|---|---|---|
| `title` | Judul bahasan | 2–10 kata, menggambarkan isi **bagian ini** |
| `pm` | **Matan dan Terjemah** | **Hanya di bagian pertama** hikmah/mukatabat/munajat. Daftar potongan `{"ar","id"}`. **Gabungan semua `ar` (tanpa harakat & tag) = matan di `data.json` persis** (setelah koreksi §2). Harakat **lengkap**. Hikmah pendek cukup 1 potongan; hikmah panjang dipotong di batas makna. Terjemah setia, utuh, indah; istilah kunci boleh diberi padanan dalam kurung. Tag yang boleh: `<b class="tkh">` saja. Bagian kedua dst. otomatis menampilkan pengingat matan |
| `ik` | **Inti Hikmah** | **Hanya di bagian pertama.** ≥ 400 huruf: pesan pokok hikmah dalam bahasa sehari-hari, letaknya dalam rangkaian hikmah sebelum dan sesudahnya, dan (bila dipecah) peta bagian-bagiannya |
| `mf` + `mfn` | Kosakata | Tabel `Lafaz \| Arti \| Keterangan` tanpa `<thead>`/`<tbody>`; lafaz dalam `<span class="lf">`; utamakan **istilah tasawuf** dan kata sulit dari matan dan syarah bagian ini. Jumlah baris mengikuti panjang teks (min. 3–8, maks. 16) |
| `ps` | **Syarah asy-Syarqawi** | Wajib bila bagian ini punya syarah di `data.json`. Potongan `{"ar","id"}`; **gabungan `ar` tanpa harakat & tag = syarah bagian ini persis**. Harakat **lengkap**. Potongan ±1–3 kalimat (maks. 70 kata). **Lafaz matan yang dikutip pensyarah wajib dibungkus `<span class="mtn">`** di `ar` dan padanannya di `id`. Tag lain yang boleh di `ar`: `<span class="hd">` sabda Nabi, `<span class="qw">` kalam ulama/sufi, `<span class="q">` ayat yang dikutip pensyarah, `<b class="tkh">` nama tokoh. Terjemah utuh, tidak meringkas |
| `ex` | Penjelasan | `<h4>N. …</h4>` bernomor (min. 2–4 sesuai panjang syarah). Bukan mengulang terjemah syarah, melainkan **memperdalam**: makna global, bedah istilah, tambahan dari Ibnu 'Abbad/Ibnu 'Ajibah/Zarruq (dengan menyebut sumbernya bila dirujuk), hubungan dengan hikmah lain ("hikmah ke-4"), dan contoh hidup |
| `dl` | **Dalil dari Al-Qur'an dan Sunnah** | **Hanya & wajib di bagian terakhir.** `<ul class="dalil">` ≥ 2 butir, tiap butir diawali `<b>Al-Qur'an</b>` / `<b>Hadits</b>` / `<b>Atsar</b>`. Ayat lewat `cari.py ayat`; hadits dengan sumber & derajat yang jujur. Dalil yang mendasari makna hikmah, bukan tempelan |
| `kr` | Catatan Kritis | **Wajib** bila matan/syarah memuat hadits (sebutkan derajatnya: shahih/hasan/dha'if/palsu/tidak ditemukan asalnya, beserta ulama yang menilainya bila diketahui) atau istilah/kisah rawan (*fana'*, *kasyf*, karamah, *sukr*, *jadzb*, dll.). Selain itu dipakai bila ada perbedaan lafaz matan antar-naskah atau pandangan pensyarah yang perlu didudukkan. **Dilarang mengarang** nama kitab, nomor hadits, atau halaman; bila tidak yakin, katakan "tidak ditemukan dalam kitab-kitab hadits yang masyhur" atau "perlu dicek" |
| `nt` | Miskonsepsi | **Wajib di bagian terakhir**; format `.nb.nb-k` > `.kr` (Keliru / Yang benar). Bacaan keliru yang paling mungkin terhadap hikmah ini (fatalisme, meninggalkan usaha/amal/ilmu, merasa sudah "sampai", dsb.) |
| `am` | **Pelajaran & Amalan** | **Hanya & wajib di bagian terakhir.** Langkah realistis dalam `<ol class="langkah">`, dan/atau `.kasus` (contoh situasi) / `.cards`. Hanya dari dalil yang sah dan sesuai syariat; tidak mengajarkan wirid/riyadhah khusus tanpa dasar |
| `mh` | **Muhasabah Diri** | **Hanya & wajib di bagian terakhir.** `<ul class="mhs">` ≥ 4 butir pertanyaan/pernyataan orang pertama ("Apakah aku…"). Pembaca bisa mencentangnya |

Muqaddimah & Penutup asy-Syarqawi (`m1`, `p1`, …): `title`, `ps`, `mf`, `ex` wajib; `kr` bila ada hadits; field lain tidak dipakai.
al-Mukatabat & al-Munajat: sama dengan hikmah. Bila asy-Syarqawi tidak mensyarahnya, `ps` ditiadakan dan `ex` menjadi lebih panjang (ambang otomatis).

Ambang panjang menyesuaikan panjang matan & syarah bahasan (lihat `cek_mutu.py` → `AMBANG`). Ambang hanya diubah atas izin Udox.

### `syarah/NNN/bab.json`
`bn`, `id` (judul Indonesia bertema, mis. "Bab 1: Bersandar kepada Allah, Bukan kepada Amal"), `intro` (≥ 600 huruf; Bab 0 ≥ 400: gambaran bab, hikmah-hikmah pokok, benang merahnya), `ks` (`<ol class="ksl">` pelajaran bab ≥ 400 huruf; tidak untuk Bab 0/Penutup). Daftar hikmah tampil otomatis. Tanpa SVG.

### `syarah/buku.json`
`pengantar` (≥ 1.000: kitab, kedudukannya di dunia pesantren, susunannya, mengapa dipilih syarah asy-Syarqawi), `biografi` (≥ 1.800: Ibnu 'Athaillah, nasab & keluarga ulama Maliki, perjumpaannya dengan Abul 'Abbas al-Mursi, karya-karyanya, wafatnya di Kairo), `syarih` (≥ 900: asy-Syarqawi, Syaikhul Azhar, karya-karyanya), `rujukan` (≥ 600: syarah-syarah al-Hikam yang dirujuk dan wataknya), `metode` (≥ 1.400: cara membaca buku digital ini **dan kaidah sikap** terhadap istilah sufi, ungkapan *syathahat*, hadits lemah dalam *fadha'il*, kisah karamah, dan hikmah yang tampak "menafikan" sebab; dijelaskan tuntas di sini sekali), `istilah` (≥ 1.800: kamus istilah tasawuf al-Hikam dalam `<dl class="ist">`), `peta` (≥ 400: peta bab-bab).

### `syarah/tokoh.json` (popup tokoh)
```json
"Abul 'Abbas al-Mursi": {
  "ar": "أَبُو الْعَبَّاسِ الْمُرْسِيُّ",
  "w": "w. 686 H",
  "ket": "≥ 350 huruf: nama lengkap, asal, guru & murid utama, kedudukannya, ciri hidupnya, mengapa ia penting bagi al-Hikam…",
  "kt": "≥ 40 huruf: satu kata hikmah masyhurnya atau ciri khasnya, dalam bahasa Indonesia"
}
```
Pemakaian: `<b class="tkh" data-t="Abul 'Abbas al-Mursi">…</b>` pada penyebutan pertama tokoh di setiap bahasan (di `pm`/`ps` maupun prosa). Kunci memakai ejaan Indonesia seri ini (al-Junaid al-Baghdadi, Abul Hasan asy-Syadzili, Abul 'Abbas al-Mursi, Ibnu 'Abbad ar-Rundi, Ahmad Zarruq).
- `sumber/tokoh-warisan.json` berisi **342 entri lengkap dari proyek Mughtarrin** (`python3 cari.py tokoh …`). Boleh disalin bila tokohnya sama, tetapi sesuaikan `ket`/`kt` dengan konteks al-Hikam bila perlu.
- `syarah/tokoh.json` disiapkan **sebelum** kerja paralel (Tahap 0). Tokoh baru saat kerja paralel ditulis agen ke **`syarah/tokoh-tambahan/<nama-agen>.json`** miliknya sendiri; `gabung.py` menyatukannya di akhir.

## 5. Gaya Bahasa

- Bahasa Indonesia baku yang hangat, jernih, mengalir seperti guru pesantren mengaji al-Hikam di hadapan santrinya; dalam tanpa berbelit, menyentuh tanpa berlebihan.
- Terjemah matan boleh sedikit puitis asal tetap setia; terjemah syarah lebih harfiah dan jelas.
- Dilarang jargon akademis Barat (*epistemologis, eksistensial, paradigma, spiritualitas, metafisik, transendental*, dll.).
- Dilarang kata internal: `unit`, `field`, `halaman ini`, id mentah (`h12b`). Pakai "bahasan ini", "bagian sebelumnya", "hikmah ke-12".
- Ejaan: **Al-Qur'an**, **taubat**, **Ibnu 'Athaillah**, **asy-Syarqawi**, *radhiyallahu 'anhu*, *rahimahullah*, ﷺ. Transliterasi miring `<em>` gaya seri: *'ain* = ', *al-* bersambung, tanpa diakritik.
- Ayat: `python3 cari.py ayat s:a` → `<span class="ay" data-r="s:a">﴿…﴾</span>`; ayat ≥ 5 kata dalam `<p class="ayb">…</p>` (terjemah ditambahkan otomatis saat build). Ayat yang dikutip pensyarah di dalam `ps` tetap apa adanya (cukup `<span class="q">`).

## 6. SVG — lihat `SVG.md`

Opsional, maks. **1 per hikmah**, dibuat sekali jalan dengan menyalin kerangka `contoh-svg/`. Hanya cek statis di `cek_mutu.py`. Uji render & perbaikan hanya di **audit akhir jilid**, oleh Claude/auditor, dengan wewenang mengganti total atau menghapus.

## 7. Alur Kerja Paralel (tanpa saling menunggu)

### Tahap 0: bahan bersama (sekali, sebelum fan-out; tugas-tugas ini paralel satu sama lain)
- **A**: `syarah/buku.json` → `python3 cek_mutu.py buku` = 0.
- **B**: semua `syarah/NNN/bab.json` → `python3 cek_mutu.py bab N` = 0.
- **C**: `syarah/tokoh.json` untuk tokoh yang sering disebut (`python3 cari.py nama`) → `python3 cek_mutu.py tokoh` = 0. Boleh dibagi ke beberapa agen (`syarah/tokoh-tambahan/tahap0-N.json`), lalu orkestrator menjalankan `python3 gabung.py` sekali.
- **D**: Muqaddimah asy-Syarqawi (`m1`, …) → `python3 cek_mutu.py m` = 0.

### Tahap 1: fan-out per jilid
1. Orkestrator: `python3 ambil.py --bagi J N` (N = jumlah agen, mis. 10–16) → `paket/jilid-J.json`. Hikmah utuh per paket, beban seimbang.
2. Tiap agen menerima satu paket dan **hanya menyentuh**: berkas unit paketnya, `syarah/tokoh-tambahan/<agen>.json`, `sumber/koreksi/<agen>.json`, dan `status/<agen>.json`.
3. Untuk tiap hikmah di paketnya, berurutan: `python3 ambil.py hN` (baca seluruh hikmah) → `python3 cari.py rujukan hN` → tulis tiap bagian → **`python3 cek_mutu.py <id>` sampai `TOTAL ISSUES: 0`** (cek mandiri, langsung diperbaiki) → setelah semua bagian: `python3 cek_mutu.py hN` = 0 → perbarui `status/<agen>.json` (`{"selesai": [...], "catatan": "…"}`) → lanjut hikmah berikutnya.
4. **Tidak ada** gerbang review per unit, tidak ada berkas progres bersama yang diedit ramai-ramai, tidak ada menunggu tokoh digabung, tidak ada uji render SVG. Bila satu agen macet, agen lain tetap jalan; paketnya dilempar ulang.
5. Orkestrator boleh commit & push berkala (mis. tiap 20–30 menit) **tanpa menghentikan agen**.

### Tahap 2: akhir jilid (orkestrator + auditor yang tidak ikut menulis)
1. `python3 gabung.py` → `python3 cek_mutu.py --jilid J` = 0 → `python3 build.py J` tanpa GALAT, ukuran < 10 MB.
2. `python3 audit.py J` → `audit/jilid-J.md`: auditor memeriksa **isi** semua unit bertanda + sampel acak per paket (terjemah matan & syarah setia dan utuh, penjelasan dalam, dalil sahih, catatan kritis jujur, tidak ada teks terlewat). Hasil satu paket yang umumnya di bawah standar → **seluruh paket dikerjakan ulang**, tidak ditambal.
3. SVG: `python3 cek_svg.py jilid-J --foto` → lihat fotonya → perbaiki/ganti/hapus.
4. Perbarui `PROGRES.md`, commit & push.

## 8. Acuan Emas

Setelah sampel disetujui Udox, berkas sampel menjadi acuan emas seluruh kitab (dicatat di `PROGRES.md`). Setiap agen wajib membaca acuan emas sebelum menulis.
