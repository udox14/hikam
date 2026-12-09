#!/usr/bin/env python3
"""Bahan kerja Syarah al-Hikam tanpa membaca data.json / sumber utuh.

  python3 ambil.py --daftar            -> semua bab & bahasan beserta status (✓ = berkas ada)
  python3 ambil.py 2                   -> peta Bab 2: daftar hikmah, unit, jumlah kata, halaman
  python3 ambil.py h12                 -> SATU HIKMAH utuh: matan + seluruh syarah semua bagiannya (baca ini sebelum menulis)
  python3 ambil.py h12b                -> satu unit: matan + syarah bagian itu + saran potongan bernomor
  python3 ambil.py mk1 / mj3 / m1 / p1 -> al-Mukatabat / al-Munajat / Muqaddimah / Penutup asy-Syarqawi
  python3 ambil.py --bagi 1 12         -> bagi Jilid 1 ke 12 paket seimbang (hikmah utuh per paket) -> paket/jilid-1.json
  python3 ambil.py --paket 1 3         -> isi & status paket 3 Jilid 1

Id: hN = hikmah ke-N (penomoran standar 264 hikmah); hNa, hNb, … = bagian-bagian hikmah yang syarahnya panjang;
mkN = al-Mukatabat ke-N; mjN = al-Munajat ke-N; m1, m2, … = Muqaddimah asy-Syarqawi; p1, … = Penutup asy-Syarqawi.
Satu hikmah SELALU dikerjakan utuh oleh satu agen (semua bagiannya).
"""
import glob, json, os, re, signal, sys
if hasattr(signal, 'SIGPIPE'):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat


def selesai():
    return {os.path.basename(f)[:-5] for f in glob.glob(alat.P('syarah', '[0-9][0-9][0-9]', '*.json'))
            if os.path.basename(f) != 'bab.json'}


def peringatan_sumber():
    if alat.sumber() != 'syarqawi':
        print('!! KERANGKA MATAN SAJA — syarah asy-Syarqawi belum ada (sumber/syarqawi.txt). Jalankan PROMPT-SUMBER.md dulu; '
              'jangan menulis syarah sebelum itu.\n')


def nama_induk(k):
    return alat.NAMA_JENIS[k['jenis']] if alat.prosa_saja(k) else k['kid']


def daftar():
    peringatan_sumber()
    S = selesai()
    tu = td = 0
    for b in alat.bab():
        bj = '✓bab' if os.path.exists(alat.P('syarah', f"{b['bn']:03d}", 'bab.json')) else '    '
        print(f"\n=== Bab {b['bn']} [{b['jenis']}] {b['ar']} {b['sub']} {bj}")
        for k in b['kh']:
            n = len(k['u']); d = sum(1 for u in k['u'] if u['id'] in S)
            tu += n; td += d
            kw = sum(u['kata'] for u in k['u'])
            print(f"  {nama_induk(k):>11} {d}/{n} bagian · {kw:5d} kata · {k['ar'][:70]}")
    print(f'\nTOTAL: {td} / {tu} unit selesai')


def peta_bab(bn):
    peringatan_sumber()
    B = {b['bn']: b for b in alat.bab()}
    if bn not in B:
        sys.exit(f'Bab {bn} tidak ada')
    b = B[bn]; S = selesai()
    print(f"Bab {bn} [{b['jenis']}] · {b['ar']} {b['sub']} · bab.json: {'ADA' if os.path.exists(alat.P('syarah', f'{bn:03d}', 'bab.json')) else 'belum'}")
    for k in b['kh']:
        print(f"\n  {nama_induk(k)}: {k['ar']}")
        for u in k['u']:
            print(f"    {'✓' if u['id'] in S else '·'} {u['id']:6s} {u['kata']:4d} kata · hlm {u['pg']}")


def potongan(t, sasaran=30):
    """Saran potongan Arab: per kalimat, digabung sampai ±sasaran kata. Agen BOLEH mengubah batasnya."""
    out = []
    for para in (t or '').split('\n'):
        buf = ''
        for s in re.split(r'(?<=[.؟!:؛])\s+', para):
            if buf and len(alat.words(buf)) + len(alat.words(s)) > sasaran:
                out.append(buf.strip()); buf = ''
            buf += ' ' + s
        if buf.strip():
            out.append(buf.strip())
    return out


