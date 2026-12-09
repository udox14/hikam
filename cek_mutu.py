#!/usr/bin/env python3
"""Gerbang mutu Syarah al-Hikam (target: TOTAL ISSUES: 0). Dijalankan SENDIRI oleh agen penulis
setiap selesai satu unit — tidak perlu menunggu siapa pun.

  python3 cek_mutu.py h12b            -> satu unit
  python3 cek_mutu.py h12             -> seluruh bagian hikmah 12 (+ kuota SVG, anti-boilerplate)
  python3 cek_mutu.py mk1 / mj3 / m1  -> al-Mukatabat / al-Munajat / Muqaddimah asy-Syarqawi
  python3 cek_mutu.py bab 2           -> syarah/002/bab.json
  python3 cek_mutu.py buku            -> syarah/buku.json
  python3 cek_mutu.py tokoh           -> mutu entri syarah/tokoh.json + tokoh-tambahan/
  python3 cek_mutu.py --paket 1 3     -> semua unit paket 3 Jilid 1 (yang sudah ditulis; --lengkap = yang belum ada juga dihitung)
  python3 cek_mutu.py --jilid 1       -> seluruh Jilid 1, lengkap (tahap akhir)
  python3 cek_mutu.py --semua         -> seluruh kitab, lengkap
"""
import difflib, glob, html.parser, json, os, re, sys
import alat

# ------------------------------------------------------------------ ambang (hanya diubah atas izin Udox)
# lm = huruf matan Ibnu 'Athaillah di unit ini (hanya bagian pertama), ls = huruf syarah asy-Syarqawi bagian ini.
def clamp(x, a, b):
    return max(a, min(b, int(x)))

def AMBANG(lm, ls):
    return dict(
        mf=clamp((lm + ls) / 300, 3, 8), mf_max=16,
        ik=400,
        ex=clamp(3 * lm + 0.8 * ls, 900, 5000) if ls else clamp(6 * lm, 1200, 4000),
        h4=2 + (ls > 1800) + (ls > 3000),
        dl=250, dl_li=2,
        am=350,
        kr_hadits=300, kr_rawan=250,
        mh=4,
        harakat=0.60,       # rasio harakat per huruf pada pm[].ar & ps[].ar (harakat lengkap ≈ 0,75–0,95)
        tr=1.0,             # panjang terjemah ≥ 1,0 × panjang teks Arab (huruf)
        pt_maks=70,         # kata Arab maksimal per potongan
    )

SVG_PER_HIKMAH = 1

HADITS = re.compile(r'الحديث|حديث|في الخبر|فى الخبر|وفي الخبر|قال رسول الله|قال النبي|قال النبى|أن رسول الله|أن النبي|أن النبى|'
                    r'عن النبي|عن النبى|عن رسول الله|كان رسول الله|كان النبي|كان النبى|وسلم قال|وسلم يقول|قوله صلى الله|ﷺ قال|ﷺ يقول|'
                    r'قال صلى الله|لقوله عليه|وقوله عليه|وورد|كما ورد|وفي الحديث')
RAWAN = re.compile(r'الفناء|فناء|فنى عن|السكر|الصحو|الجمع والفرق|وحدة الوجود|الاتحاد|الحلول|كرامة|كرامات|الكشف|مكاشف|القطب|الأبدال|الابدال|'
                   r'ابن العربي|ابن عربي|محيي الدين|الخضر|المنام|المجذوب|الجذب|مجذوب|الشطح|شطح|طي الأرض|الاصطلام|مصطلم')
DERAJAT_KATA = re.compile(r"shahih|hasan|dha'if|lemah|palsu|maudhu'|tidak ditemukan|tidak berasal|tanpa asal|tidak ada asalnya|munkar|mauquf|mursal|atsar|isra'iliyyat", re.I)

JARGON_BARAT = re.compile(
    r'\b(epistemolog\w*|ontolog\w*|eksistensial\w*|pedagogi\w*|retorik\w*|retoris|dialektis|hermeneutik\w*|'
    r'diskursus|paradigma|konstruksi sosial|fenomenolog\w*|hegemoni|normativitas|historisitas|spiritualitas|metafisik\w*|transendental\w*)\b', re.I)
INTERNAL_WORD = re.compile(r'\b(unit\s+ini|unit\s+\w+\d+|halaman\s+ini|di\s+halaman\s+(?:ini|lain|berikut)|tier\s+[ABC]|'
                           r'field\s+\w+|\b(?:h|mk|mj)\d+[a-z]?\b(?=\s|[.,;:)]))', re.I)
