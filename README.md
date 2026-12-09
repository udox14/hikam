# Syarah al-Hikam — Maktabah

Buku digital *al-Hikam al-'Atha'iyyah* (al-Imam Ibnu 'Athaillah as-Sakandari, w. 709 H) **bersama Syarah asy-Syarqawi lengkap** ('Abdullah bin Hijazi asy-Syarqawi, w. 1227 H): matan berharakat berpasangan dengan terjemahnya, inti hikmah, kosakata, syarah asy-Syarqawi utuh (Arab berharakat + terjemah, lafaz matan disorot), penjelasan yang diperkaya dari Ibnu 'Abbad, Ibnu 'Ajibah, dan Zarruq, dalil, catatan kritis, miskonsepsi, pelajaran & amalan, dan muhasabah diri.

- **Tema pembaca**: Abu-abu Batu (slate) + Emas Pudar (terang & gelap)
- **Keluaran**: `dist/Syarah-al-Hikam.html` (pembagian jilid ditetapkan setelah sumber siap, ≤ 10 MB per berkas)
- **Panduan kerja**: [AGENTS.md](AGENTS.md), [PANDUAN.md](PANDUAN.md), [PROGRES.md](PROGRES.md), [SVG.md](SVG.md)
- **Sumber teks**: matan dari OpenITI (`0709IbnCataAllahSikandari.HikamCataiyya`) dicocokkan dengan matan cetakan Syarqawi; syarah asy-Syarqawi ditranskripsi dari cetakan lama milik umum (`PROMPT-SUMBER.md`)

## Perkakas
| Perintah | Guna |
|---|---|
| `python3 sumber/parse.py` | bangun `data.json` dari sumber |
| `python3 ambil.py --daftar` / `ambil.py h12` | peta kitab / bahan satu hikmah |
| `python3 cari.py ayat 2:286` · `quran "…"` · `kitab "…"` · `tokoh "…"` · `nama` · `rujukan h12` | pencarian |
| `python3 cek_mutu.py h12` | gerbang mutu (target `TOTAL ISSUES: 0`) |
| `python3 build.py` | rakit HTML ke `dist/` |
| `python3 audit.py 1` · `python3 cek_svg.py jilid-1 --foto` | audit akhir jilid |
| `python3 gabung.py` | satukan tokoh tambahan (akhir saja) |
