#!/usr/bin/env python3
"""Bangun data.json (kerangka kitab) dari teks sumber al-Hikam + Syarah asy-Syarqawi.

  python3 sumber/parse.py            -> pakai sumber/syarqawi.txt bila ada (UTAMA); bila belum ada, kerangka matan saja
  python3 sumber/parse.py --cek      -> laporan saja, tidak menulis data.json

Sumber:
  sumber/openiti-hikam-IAC.txt   matan 264 hikmah (OpenITI, sudah terpisah per hikmah, bersih) -> pembanding & cadangan matan hikmah
  sumber/openiti-hikam-JK.txt    matan lengkap + al-Mukatabat + al-Munajat (OpenITI, teks kasar) -> cadangan sementara saja
  sumber/syarqawi.txt            transkripsi Syarah asy-Syarqawi (dibuat lewat PROMPT-SUMBER.md), format:

      === MUQADDIMAH | hlm 2
      <paragraf khutbah/pengantar asy-Syarqawi, satu paragraf satu baris>
      === BAB 1 | <judul bab Arab bila tercetak>           (opsional; bila tidak ada, pakai sumber/kelompok.json)
      === HIKMAH 1 | hlm 4
      --- MATAN
      <teks hikmah sebagaimana tercetak di edisi Syarqawi>
      --- SYARAH
      <paragraf syarah, satu paragraf satu baris; pergantian halaman boleh ditandai [[hlm 5]]>
      === MUKATABAT 1 | hlm 120
      --- MATAN / --- SYARAH (sama)
      === MUNAJAT 1 | hlm 131
      --- MATAN / --- SYARAH (SYARAH boleh kosong bila Syarqawi tidak mensyarahnya)
      === PENUTUP | hlm 140
      <paragraf penutup asy-Syarqawi>

Kerangka hasil:
  Bab 0   = Muqaddimah asy-Syarqawi (unit m1, m2, …)
  Bab 1–K = kelompok hikmah (dari penanda BAB di sumber, atau sumber/kelompok.json, atau per 20 hikmah)
  lalu    = al-Mukatabat (mk1, …), al-Munajat (mj1, …), Penutup asy-Syarqawi (p1, …)
  Unit    = satu bahasan. Hikmah dengan syarah pendek = 1 unit (h12). Syarah panjang dipecah per paragraf
            menjadi beberapa bagian (h12a, h12b, …), sasaran ±TARGET kata syarah per bagian.
Laporan: sumber/laporan-parse.txt
"""
import difflib, json, os, re, signal, sys
if hasattr(signal, 'SIGPIPE'):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
TARGET, MAKS, PECAH_PARA = 380, 560, 650
PER_KELOMPOK = 20

DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')


def nw(w):
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    return w.replace('ى', 'ي').replace('ة', 'ه')


def kata(t):
    return len(re.findall(r'[ء-ي]+', DIAC.sub('', t or '')))


def huruf(t):
    return len(re.findall(r'[ء-ي]', DIAC.sub('', t or '')))


def rapi(t):
    t = re.sub(r'[ \t]+', ' ', t or '')
    return '\n'.join(x.strip() for x in t.split('\n') if x.strip())


# ------------------------------------------------------------------ OpenITI
def baca_openiti(f):
    t = open(f, encoding='utf-8').read()
    if '#META#Header#End#' in t:
        t = t.split('#META#Header#End#', 1)[1]
    t = re.sub(r'\n~~', ' ', t)
    t = re.sub(r'PageV\d+P\d+|\bms\d+\b', '', t)
    return t


def hikam_iac():
    f = os.path.join(D, 'openiti-hikam-IAC.txt')
    out = []
    for l in baca_openiti(f).splitlines():
        if l.startswith('# '):
            s = re.sub(r'\s+', ' ', l[2:]).strip()
            s = re.sub(r'\s+([،,.؛:؟!])', r'\1', s)
            if s:
                out.append(s)
    return out