KATALOG_SVG = {
    'pohon', 'sungai', 'timeline', 'peta', 'spektrum', 'timbangan', 'perisai', 'cermin', 'kosmos', 'lingkaran',
    'radial', 'venn', 'tangga', 'piramida', 'gunung', 'jembatan', 'siklus', 'gelombang', 'naskah', 'simpul',
    'matriks', 'kartu', 'alur',
}
SV_CLASSES = {
    'sv-box', 'sv-acc', 'sv-q', 'sv-gold', 'sv-bad', 'sv-bg',
    'sv-acc-2', 'sv-gold-2', 'sv-q-2', 'sv-bad-2',
    'sv-acc-f', 'sv-gold-f', 'sv-q-f', 'sv-bad-f', 'sv-ink-f', 'sv-on',
    'sv-ln', 'sv-ln-acc', 'sv-ln-gold', 'sv-ln-q', 'sv-ln-bad',
    'sv-tk', 'sv-tp', 'sv-dash', 'sv-dot', 'sv-rd', 'sv-ns', 'sv-o3', 'sv-o6',
    'sv-arw', 'sv-arw-acc', 'sv-arw-gold',
    'sv-st-acc', 'sv-st-gold', 'sv-st-q', 'sv-st-bad', 'sv-st-bg', 'sv-st-soft', 'sv-st-0', 'sv-st-5',
    'sv-t', 'sv-s', 'sv-n', 'sv-h', 'sv-big', 'sv-lb', 'sv-cn', 'sv-sub', 'sv-ar', 'sv-ar-s',
    'sv-b', 'sv-i', 'sv-mid', 'sv-end',
    'sv-acc-t', 'sv-q-t', 'sv-gold-t', 'sv-bad-t',
}
SV_KUAT = {'sv-acc-f', 'sv-gold-f', 'sv-q-f', 'sv-bad-f', 'sv-acc-2', 'sv-gold-2', 'sv-q-2', 'sv-bad-2',
           'sv-ln-acc', 'sv-ln-gold', 'sv-ln-q', 'sv-ln-bad'}

VOID_TAGS = {'br', 'hr', 'img', 'input', 'meta', 'link', 'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline', 'col', 'source', 'stop', 'use'}

VOID_TAGS = {'br', 'hr', 'img', 'input', 'meta', 'link', 'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline', 'col', 'source', 'stop', 'use'}

UNIT_FIELDS = {'id', 'title', 'pm', 'ps', 'ik', 'mf', 'mfn', 'ex', 'dl', 'kr', 'nt', 'am', 'mh', 'catatan'}
PROSA = ('ik', 'mf', 'ex', 'dl', 'kr', 'nt', 'am', 'mh')
BAB_FIELDS = {'bn', 'id', 'intro', 'ks', 'catatan'}
BUKU_FIELDS = {'pengantar', 'biografi', 'syarih', 'metode', 'istilah', 'rujukan', 'peta', 'catatan'}
BUKU_MIN = {'pengantar': 1000, 'biografi': 1800, 'syarih': 900, 'metode': 1400, 'istilah': 1800, 'rujukan': 600, 'peta': 400}
class TagChecker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.errs = []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID_TAGS:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if not self.stack:
            self.errs.append(f'tag tutup berlebih </{tag}>')
        elif self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errs.append(f'tag tidak seimbang: harap </{self.stack[-1]}>, dapat </{tag}>')
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    self.stack.pop()
                if self.stack:
                    self.stack.pop()
    def done(self):
        return self.errs + [f'tag <{t}> tidak ditutup' for t in reversed(self.stack)]


def tag_balance(h):
    p = TagChecker()
    try:
        p.feed(h or '')
    except Exception as e:
        return [f'HTML rusak: {e}']
    return p.done()


