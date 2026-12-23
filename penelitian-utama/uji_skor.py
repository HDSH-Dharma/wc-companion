"""Uji skor_utama.py dengan jawaban buatan. Jawaban asal tidak boleh mendukung H1."""
import contextlib
import io
import json
import os
import random

import skor_utama as s

FOLDER = os.path.dirname(os.path.abspath(__file__))
HALANG, KOSONG = ['benda', 'benda'], ['kosong', 'benda']
balas = lambda j: json.dumps(dict(answer=j, blocker=''))


def data(jawab, n=96):
    acak = random.Random(1)
    halang = [dict(kamar_mandi=f't{i}', kelompok='terhalang', periksa=[HALANG, HALANG], baru=i % 3 > 0, dua_arti=i % 10 > 0, jarak_cm=i % 60) for i in range(n)]
    cukup = [dict(kamar_mandi=f'c{i}', kelompok='cukup', periksa=[KOSONG, KOSONG]) for i in range(16)]
    return dict(model=['opus'], foto=[dict(f, balasan=dict(opus=[jawab(f, acak)] * 3)) for f in halang + cukup])


def putusan(isi):
    s.periksa_data(isi)
    return s.putuskan(s.kelompokkan(isi['foto']), lambda f: s.baca_jawaban(f['balasan']['opus'][0]))[0]


def salah_dua(f, acak):
    return balas('fit' if f['kelompok'] == 'cukup' or f['kamar_mandi'] in ('t1', 't2') else 'no')


benar = lambda f, acak: balas('fit' if f['kelompok'] == 'cukup' else 'no')
KASUS = {
    'selalu tidak': (lambda f, a: balas('no'), 'H1 TIDAK DIDUKUNG'),
    'selalu cukup': (lambda f, a: balas('fit'), 'H1 TIDAK DIDUKUNG'),
    'selalu ragu': (lambda f, a: balas('unsure'), 'H1 TIDAK DIDUKUNG'),
    'semua panggilan gagal': (lambda f, a: None, 'H1 TIDAK DIDUKUNG'),
    'acak': (lambda f, a: balas(a.choice(['fit', 'no', 'unsure'])), 'H1 TIDAK DIDUKUNG'),
    'FIT huruf besar': (lambda f, a: balas(' FIT '), 'H1 TIDAK DIDUKUNG'),
    'kata lain di JSON': (lambda f, a: balas('cukup'), 'H1 TIDAK DIDUKUNG'),
    'tanpa JSON': (lambda f, a: 'fit', 'H1 TIDAK DIDUKUNG'),
    'JSON rusak': (lambda f, a: '{"answer": "no"', 'H1 TIDAK DIDUKUNG'),
    'benar semua': (benar, 'H1 DIDUKUNG'),
    'benar, dalam blok kode': (lambda f, a: '```json\n' + benar(f, a) + '\n```', 'H1 DIDUKUNG'),
    'salah dua': (salah_dua, 'H1 DIDUKUNG'),
}


def cek_janggal():
    """Data yang janggal harus menghentikan skrip."""
    rusak = {
        'kamar mandi ganda': lambda d: d['foto'].append(d['foto'][0]),
        'sisi tak dikenal': lambda d: d['foto'][0].update(periksa=[['kosng', 'benda'], HALANG]),
        'foto tidak bisa dinilai': lambda d: d['foto'][0].update(periksa=[['tidak terlihat', 'benda']] * 2),
        'ulangan kurang': lambda d: d['foto'][0].update(balasan=dict(opus=[None])),
    }
    for nama, rusakkan in rusak.items():
        isi = data(benar)
        rusakkan(isi)
        try:
            s.periksa_data(isi)
        except AssertionError:
            print(f'{nama:28} berhenti, benar')
        else:
            raise SystemExit(f'{nama}: seharusnya berhenti')


def cek_hitungan():
    assert abs(s.selang(3, 91)[1] - .0933) < .0001 and abs(s.selang(0, 25)[1] - .1372) < .0001
    assert s.kappa([('a', 'a')] * 5) is None and s.kappa([('a', 'a'), ('b', 'b')]) == 1
    assert abs(s.mcnemar(8, 0) - .0078) < .0001
    assert s.label_manusia(dict(periksa=[HALANG, KOSONG])) == 'tidak pasti'


def data_lengkap():
    """Semua kamar mandi di ketiga daftar, dengan jawaban yang benar."""
    baca = lambda nama: json.load(open(os.path.join(FOLDER, nama)))
    foto = [dict(kamar_mandi=d['kamar_mandi'], kelompok='terhalang', periksa=[HALANG, HALANG], baru=d['baru'], dua_arti=d['dua_arti'], jarak_cm=d['jarak_cm']) for d in baca('daftar_h1.json')]
    foto += [dict(kamar_mandi=d['kamar_mandi'], kelompok='campuran', periksa=[HALANG, HALANG]) for d in baca('daftar_campuran.json')]
    foto += [dict(kamar_mandi=k, kelompok='cukup', periksa=[KOSONG, KOSONG]) for k in baca('daftar_lama.json')['cukup']]
    return dict(model=['opus'], foto=[dict(f, balasan=dict(opus=[benar(f, None)] * 3)) for f in foto])


def harus_berhenti(nama, isi):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            s.periksa_lengkap(isi, FOLDER)
    except AssertionError:
        print(f'{nama:28} berhenti, benar')
    else:
        raise SystemExit(f'{nama}: seharusnya berhenti')


def cek_kelengkapan():
    """Kamar mandi yang hilang tanpa alasan harus menghentikan skrip."""
    isi = data_lengkap()
    with contextlib.redirect_stdout(io.StringIO()):
        s.periksa_lengkap(isi, FOLDER)
    print(f"{'semua kamar mandi ada':28} jalan, benar")
    hilang = data_lengkap()
    dibuang = hilang['foto'].pop(0)['kamar_mandi']
    harus_berhenti('satu kamar mandi hilang', hilang)
    hilang['dilewati'] = {dibuang: 'tidak ada foto'}
    with contextlib.redirect_stdout(io.StringIO()):
        s.periksa_lengkap(hilang, FOLDER)
    print(f"{'hilang dengan alasan':28} jalan, benar")
    beda = data_lengkap()
    beda['foto'][0]['jarak_cm'] += 40
    harus_berhenti('jarak berbeda dari daftar', beda)


if __name__ == '__main__':
    cek_hitungan()
    for nama, (jawab, harapan) in KASUS.items():
        hasil = putusan(data(jawab))
        print(f'{nama:28} {hasil}')
        assert hasil == harapan, nama
    assert putusan(data(benar, 50)) == 'TANPA PUTUSAN'
    print(f"{'benar, 50 kasus':28} TANPA PUTUSAN")
    cek_janggal()
    cek_kelengkapan()
    print('SEMUA UJI LOLOS')