def penutup_jk():
    """al-Mukatabat & al-Munajat dari teks JK (kasar, OCR) — CADANGAN SEMENTARA sampai syarqawi.txt ada."""
    t = re.sub(r'\s+', ' ', baca_openiti(os.path.join(D, 'openiti-hikam-JK.txt'))).replace(' # | ', ' ')
    a = t.find('( ومما كتب'); b = t.find('( وقال رضي الله عنه في مناجاته')
    if a < 0 or b < 0:
        return [], []
    mk_raw = t[a:b]
    mk = [x.strip(' ()') for x in re.split(r'\(\s*وقال رضي الله عنه لما سئل', mk_raw) if x.strip()]
    if len(mk) == 2:
        mk[1] = 'وقال رضي الله عنه لما سئل ' + mk[1]
    mk = [re.sub(r'^\(?\s*ومما كتب به إلى اخوانه\s*\)\s*', '', x).strip() for x in mk]
    mj_raw = t[b:].split(')', 1)[1]
    mj = [('إلهي' + x).strip() for x in re.split(r'إله[يى]', mj_raw) if x.strip(' ،.')]
    mj = [re.sub(r'\s*\|\s*$', '', x) for x in mj]
    return mk, mj


# ------------------------------------------------------------------ Syarqawi
def baca_syarqawi(f):
    """-> list entri {jenis, no, judul, pg, mt, sy}"""
    E, cur, sec = [], None, 'sy'
    for raw in open(f, encoding='utf-8').read().splitlines():
        l = raw.strip()
        m = re.match(r'^===\s*(MUQADDIMAH|BAB|HIKMAH|MUKATABAT|MUNAJAT|PENUTUP)\s*(\d+)?\s*(?:\|\s*(.*))?$', l)
        if m:
            jenis, no, rest = m.group(1).lower(), int(m.group(2)) if m.group(2) else 0, (m.group(3) or '').strip()
            pg = ''
            mp = re.match(r'^hlm\.?\s*(\S+)\s*(.*)$', rest)
            if mp:
                pg, rest = mp.group(1), mp.group(2).strip()
            cur = {'jenis': jenis, 'no': no, 'judul': rest, 'pg': pg, 'mt': [], 'sy': []}
            E.append(cur)
            sec = 'mt' if jenis in ('hikmah', 'mukatabat', 'munajat') else 'sy'
            continue
        if cur is None or not l or l.startswith('#'):
            continue
        if re.fullmatch(r'---\s*MATAN', l):
            sec = 'mt'; continue
        if re.fullmatch(r'---\s*SYARAH', l):
            sec = 'sy'; continue
        cur[sec].append(l)
    for e in E:
        pg = e['pg']; pgs = [pg] if pg else []
        paras = []                                   # [(halaman awal paragraf, teks)]
        for p in e['sy']:
            awal = pg
            for i, seg in enumerate(re.split(r'\[\[hlm\.?\s*(\S+?)\]\]', p)):
                if i % 2:
                    pg = seg; pgs.append(seg)
                    if not paras or paras[-1][1] or not awal:
                        awal = awal or seg
            p = re.sub(r'\s*\[\[hlm\.?\s*\S+?\]\]\s*', ' ', p).strip()
            if p:
                paras.append((awal if not p.startswith('[[') else pg, re.sub(r'\s+', ' ', p)))
        e['paras'] = paras
        e['pgend'] = pg
        e['sy'] = '\n'.join(x[1] for x in paras)
        e['mt'] = rapi(' '.join(re.sub(r'\[\[hlm\.?\s*\S+?\]\]', ' ', x) for x in e['mt'])).replace('\n', ' ')
        e['pg'] = (pgs[0] + ('–' + pgs[-1] if pgs[-1] != pgs[0] else '')) if pgs else ''
    return E