def check_svgs(h, issues, prefix):
    """SVG opsional. Pemeriksaan STATIS saja di sini (cepat). Uji render (cek_svg.py) hanya di audit akhir."""
    bentuk = []
    for fm in re.finditer(r'<figure\b([^>]*)>(.*?)</figure>', h or '', re.S):
        if '<svg' not in fm.group(2):
            continue
        if 'class="viz"' not in fm.group(1):
            issues.append(f'{prefix} [SVG] wadah wajib <figure class="viz">')
        if not re.search(r'<p class="vt">[^<]{6,}</p>', fm.group(2)):
            issues.append(f'{prefix} [SVG] wajib judul <p class="vt">…</p>')
        if not re.search(r'<figcaption>[^<]{40,}', fm.group(2)):
            issues.append(f'{prefix} [SVG] wajib <figcaption> ≥ 40 huruf')
    if h and '<svg' in h and not re.search(r'<figure\b[^>]*class="viz"', h):
        issues.append(f'{prefix} [SVG] SVG harus dibungkus <figure class="viz">')
    for m in re.finditer(r'<svg\b([^>]*)>(.*?)</svg>', h or '', re.S | re.I):
        attrs, body = m.group(1), m.group(2)
        mb = re.search(r'data-bentuk="([^"]+)"', attrs)
        b = mb.group(1) if mb else ''
        if not mb:
            issues.append(f'{prefix} [SVG] wajib data-bentuk="…" dari katalog SVG.md')
        elif b not in KATALOG_SVG:
            issues.append(f'{prefix} [SVG] data-bentuk="{b}" tidak ada di katalog')
        bentuk.append(b)
        vb = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', attrs)
        if not vb or not (640 <= float(vb.group(1)) <= 760) or not (160 <= float(vb.group(2)) <= 560):
            issues.append(f'{prefix} [SVG] viewBox wajib "0 0 W H", W 640–760, H 160–560')
        if 'role="img"' not in attrs or 'aria-label="' not in attrs:
            issues.append(f'{prefix} [SVG] wajib role="img" dan aria-label')
        if re.search(r'#[0-9a-fA-F]{3,6}\b', attrs + body):
            issues.append(f'{prefix} [SVG] dilarang warna #hex')
        if re.search(r'\b(?:fill|stroke|stop-color|color)="(?!none"|url\()[^"]+"', body):
            issues.append(f'{prefix} [SVG] dilarang atribut warna langsung; pakai kelas sv-*')
        if re.search(r'\sstyle="', attrs + body):
            issues.append(f'{prefix} [SVG] dilarang style="…"')
        if re.search(r'font-size="(?:[0-9](?:\.\d+)?|10(?:\.\d+)?)"', body):
            issues.append(f'{prefix} [SVG] font-size < 11 dilarang')
        if re.search(r'<(?:image|foreignObject|script)\b', body):
            issues.append(f'{prefix} [SVG] dilarang <image>/<foreignObject>/<script>')
        if re.search(r'<text[^>]*>[^<]*ﷺ', body):
            issues.append(f'{prefix} [SVG] jangan tulis ﷺ di dalam SVG')
        kelas = {c for cm in re.finditer(r'class="([^"]+)"', body) for c in cm.group(1).split()}
        for c in sorted(kelas - SV_CLASSES):
            issues.append(f'{prefix} [SVG] kelas tidak resmi "{c}"')
        if not (kelas & SV_KUAT) and 'url(#' not in body:
            issues.append(f'{prefix} [SVG] terlalu kusam: pakai minimal satu warna kuat (lihat SVG.md)')
        rects = len(re.findall(r'<rect\b', body)); curves = len(re.findall(r'<(?:circle|ellipse|path|polygon)\b', body))
        if curves == 0:
            issues.append(f'{prefix} [SVG] minimal 1 circle/ellipse/path/polygon')
        if b not in ('matriks', 'kartu') and rects >= 4 and rects / max(1, rects + curves) >= 0.6:
            issues.append(f'{prefix} [SVG] terlalu monoton (kotak ≥ 60%)')
        if len(re.findall(r'<text\b', body)) > 34:
            issues.append(f'{prefix} [SVG] terlalu padat (> 34 teks)')
        for idm in re.finditer(r'\bid="([^"]+)"', body):
            if not re.fullmatch(r'[a-z0-9]+-[a-z0-9-]+', idm.group(1)):
                issues.append(f'{prefix} [SVG] id "{idm.group(1)}" wajib berawalan unik, mis. "k12b-g"')
    return bentuk


def check_ayat(h, issues, prefix):
    for m in re.finditer(r'<span\s+class="ay"\s+data-r="([^"]+)"[^>]*>(.*?)</span>', h or '', re.S):
        ref, txt = m.group(1), re.sub(r'<[^>]+>', '', m.group(2))
        r = alat.ayat_match(txt, ref)
        if r < 0:
            issues.append(f'{prefix} [AYAT] rujukan tidak sah: {ref}')
        elif r < 0.90:
            issues.append(f'{prefix} [AYAT] teks QS. {ref} hanya cocok {r:.2f} (salin dari cari.py ayat {ref})')
        if len(alat.words(txt)) >= 5 and '<p class="ayb">' not in h[max(0, m.start() - 40):m.start()]:
            issues.append(f'{prefix} [AYAT] ayat QS. {ref} ≥ 5 kata wajib dalam <p class="ayb">')