def tampil_unit(uid, saran=True):
    U = alat.units()
    if uid not in U:
        sys.exit(f'Unit {uid} tidak ada.')
    b, k, u = U[uid]
    print(f"=== {uid} · {alat.label(u, k)} · Bab {b['bn']} · {u['kata']} kata · hlm {u['pg']} ===")
    pertama = u['bag'] in (0, 1)
    terakhir = u['bag'] == u['bagn']
    if u.get('bagn'):
        print('Bagian-bagian: ' + ' · '.join(x['id'] for x in k['u'])
              + ('  (bagian pertama: wajib pm & ik)' if pertama else '  (bukan bagian pertama: TANPA pm & ik)')
              + ('  (bagian terakhir: wajib dl, am, nt, mh)' if terakhir else ''))
    if u['mt'] and not alat.prosa_saja(k):
        print('\n--- MATAN IBNU \'ATHAILLAH' + (' (field pm di bagian ini)' if pertama else ' (sudah di bagian pertama; jangan ditulis ulang)') + ' ---')
        print(u['mt'])
        if saran and pertama:
            print('\n--- SARAN POTONGAN pm (gabungan HARUS sama persis dengan matan, hanya ditambah harakat) ---')
            for i, p in enumerate(potongan(u['mt'], 24), 1):
                print(f'[{i}] {p}')
    if u['sy']:
        print('\n--- SYARAH ASY-SYARQAWI (field ps; paragraf dipisah baris kosong) ---')
        print(u['sy'].replace('\n', '\n\n'))
        if saran:
            print('\n--- SARAN POTONGAN ps (gabungan HARUS sama persis dengan syarah bagian ini, hanya ditambah harakat & tag) ---')
            for i, p in enumerate(potongan(u['sy']), 1):
                print(f'[{i}] {p}')
    elif not alat.prosa_saja(k):
        print('\n(asy-Syarqawi tidak mensyarah bagian ini — tanpa ps; penjelasan bersandar pada syarah lain)')


def tampil_induk(kid):
    b, k = alat.induk(kid)
    if not k:
        sys.exit(f'{kid} tidak ada.')
    S = selesai()
    print(f"### {alat.NAMA_JENIS[k['jenis']].upper()} {k['no']} · Bab {b['bn']}")
    print('Unit: ' + ' · '.join(f"{u['id']}{'✓' if u['id'] in S else ''} ({u['kata']} kata)" for u in k['u']))
    print('Kerjakan semua unit berurutan oleh agen yang sama.\n')
    for u in k['u']:
        tampil_unit(u['id'], saran=len(k['u']) == 1)
        print()


def bagi(j, n):
    J = alat.jilid()[j - 1]
    KH = [(b, k) for b, k in alat.induk_list() if J['dari'] <= b['bn'] <= J['sampai']]
    beban = lambda k: sum(u['kata'] for u in k['u']) + 250 * len(k['u'])   # tiap unit punya beban tetap
    urut = sorted(KH, key=lambda x: -beban(x[1]))
    pk = [{'paket': i + 1, 'induk': [], 'unit': [], 'beban': 0} for i in range(n)]
    for b, k in urut:
        p = min(pk, key=lambda x: x['beban'])
        p['induk'].append(k['kid']); p['unit'].extend(u['id'] for u in k['u']); p['beban'] += beban(k)
    ordr = alat.order(); oi = {u: i for i, u in enumerate(ordr)}
    for p in pk:
        p['induk'].sort(key=lambda kid: oi[[x['id'] for x in alat.induk(kid)[1]['u']][0]])
        p['unit'].sort(key=lambda u: oi[u])
    os.makedirs(alat.P('paket'), exist_ok=True)
    f = alat.P('paket', f'jilid-{j}.json')
    json.dump(pk, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in pk:
        print(f"Paket {p['paket']:2d}: {len(p['unit']):3d} unit · beban {p['beban']:6d} · {', '.join(p['induk'])}")
    print(f'tulis {os.path.relpath(f, alat.ROOT)}')


def paket(j, i):
    f = alat.P('paket', f'jilid-{j}.json')
    if not os.path.exists(f):
        sys.exit(f'Belum ada paket Jilid {j}: python3 ambil.py --bagi {j} N')
    p = json.load(open(f, encoding='utf-8'))[i - 1]
    S = selesai()
    print(f"Paket {i} Jilid {j}: {', '.join(p['induk'])}")
    print(f"Selesai {sum(1 for u in p['unit'] if u in S)} / {len(p['unit'])}: " + ' '.join(u + ('✓' if u in S else '') for u in p['unit']))


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return
    if a[0] == '--daftar':
        daftar()
    elif a[0] == '--bagi' and len(a) == 3:
        bagi(int(a[1]), int(a[2]))
    elif a[0] == '--paket' and len(a) == 3:
        paket(int(a[1]), int(a[2]))
    elif a[0].isdigit():
        peta_bab(int(a[0]))
    elif a[0] in ('m', 'p') or re.fullmatch(alat.KID_RE, a[0]):
        peringatan_sumber(); tampil_induk(a[0])
    elif re.fullmatch(alat.UID_RE, a[0]):
        peringatan_sumber(); tampil_unit(a[0])
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