# ------------------------------------------------------------------ pemecahan syarah menjadi bagian
def pecah_para(p):
    if kata(p) <= PECAH_PARA:
        return [p]
    kal = re.split(r'(?<=[.؟!:])\s+', p)
    out, buf = [], ''
    for s in kal:
        if buf and kata(buf) + kata(s) > TARGET:
            out.append(buf.strip()); buf = ''
        buf += ' ' + s
    if buf.strip():
        out.append(buf.strip())
    return out


def bagian(paras, pgend=''):
    """paras = [(halaman, teks)] -> [(teks bagian, 'hlm awal–akhir')]"""
    P = [(pg, q) for pg, p in paras for q in pecah_para(p)]
    if not P:
        return [('', '')]
    tot = sum(kata(q) for _, q in P)
    if tot <= MAKS or len(P) < 2:
        groups = [P]
    else:
        tgt = tot / max(2, round(tot / TARGET))
        groups, buf = [], []
        for x in P:
            if buf and sum(kata(q) for _, q in buf) + kata(x[1]) / 2 > tgt:
                groups.append(buf); buf = []
            buf.append(x)
        if buf:
            groups.append(buf)
        if len(groups) > 1 and sum(kata(q) for _, q in groups[-1]) < TARGET * 0.35:
            groups[-2] += groups.pop()
    out = []
    for gi, g in enumerate(groups):
        a = g[0][0]
        z = groups[gi + 1][0][0] if gi + 1 < len(groups) else (pgend or g[-1][0])
        pg = a + ('–' + z if z and z != a else '') if a else ''
        out.append(('\n'.join(q for _, q in g), pg))
    return out


def huruf_id(i):
    return 'abcdefghijklmnopqrstuvwxyz'[i]


def buat_kh(prefix, jenis, no, ar, mt, paras, pg, pgend=''):
    parts = bagian(paras, pgend) if paras else [('', pg)]
    kid = f'{prefix}{no}' if no else prefix
    U = []
    for i, (s, pgi) in enumerate(parts):
        if len(parts) == 1:
            uid = kid if no else f'{prefix}1'
        else:
            uid = f'{kid}{huruf_id(i)}' if no else f'{prefix}{i + 1}'
        U.append({'id': uid, 'kid': kid, 'bag': i + 1 if len(parts) > 1 else 0, 'bagn': len(parts) if len(parts) > 1 else 0,
                  'mt': mt, 'sy': s, 'lm': huruf(mt) if i == 0 else 0, 'ls': huruf(s),
                  'kata': (kata(mt) if i == 0 else 0) + kata(s), 'pg': pgi or pg})
    return {'kid': kid, 'jenis': jenis, 'no': no, 'ar': ar, 'u': U}


def ringkas(t, n=14):
    w = t.split()
    return ' '.join(w[:n]) + (' …' if len(w) > n else '')