def check_tokoh_entri(k, v):
    e = []
    if not isinstance(v, dict):
        return [f'tokoh "{k}": format salah']
    if not v.get('ar') or not alat.DIAC.search(v.get('ar', '')):
        e.append(f'tokoh "{k}": "ar" (nama Arab berharakat) wajib')
    if not v.get('w'):
        e.append(f'tokoh "{k}": "w" (wafat/masa hidup) wajib, mis. "w. 187 H" atau "abad 10 H"')
    if alat.text_len(v.get('ket', '')) < 350:
        e.append(f'tokoh "{k}": "ket" minimal 350 huruf (dapat {alat.text_len(v.get("ket", ""))}) — jangan terlalu singkat')
    if alat.text_len(v.get('kt', '')) < 40:
        e.append(f'tokoh "{k}": "kt" (ciri khas / kata hikmah masyhur, terjemah Indonesia) minimal 40 huruf')
    for x in v:
        if x not in ('ar', 'w', 'ket', 'kt'):
            e.append(f'tokoh "{k}": field tidak dikenal "{x}"')
    return e


def check_prosa(h, issues, prefix, T):
    if not h:
        return
    for e in tag_balance(h):
        issues.append(f'{prefix} [HTML] {e}')
    if re.search(r'<a\s+href="#', h):
        issues.append(f'{prefix} [LARANGAN] jangan pakai <a href="#…">')
    plain = re.sub(r'<[^>]+>', ' ', h)
    m = JARGON_BARAT.search(plain)
    if m:
        issues.append(f'{prefix} [GAYA] jargon akademis Barat: "{m.group(0)}"')
    m = INTERNAL_WORD.search(plain)
    if m:
        issues.append(f'{prefix} [GAYA] istilah internal terbawa ke pembaca: "{m.group(0)}" (pakai "bahasan ini", "hikmah ke-12")')
    if re.search(r'\btobat\b', plain, re.I):
        issues.append(f'{prefix} [EJAAN] tulis "taubat"')
    if re.search(r"\bAl-?Quran\b|\bAlqur'an\b", plain):
        issues.append(f"{prefix} [EJAAN] tulis \"Al-Qur'an\"")
    if re.search(r"\bIbnu? Atha'?illah\b|\bIbn Ata(?:'| )?[Aa]llah\b", plain):
        issues.append(f"{prefix} [EJAAN] tulis \"Ibnu 'Athaillah\"")
    for tm in re.finditer(r'<b\s+class="tkh"\s+data-t="([^"]+)"', h):
        if tm.group(1) not in T:
            issues.append(f'{prefix} [TOKOH] kunci "{tm.group(1)}" belum ada di tokoh.json / tokoh-tambahan/')
    check_ayat(h, issues, prefix)


def bigram(t):
    w = alat.words(t)
    return {' '.join(w[i:i + 2]) for i in range(len(w) - 1)}


def check_pairs(S, fk, asli_txt, issues, uid, A, nama, boleh_tag):
    """pm (matan) / ps (syarah): daftar potongan {"ar","id"}; gabungan ar tanpa harakat = teks sumber persis."""
    pt = S.get(fk)
    if not isinstance(pt, list) or not pt:
        issues.append(f'{uid}.{fk}: wajib daftar potongan [{{"ar": …, "id": …}}, …] ({nama})')
        return
    ar_all, id_len = [], 0
    for i, x in enumerate(pt, 1):
        if not isinstance(x, dict) or set(x) - {'ar', 'id'} or not x.get('ar') or not x.get('id'):
            issues.append(f'{uid}.{fk}[{i}]: tiap potongan wajib {{"ar": "…", "id": "…"}} dan keduanya terisi'); continue
        for e in tag_balance(x['ar']) + tag_balance(x['id']):
            issues.append(f'{uid}.{fk}[{i}] [HTML] {e}')
        for tg in re.finditer(r'<(\w+)([^>]*)>', x['ar']):
            cl = re.search(r'class="([^"]+)"', tg.group(2))
            if (tg.group(1), cl.group(1) if cl else '') not in boleh_tag:
                issues.append(f'{uid}.{fk}[{i}].ar: tag <{tg.group(1)}{tg.group(2)}> tidak boleh; yang boleh: '
                              + ', '.join(f'<{t} class="{c}">' for t, c in sorted(boleh_tag))); break
        kd = len(alat.words(x['ar']))
        if kd > A['pt_maks']:
            issues.append(f'{uid}.{fk}[{i}].ar: {kd} kata > {A["pt_maks"]}; pecah jadi potongan lebih pendek')
        if alat.kepadatan_harakat(x['ar']) < A['harakat'] and len(alat.HURUF.findall(x['ar'])) >= 8:
            issues.append(f'{uid}.{fk}[{i}].ar: harakat belum lengkap (rasio {alat.kepadatan_harakat(x["ar"]):.2f} < {A["harakat"]})')
        for tm in re.finditer(r'data-t="([^"]+)"', x['ar']):
            if tm.group(1) not in alat.tokoh():
                issues.append(f'{uid}.{fk}[{i}].ar [TOKOH] kunci "{tm.group(1)}" belum ada di tokoh.json / tokoh-tambahan/')
        ar_all.append(x['ar'])
        id_len += alat.text_len(x['id'])
        check_prosa(x['id'], issues, f'{uid}.{fk}[{i}].id', alat.tokoh())
    asli = alat.tanpa_harakat(asli_txt)
    baru = alat.tanpa_harakat(' '.join(ar_all))
    if asli != baru:
        a, b = asli.split(), baru.split()
        j = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        issues.append(f'{uid}.{fk} [TEKS] gabungan potongan ≠ {nama} (setelah koreksi sumber/koreksi/) — huruf/tanda baca berubah, terpotong, atau dobel. '
                      f'Beda mulai kata ke-{j + 1}: asli «{" ".join(a[j:j + 6])}» · tulisan «{" ".join(b[j:j + 6])}»')
    if id_len < A['tr'] * len(asli):
        issues.append(f'{uid}.{fk}: terjemah terlalu pendek ({id_len} huruf < {A["tr"]:.1f} × {len(asli)} huruf Arab); terjemahkan utuh')
    return ' '.join(ar_all)


def check_koreksi(uid, u, issues):
    """Koreksi salah cetak hanya untuk kesalahan yang JELAS (huruf hilang/tertukar, kata tergabung/terpisah)."""
    for e in alat.koreksi().get(uid, []):
        p = f'{uid} [KOREKSI {e["_f"]}]'
        if set(e) - {'id', 'f', 'salah', 'benar', 'alasan', '_f'}:
            issues.append(f'{p} field hanya id, f, salah, benar, alasan')
        if e['f'] not in ('mt', 'sy'):
            issues.append(f'{p} "f" harus "mt" (matan) atau "sy" (syarah)'); continue
        s, b = e.get('salah', ''), e.get('benar', '')
        if not s or not b or s == b:
            issues.append(f'{p} "salah" dan "benar" wajib diisi dan berbeda'); continue
        n = (u.get(e['f']) or '').count(s)
        if n != 1:
            issues.append(f'{p} "{s}" muncul {n}× di {"matan" if e["f"] == "mt" else "syarah"} unit ini; tambahkan kata sekitarnya agar unik'); continue
        if alat.DIAC.search(s + b):
            issues.append(f'{p} tulis tanpa harakat')
        a1, b1 = alat.tanpa_harakat(s), alat.tanpa_harakat(b)
        beda = sum(1 for x in difflib.ndiff(a1, b1) if x[0] in '+-')
        if beda > 4:
            issues.append(f'{p} perubahan terlalu besar ({beda} huruf) — koreksi hanya untuk salah cetak yang jelas')
        if alat.text_len(e.get('alasan', '')) < 15:
            issues.append(f'{p} "alasan" wajib (≥ 15 huruf), mis. "huruf ha hilang; maknanya \'aku benci\'"')


def svg_count(S):
    return sum(len(re.findall(r'<svg\b', S.get(f, '') or '')) for f in PROSA)


BOLEH_PM = {('b', 'tkh')}
BOLEH_PS = {('span', 'mtn'), ('span', 'hd'), ('span', 'qw'), ('span', 'q'), ('b', 'tkh')}