# ------------------------------------------------------------------ utama
def main():
    cek = '--cek' in sys.argv
    L = []
    IAC = hikam_iac()
    L.append(f'OpenITI IAC: {len(IAC)} hikmah')
    fs = os.path.join(D, 'syarqawi.txt')
    ada_sy = os.path.exists(fs) and os.path.getsize(fs) > 1000
    E = baca_syarqawi(fs) if ada_sy else []
    SUMBER = 'syarqawi' if ada_sy else 'matan-saja'
    L.append(f'Sumber: {SUMBER}' + (f' · {len(E)} entri di syarqawi.txt' if ada_sy else ' (syarqawi.txt belum ada → syarah kosong)'))

    muq = [e for e in E if e['jenis'] == 'muqaddimah']
    hik = {e['no']: e for e in E if e['jenis'] == 'hikmah'}
    mke = [e for e in E if e['jenis'] == 'mukatabat']
    mje = [e for e in E if e['jenis'] == 'munajat']
    put = [e for e in E if e['jenis'] == 'penutup']

    # --- penanda bab dari sumber -> {nomor hikmah pertama: (judul)}
    babmark, last_bab = {}, None
    for e in E:
        if e['jenis'] == 'bab':
            last_bab = e
        elif e['jenis'] == 'hikmah' and last_bab is not None:
            babmark[e['no']] = (last_bab['no'], last_bab['judul']); last_bab = None

    # --- matan hikmah: edisi Syarqawi bila ada, selain itu IAC; laporkan beda
    N = max([len(IAC)] + list(hik))
    beda = []
    KH = []
    for n in range(1, N + 1):
        e = hik.get(n)
        iac = IAC[n - 1] if n <= len(IAC) else ''
        mt = (e['mt'] if e and e['mt'] else iac)
        if e and e['mt'] and iac:
            a, b = [nw(x) for x in re.findall(r'[ء-ي]+', DIAC.sub('', e['mt']))], [nw(x) for x in re.findall(r'[ء-ي]+', iac)]
            r = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
            if r < 0.93:
                beda.append(f'  h{n}: kemiripan {r:.2f} dengan IAC — periksa penomoran/teks\n     SY: {ringkas(e["mt"], 18)}\n     IAC: {ringkas(iac, 18)}')
        if ada_sy and not e:
            beda.append(f'  h{n}: TIDAK ADA di syarqawi.txt')
        KH.append(buat_kh('h', 'hikmah', n, ringkas(mt), mt, e['paras'] if e else [], e['pg'] if e else '', e['pgend'] if e else ''))
    if ada_sy:
        lebih = sorted(set(hik) - set(range(1, N + 1)))
        if lebih:
            beda.append(f'  nomor hikmah di luar urutan: {lebih}')

    # --- kelompok/bab hikmah
    kel = []
    fk = os.path.join(D, 'kelompok.json')
    if babmark:
        starts = sorted(babmark)
        for i, s in enumerate(starts):
            e = starts[i + 1] - 1 if i + 1 < len(starts) else N
            kel.append({'dari': s, 'sampai': e, 'ar': babmark[s][1] or f'الباب {babmark[s][0]}', 'id': ''})
        L.append(f'Bab dari penanda === BAB di syarqawi.txt: {len(kel)}')
    elif os.path.exists(fk):
        kel = json.load(open(fk, encoding='utf-8'))
        L.append(f'Bab dari sumber/kelompok.json: {len(kel)}')
    else:
        for s in range(1, N + 1, PER_KELOMPOK):
            kel.append({'dari': s, 'sampai': min(N, s + PER_KELOMPOK - 1), 'ar': f'الحكم {s}–{min(N, s + PER_KELOMPOK - 1)}', 'id': ''})
        L.append(f'Bab SEMENTARA per {PER_KELOMPOK} hikmah: {len(kel)} (tetapkan lewat === BAB di sumber atau sumber/kelompok.json)')

    BAB = []
    if muq:
        BAB.append({'bn': 0, 'jenis': 'muqaddimah', 'ar': 'مُقَدِّمَةُ الشَّارِحِ', 'id': 'Muqaddimah asy-Syarqawi', 'sub': '',
                    'kh': [buat_kh('m', 'muqaddimah', 0, 'مقدمة الشارح', '', [x for e in muq for x in e['paras']], muq[0]['pg'], muq[-1]['pgend'])]})
    else:
        BAB.append({'bn': 0, 'jenis': 'muqaddimah', 'ar': 'مُقَدِّمَةُ الشَّارِحِ', 'id': 'Muqaddimah asy-Syarqawi', 'sub': '', 'kh': []})
    bn = 0
    for g in kel:
        bn += 1
        BAB.append({'bn': bn, 'jenis': 'hikmah', 'ar': g['ar'], 'id': g.get('id', ''), 'sub': '' if g['ar'].startswith('الحكم ') else f"الحكم {g['dari']}–{g['sampai']}",
                    'kh': [k for k in KH if g['dari'] <= k['no'] <= g['sampai']]})
    tercakup = {k['no'] for b in BAB for k in b['kh'] if k['jenis'] == 'hikmah'}
    if tercakup != set(range(1, N + 1)):
        beda.append(f'  hikmah tidak masuk bab mana pun: {sorted(set(range(1, N + 1)) - tercakup)[:30]}')

    if ada_sy and (mke or mje):
        mk = [buat_kh('mk', 'mukatabat', i + 1, ringkas(e['mt'] or e['judul']), e['mt'], e['paras'], e['pg'], e['pgend']) for i, e in enumerate(mke)]
        mj = [buat_kh('mj', 'munajat', i + 1, ringkas(e['mt']), e['mt'], e['paras'], e['pg'], e['pgend']) for i, e in enumerate(mje)]
    else:
        mkt, mjt = penutup_jk()
        mk = [buat_kh('mk', 'mukatabat', i + 1, ringkas(t), t, [], '') for i, t in enumerate(mkt)]
        mj = [buat_kh('mj', 'munajat', i + 1, ringkas(t), t, [], '') for i, t in enumerate(mjt)]
        L.append(f'al-Mukatabat/al-Munajat SEMENTARA dari OpenITI JK (OCR kasar): {len(mk)} / {len(mj)}')
    bn += 1
    BAB.append({'bn': bn, 'jenis': 'mukatabat', 'ar': 'الْمُكَاتَبَاتُ', 'id': 'Surat-Surat Ibnu \'Athaillah kepada Saudara-Saudaranya', 'sub': '', 'kh': mk})
    bn += 1
    BAB.append({'bn': bn, 'jenis': 'munajat', 'ar': 'الْمُنَاجَاةُ', 'id': 'Munajat Ibnu \'Athaillah', 'sub': '', 'kh': mj})
    if put:
        bn += 1
        BAB.append({'bn': bn, 'jenis': 'penutup', 'ar': 'خَاتِمَةُ الشَّارِحِ', 'id': 'Penutup asy-Syarqawi', 'sub': '',
                    'kh': [buat_kh('p', 'penutup', 0, 'خاتمة الشارح', '', [x for e in put for x in e['paras']], put[0]['pg'], put[-1]['pgend'])]})

    # --- laporan
    tu = sum(len(k['u']) for b in BAB for k in b['kh'])
    L.append(f'\nTOTAL: {len(BAB)} bab · {sum(len(b["kh"]) for b in BAB)} bahasan induk · {tu} unit · '
             f'{sum(u["kata"] for b in BAB for k in b["kh"] for u in k["u"])} kata (matan + syarah)')
    for b in BAB:
        ku = sum(len(k['u']) for k in b['kh']); kw = sum(u['kata'] for k in b['kh'] for u in k['u'])
        L.append(f'  Bab {b["bn"]:2d} [{b["jenis"]}] {b["ar"]} {b["sub"]}: {len(b["kh"])} induk · {ku} unit · {kw} kata')
    pj = sorted(((u['kata'], u['id']) for b in BAB for k in b['kh'] for u in k['u']), reverse=True)[:8]
    L.append('Unit terpanjang: ' + ', '.join(f'{i} ({w})' for w, i in pj))
    if ada_sy:
        kosong = [k['kid'] for b in BAB for k in b['kh'] if k['jenis'] == 'hikmah' and not any(u['sy'] for u in k['u'])]
        L.append(f'Hikmah tanpa syarah: {len(kosong)} ' + ' '.join(kosong[:40]))
    if beda:
        L.append('\nPERLU DIPERIKSA:')
        L += beda
    rep = '\n'.join(L)
    print(rep)
    if cek:
        return
    open(os.path.join(D, 'laporan-parse.txt'), 'w', encoding='utf-8').write(rep + '\n')
    json.dump({'SUMBER': SUMBER, 'BAB': BAB}, open(os.path.join(ROOT, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('tulis data.json')


if __name__ == '__main__':
    main()