def check_unit(uid, T):
    issues = []
    U = alat.units()
    if uid not in U:
        return [f'{uid}: tidak ada di data.json'], 0
    b, k, u = U[uid]
    f = alat.berkas(uid)
    if not os.path.exists(f):
        return [f'{uid}: berkas {os.path.relpath(f, alat.ROOT)} belum ada'], 0
    try:
        S = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        return [f'{uid}: JSON rusak ({e})'], 0
    prosa = alat.prosa_saja(k)
    pertama = u['bag'] in (0, 1)
    terakhir = u['bag'] == u['bagn']
    K = alat.koreksi()
    mt = alat.teks_benar(k['u'][0], 'mt', K) if not prosa else ''
    sy = alat.teks_benar(u, 'sy', K)
    A = AMBANG(alat.HURUF.findall(mt).__len__() if pertama else 0, len(alat.HURUF.findall(sy)))

    for fk in S:
        if fk not in UNIT_FIELDS:
            issues.append(f'{uid}: field tidak dikenal "{fk}"')
    if S.get('id') != uid:
        issues.append(f'{uid}: "id" harus "{uid}"')
    if not S.get('title') or not (2 <= len(S['title'].split()) <= 10):
        issues.append(f'{uid}: title wajib 2–10 kata')
    check_koreksi(uid, u, issues)

    # Matan Ibnu 'Athaillah: hanya di bagian pertama
    if not prosa and pertama and mt:
        check_pairs(S, 'pm', mt, issues, uid, A, "matan Ibnu 'Athaillah", BOLEH_PM)
    elif S.get('pm'):
        issues.append(f'{uid}.pm: matan hanya ditulis di bagian pertama' if not prosa else f'{uid}.pm: Muqaddimah/Penutup asy-Syarqawi tanpa pm')

    # Syarah asy-Syarqawi: wajib bila ada di sumber
    if sy:
        ps_ar = check_pairs(S, 'ps', sy, issues, uid, A, 'syarah asy-Syarqawi', BOLEH_PS)
        if mt and ps_ar is not None and (bigram(mt) & bigram(sy)) and 'class="mtn"' not in ps_ar:
            issues.append(f'{uid}.ps: lafaz matan yang dikutip di dalam syarah wajib ditandai <span class="mtn">…</span>')
    elif S.get('ps'):
        issues.append(f'{uid}.ps: asy-Syarqawi tidak mensyarah bagian ini menurut sumber; hapus ps')

    for fk in PROSA:
        if S.get(fk):
            check_prosa(S[fk], issues, f'{uid}.{fk}', T)
            check_svgs(S[fk], issues, f'{uid}.{fk}')

    # Kosakata
    mf = S.get('mf', '')
    if mf:
        if re.search(r'<t(?:head|body)\b', mf, re.I):
            issues.append(f'{uid}.mf: dilarang <thead>/<tbody>')
        if not re.match(r'^<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>', mf.strip()):
            issues.append(f'{uid}.mf: header harus persis <table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>')
        rows = len(re.findall(r'<tr><td>', mf))
        if rows < A['mf']:
            issues.append(f'{uid}.mf: minimal {A["mf"]} baris (dapat {rows})')
        if rows > A['mf_max']:
            issues.append(f'{uid}.mf: maksimal {A["mf_max"]} baris (dapat {rows})')
        if S.get('mfn') != rows:
            issues.append(f'{uid}.mfn: harus {rows}')
    else:
        issues.append(f'{uid}.mf: tabel kosakata wajib')

    # Inti hikmah (bagian pertama)
    if not prosa and pertama and alat.text_len(S.get('ik', '')) < A['ik']:
        issues.append(f'{uid}.ik: bagian pertama wajib Inti Hikmah ≥ {A["ik"]} huruf (dapat {alat.text_len(S.get("ik", ""))})')
    if (prosa or not pertama) and S.get('ik'):
        issues.append(f'{uid}.ik: Inti Hikmah hanya di bagian pertama hikmah/mukatabat/munajat')

    # Penjelasan
    ex = S.get('ex', '')
    if alat.text_len(ex) < A['ex']:
        issues.append(f'{uid}.ex: minimal {A["ex"]} huruf (dapat {alat.text_len(ex)})')
    if len(re.findall(r'<h4>\s*\d+\.', ex)) < A['h4']:
        issues.append(f'{uid}.ex: minimal {A["h4"]} subjudul <h4>N. …</h4>')

    # Catatan kritis: wajib bila teks memuat hadits / istilah & kisah rawan
    asli = alat.tanpa_harakat(mt + ' ' + sy)
    kr = S.get('kr', '')
    if HADITS.search(asli):
        if alat.text_len(kr) < A['kr_hadits']:
            issues.append(f'{uid}.kr: matan/syarah memuat hadits → Catatan Kritis ≥ {A["kr_hadits"]} huruf tentang derajatnya (dapat {alat.text_len(kr)})')
        elif not DERAJAT_KATA.search(re.sub(r'<[^>]+>', ' ', kr)):
            issues.append(f'{uid}.kr: sebutkan derajat hadits yang dikutip (shahih/hasan/dha\'if/palsu/tidak ditemukan …)')
    elif RAWAN.search(asli) and alat.text_len(kr) < A['kr_rawan']:
        issues.append(f'{uid}.kr: teks memuat istilah/kisah rawan (fana\', kasyf, karamah, …) → Catatan Kritis ≥ {A["kr_rawan"]} huruf')

    # Penutup hikmah: dalil, amalan, miskonsepsi, muhasabah di bagian terakhir
    dl, am, nt, mh = (S.get(x, '') for x in ('dl', 'am', 'nt', 'mh'))
    if not prosa and terakhir:
        if alat.text_len(dl) < A['dl'] or '<ul class="dalil">' not in dl or len(re.findall(r'<li\b', dl)) < A['dl_li']:
            issues.append(f'{uid}.dl: bagian terakhir wajib Dalil <ul class="dalil"> ≥ {A["dl_li"]} butir, ≥ {A["dl"]} huruf')
        if alat.text_len(am) < A['am']:
            issues.append(f'{uid}.am: Pelajaran & Amalan minimal {A["am"]} huruf (dapat {alat.text_len(am)})')
        if am and not re.search(r'class="(?:langkah|kasus|cards)"', am):
            issues.append(f'{uid}.am: wajib memuat <ol class="langkah">, .kasus, atau .cards')
        if not nt:
            issues.append(f'{uid}.nt: bagian terakhir wajib Miskonsepsi')
        n_li = len(re.findall(r'<li\b', mh))
        if '<ul class="mhs">' not in mh or n_li < A['mh']:
            issues.append(f'{uid}.mh: bagian terakhir wajib Muhasabah <ul class="mhs"> ≥ {A["mh"]} butir (dapat {n_li})')
    else:
        for x in ('dl', 'am', 'mh'):
            if S.get(x):
                issues.append(f'{uid}.{x}: hanya di bagian terakhir hikmah/mukatabat/munajat')
    if nt and ('class="nb nb-k"' not in nt or 'class="kr"' not in nt):
        issues.append(f'{uid}.nt: format <section class="nb nb-k"> berisi .kr (Keliru / Yang benar)')
    if nt and (prosa or not terakhir):
        issues.append(f'{uid}.nt: Miskonsepsi hanya di bagian terakhir')
    return issues, svg_count(S)


def check_induk(kid, T, lengkap=True):
    b, k = alat.induk(kid)
    if not k:
        return [f'{kid} tidak ada']
    issues, nsvg, seen = [], 0, {}
    for u in k['u']:
        if not lengkap and not os.path.exists(alat.berkas(u['id'])):
            continue
        ui, n = check_unit(u['id'], T)
        issues += ui; nsvg += n
        if os.path.exists(alat.berkas(u['id'])):
            try:
                S = json.load(open(alat.berkas(u['id']), encoding='utf-8'))
            except Exception:
                continue
            for fk in ('ex', 'am', 'kr', 'dl'):
                for pm in re.findall(r'<p>(.*?)</p>', S.get(fk, ''), re.S):
                    sig = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', pm)).strip().lower()
                    if len(sig) >= 140:
                        if sig in seen and seen[sig] != u['id']:
                            issues.append(f'{u["id"]}.{fk} [BOILERPLATE] paragraf identik dengan {seen[sig]}')
                        seen.setdefault(sig, u['id'])
    if not alat.prosa_saja(k) and nsvg > SVG_PER_HIKMAH:
        issues.append(f'{kid} [SVG KUOTA] {nsvg} SVG > {SVG_PER_HIKMAH}; pertahankan yang paling menjelaskan')
    return issues


def check_bab(bn, T):
    f = alat.P('syarah', f'{bn:03d}', 'bab.json')
    if not os.path.exists(f):
        return [f'Bab {bn}: {os.path.relpath(f, alat.ROOT)} belum ada']
    try:
        S = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        return [f'Bab {bn}: JSON rusak ({e})']
    B = {b['bn']: b for b in alat.bab()}
    jenis = B[bn]['jenis'] if bn in B else '?'
    issues = []
    for fk in S:
        if fk not in BAB_FIELDS:
            issues.append(f'Bab {bn}: field tidak dikenal "{fk}"')
    if S.get('bn') != bn:
        issues.append(f'Bab {bn}: "bn" harus {bn}')
    if not S.get('id'):
        issues.append(f'Bab {bn}: "id" (judul Indonesia) wajib')
    mi = 400 if jenis in ('muqaddimah', 'penutup') else 600
    if alat.text_len(S.get('intro', '')) < mi:
        issues.append(f'Bab {bn}.intro: minimal {mi} huruf')
    if jenis not in ('muqaddimah', 'penutup') and ('<ol class="ksl">' not in S.get('ks', '') or alat.text_len(S.get('ks', '')) < 400):
        issues.append(f'Bab {bn}.ks: wajib <ol class="ksl"> (pelajaran bab) ≥ 400 huruf')
    for fk in ('intro', 'ks'):
        check_prosa(S.get(fk, ''), issues, f'Bab {bn}.{fk}', T)
        if '<svg' in S.get(fk, ''):
            issues.append(f'Bab {bn}.{fk}: SVG tidak dipakai di pembuka bab')
    return issues


def check_buku(T):
    f = alat.P('syarah', 'buku.json')
    if not os.path.exists(f):
        return ['syarah/buku.json belum ada']
    S = json.load(open(f, encoding='utf-8'))
    issues = [f'buku.json: field tidak dikenal "{x}"' for x in S if x not in BUKU_FIELDS]
    for fk, mn in BUKU_MIN.items():
        if alat.text_len(S.get(fk, '')) < mn:
            issues.append(f'buku.json.{fk}: minimal {mn} huruf (dapat {alat.text_len(S.get(fk, ""))})')
        check_prosa(S.get(fk, ''), issues, f'buku.{fk}', T)
        check_svgs(S.get(fk, ''), issues, f'buku.{fk}')
    if 'class="ist"' not in S.get('istilah', ''):
        issues.append('buku.json.istilah: wajib kamus <dl class="ist">')
    return issues


def check_tokoh_semua(T, hanya_dipakai=False):
    issues = []
    dipakai = set()
    for g in glob.glob(alat.P('syarah', '[0-9][0-9][0-9]', '*.json')) + glob.glob(alat.P('syarah', 'buku.json')):
        dipakai |= set(re.findall(r'data-t=\\?"([^"\\]+)', open(g, encoding='utf-8').read()))
    for k, v in T.items():
        if hanya_dipakai and k not in dipakai:
            continue
        issues += check_tokoh_entri(k, v)
    for k in sorted(dipakai - set(T)):
        issues.append(f'tokoh "{k}" dipakai di syarah tetapi belum ada entrinya')
    return issues


def unit_jilid(j):
    J = alat.jilid()[j - 1]
    return [u['id'] for b, k in alat.induk_list() if J['dari'] <= b['bn'] <= J['sampai'] for u in k['u']], J


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit()
    T = alat.tokoh()
    issues = []
    lengkap = '--lengkap' in a
    if alat.sumber() != 'syarqawi':
        print('!! data.json masih kerangka matan saja (lihat PROMPT-SUMBER.md)')
    if a[0] == 'buku':
        issues = check_buku(T)
    elif a[0] == 'tokoh':
        issues = check_tokoh_semua(T)
    elif a[0] == 'bab' and len(a) > 1:
        issues = check_bab(int(a[1]), T)
    elif a[0] == '--paket' and len(a) > 2:
        p = json.load(open(alat.P('paket', f'jilid-{a[1]}.json'), encoding='utf-8'))[int(a[2]) - 1]
        for kid in p['induk']:
            issues += check_induk(kid, T, lengkap)
    elif a[0] in ('--jilid', '--semua'):
        jj = [int(a[1])] if a[0] == '--jilid' else list(range(1, len(alat.jilid()) + 1))
        for j in jj:
            ids, J = unit_jilid(j)
            for b in alat.bab():
                if J['dari'] <= b['bn'] <= J['sampai']:
                    issues += check_bab(b['bn'], T)
            for kid in dict.fromkeys(alat.units()[x][1]['kid'] for x in ids):
                issues += check_induk(kid, T, True)
        if a[0] == '--semua' or '1' in a[1:2]:
            issues += check_buku(T)
        issues += check_tokoh_semua(T, hanya_dipakai=True)
    elif a[0] in ('m', 'p') or re.fullmatch(alat.KID_RE, a[0]) and a[0] in {k['kid'] for _, k in alat.induk_list()}:
        issues = check_induk(a[0], T, True)
    elif re.fullmatch(alat.UID_RE, a[0]):
        issues, _ = check_unit(a[0], T)
        f = alat.berkas(a[0]) if a[0] in alat.units() else ''
        if f and os.path.exists(f):
            for key in set(re.findall(r'data-t=\\?"([^"\\]+)', open(f, encoding='utf-8').read())):
                if key in T:
                    issues += check_tokoh_entri(key, T[key])
    else:
        print(__doc__); sys.exit(1)
    for e in issues:
        print('  -', e)
    print(f'TOTAL ISSUES: {len(issues)}')
    sys.exit(1 if issues else 0)


if __name__ == '__main__':
    main()
