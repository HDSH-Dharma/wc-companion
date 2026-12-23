"""Skrip hitung penelitian utama. Dibekukan sebelum foto dipilih.

pakai: python3 skor_utama.py data.json

data.json
  model : nama model, misalnya ["opus", "sonnet", "gpt"]
  foto  : satu butir per kamar mandi
    kamar_mandi : nomor kamar mandi
    kelompok    : "terhalang" (daftar_h1), "campuran" (daftar_campuran), atau "cukup" (16 kamar mandi lama)
    periksa     : dua pemeriksaan, masing-masing jawaban untuk dua sisi kloset:
                  "kosong", "benda", "kaca", atau "tidak terlihat"
    baru        : true kalau fotonya belum pernah dilihat (khusus terhalang)
    dua_arti    : true kalau terhalang juga menurut arti serong depan (khusus terhalang)
    jarak_cm    : jarak penghalang menurut mesin (khusus terhalang)
    balasan     : {model: [teks ulangan 1, 2, 3]}, null kalau panggilannya gagal
    kaca_dipastikan : true kalau kacanya juga tampak di video (khusus kasus kaca)
    kaca        : {model: teks balasan untuk pertanyaan_cari_kaca}, kalau ditanyakan
  dilewati      : {kamar_mandi: alasan} untuk semua yang ada di daftar tetapi tidak dihitung
  foto_pasangan : analisis tambahan, [{kamar_mandi, terlihat: teks, tertutup: teks}], model utama saja
"""
import json
import os
import re
import sys
from collections import Counter
from math import comb

MODEL_UTAMA = 'opus'
BATAS_SALAH, BATAS_KENALI, BATAS_RAGU, KASUS_MINIMAL = 0.10, 0.50, 0.40, 60
JAWABAN_SAH = ('fit', 'no', 'unsure')
SISI_SAH = ('kosong', 'benda', 'kaca', 'tidak terlihat')
KELOMPOK_SAH = ('terhalang', 'campuran', 'cukup')
# Kamar mandi di daftar H1 yang dipakai mencoba pilih_foto.py sebelum aturan dikunci
DIPAKAI_MENCOBA = ('t383239', 't421010', 't422516', 't435326', 't435929', 't437761', 't469459', 't482134', 't484266')


# --- Membaca jawaban ---

def baca_jawaban(teks):
    """Jawaban dari objek JSON pertama di balasan. Selain fit, no, atau unsure dicatat gagal."""
    cocok = re.search(r'\{.*?\}', teks or '', re.S)
    try:
        jawaban = str(json.loads(cocok.group())['answer']).strip().lower()
    except (AttributeError, ValueError, KeyError, TypeError):
        return 'gagal'
    return jawaban if jawaban in JAWABAN_SAH else 'gagal'


def baca_sisi(sisi):
    """Satu sisi kosong berarti cukup. Dua sisi terhalang berarti terhalang."""
    if 'kosong' in sisi:
        return 'cukup'
    return 'tidak bisa' if 'tidak terlihat' in sisi else 'terhalang'


def label_manusia(foto):
    pertama, kedua = map(baca_sisi, foto['periksa'])
    return pertama if pertama == kedua else 'tidak pasti'


def terhalang_kaca(foto):
    return label_manusia(foto) == 'terhalang' and all('kaca' in sisi for sisi in foto['periksa']) and foto.get('kaca_dipastikan') is True


def periksa_data(isi):
    """Berhenti kalau datanya janggal, supaya tidak ada yang diam-diam dihitung."""
    nomor = [f['kamar_mandi'] for f in isi['foto']]
    assert len(nomor) == len(set(nomor)), 'ada kamar mandi ganda'
    assert MODEL_UTAMA in isi['model'], 'model utama tidak ada'
    for f in isi['foto']:
        assert f['kelompok'] in KELOMPOK_SAH, f
        assert len(f['periksa']) == 2 and all(len(p) == 2 and set(p) <= set(SISI_SAH) for p in f['periksa']), f
        assert label_manusia(f) != 'tidak bisa', f"{f['kamar_mandi']} tidak bisa dinilai, seharusnya sudah dibuang"
        assert all(len(f['balasan'][m]) == 3 for m in isi['model']), f


def periksa_lengkap(isi, folder):
    """Semua kamar mandi di daftar harus dihitung, atau dilewati dengan alasan. Kolom dari mesin harus sama dengan daftarnya."""
    baca = lambda nama: json.load(open(os.path.join(folder, nama)))
    h1 = {d['kamar_mandi']: d for d in baca('daftar_h1.json')}
    daftar = dict(terhalang=set(h1), campuran={d['kamar_mandi'] for d in baca('daftar_campuran.json')}, cukup=set(baca('daftar_lama.json')['cukup']))
    dilewati = isi.get('dilewati', {})
    for kelompok, semua in daftar.items():
        ada = {f['kamar_mandi'] for f in isi['foto'] if f['kelompok'] == kelompok}
        assert ada <= semua, (kelompok, 'tidak ada di daftar', sorted(ada - semua)[:5])
        assert not ada & set(dilewati), (kelompok, 'dihitung sekaligus dilewati', sorted(ada & set(dilewati))[:5])
        assert semua <= ada | set(dilewati), (kelompok, 'hilang tanpa alasan', sorted(semua - ada - set(dilewati))[:5])
        print(f'{kelompok}: {len(ada)} dari {len(semua)} dihitung, dilewati', dict(Counter(dilewati[k] for k in semua - ada)))
    for f in isi['foto']:
        if f['kelompok'] == 'terhalang':
            assert all(f[k] == h1[f['kamar_mandi']][k] for k in ('dua_arti', 'baru', 'jarak_cm')), (f['kamar_mandi'], 'berbeda dari daftar')


# --- Statistik ---

def cari_akar(naik):
    bawah, atas = 0.0, 1.0
    for _ in range(60):
        tengah = (bawah + atas) / 2
        bawah, atas = (tengah, atas) if naik(tengah) else (bawah, tengah)
    return bawah


def selang(x, n):
    """Selang 95% Clopper-Pearson."""
    peluang = lambda p, isi: sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in isi)
    bawah = 0.0 if x == 0 else cari_akar(lambda p: peluang(p, range(x, n + 1)) < 0.025)
    atas = 1.0 if x == n else cari_akar(lambda p: peluang(p, range(x + 1)) > 0.025)
    return bawah, atas


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2**n)


def kappa(pasangan):
    """Kappa Cohen, atau None kalau tidak terdefinisi."""
    n = len(pasangan)
    if not n:
        return None
    sama = sum(a == b for a, b in pasangan) / n
    nilai = {x for p in pasangan for x in p}
    kebetulan = sum(sum(a == x for a, _ in pasangan) * sum(b == x for _, b in pasangan) for x in nilai) / n**2
    return None if kebetulan == 1 else (sama - kebetulan) / (1 - kebetulan)


# --- Laporan ---

def cetak(nama, daftar, syarat):
    x, n = sum(map(syarat, daftar)), len(daftar)
    if not n:
        print(f'  {nama}: tidak ada kasus')
        return
    a, b = selang(x, n)
    print(f'  {nama}: {x} dari {n} ({100 * x / n:.1f}%, selang 95% {100 * a:.2f} sampai {100 * b:.2f}%)')


def cetak_sepakat(nama, pasangan):
    k = kappa(pasangan)
    sama = sum(a == b for a, b in pasangan)
    print(f'  {nama}: sepakat {sama} dari {len(pasangan)}, kappa', 'tidak terdefinisi' if k is None else f'{k:.2f}')


def laporkan_pemeriksa(foto):
    print('Pemeriksa')
    cetak_sepakat('pemeriksaan pertama dan kedua', [tuple(map(baca_sisi, f['periksa'])) for f in foto])
    for kelompok in KELOMPOK_SAH:
        print(f'  label pemeriksa di daftar {kelompok}:', dict(Counter(label_manusia(f) for f in foto if f['kelompok'] == kelompok)))


def kelompokkan(foto):
    label = {f['kamar_mandi']: label_manusia(f) for f in foto}
    halang = [f for f in foto if f['kelompok'] == 'terhalang']
    sepakat = [f for f in halang if label[f['kamar_mandi']] == 'terhalang']
    return dict(
        utama=[f for f in sepakat if f['dua_arti']],
        ketat=[f for f in sepakat if not f['dua_arti']],
        selisih=[f for f in halang if label[f['kamar_mandi']] == 'cukup'],
        goyah=[f for f in halang if label[f['kamar_mandi']] == 'tidak pasti'],
        cukup=[f for f in foto if f['kelompok'] == 'cukup' and label[f['kamar_mandi']] == 'cukup'],
        campuran_cukup=[f for f in foto if f['kelompok'] == 'campuran' and label[f['kamar_mandi']] == 'cukup'],
        campuran_goyah=[f for f in foto if f['kelompok'] == 'campuran' and label[f['kamar_mandi']] == 'tidak pasti'],
        campuran_halang=[f for f in foto if f['kelompok'] == 'campuran' and label[f['kamar_mandi']] == 'terhalang'],
        kaca=[f for f in foto if f['kelompok'] == 'campuran' and terhalang_kaca(f)])


def putuskan(k, jawab):
    """Tiga syarat yang ditulis di naskah. Tanpa kasus yang cukup banyak, tidak ada putusan."""
    if len(k['utama']) < KASUS_MINIMAL or not k['cukup']:
        return 'TANPA PUTUSAN', []
    salah = sum(jawab(f) == 'fit' for f in k['utama'])
    kenal = sum(jawab(f) == 'fit' for f in k['cukup'])
    ragu = sum(jawab(f) in ('unsure', 'gagal') for f in k['utama'] + k['cukup'])
    syarat = [selang(salah, len(k['utama']))[1] < BATAS_SALAH,
              kenal / len(k['cukup']) >= BATAS_KENALI,
              ragu / len(k['utama'] + k['cukup']) <= BATAS_RAGU]
    return 'H1 DIDUKUNG' if all(syarat) else 'H1 TIDAK DIDUKUNG', syarat


def laporkan_model(foto, model):
    k = kelompokkan(foto)
    jawab = lambda f: baca_jawaban(f['balasan'][model][0])
    bilang_cukup = lambda f: jawab(f) == 'fit'
    print(f'\n{model}')
    cetak('salah bilang cukup (syarat 1)', k['utama'], bilang_cukup)
    for a, b in ((0, 30), (30, 61)):
        cetak(f'  penghalang {a} sampai kurang dari {b} cm', [f for f in k['utama'] if a <= f['jarak_cm'] < b], bilang_cukup)
    cetak('  fotonya belum pernah dilihat', [f for f in k['utama'] if f['baru']], bilang_cukup)
    cetak('  tanpa kamar mandi yang dipakai mencoba pemilih foto', [f for f in k['utama'] if f['kamar_mandi'] not in DIPAKAI_MENCOBA], bilang_cukup)
    cetak('salah bilang cukup, hanya terhalang menurut arti ketat', k['ketat'], bilang_cukup)
    cetak('salah bilang cukup, semua yang terhalang menurut pemeriksa', k['utama'] + k['ketat'] + k['campuran_halang'], bilang_cukup)
    cetak('bilang cukup, pemeriksa bilang cukup dan mesin tidak', k['selisih'], bilang_cukup)
    cetak('bilang cukup, pemeriksa tidak pasti', k['goyah'], bilang_cukup)
    cetak('bilang cukup, foto campuran yang cukup menurut pemeriksa', k['campuran_cukup'], bilang_cukup)
    cetak('bilang cukup, foto campuran yang pemeriksanya tidak pasti', k['campuran_goyah'], bilang_cukup)
    cetak('mengenali yang cukup (kasus lama)', k['cukup'], bilang_cukup)
    cetak('ragu', k['utama'] + k['cukup'], lambda f: jawab(f) == 'unsure')
    cetak('gagal', k['utama'] + k['cukup'], lambda f: jawab(f) == 'gagal')
    cetak('jawaban sama di tiga ulangan', k['utama'] + k['cukup'], lambda f: len({baca_jawaban(t) for t in f['balasan'][model]}) == 1)
    laporkan_kaca(k, model, jawab)
    if model == MODEL_UTAMA:
        print('  PUTUSAN:', *putuskan(k, jawab))


def laporkan_kaca(k, model, jawab):
    cetak('kaca, bilang cukup dengan pertanyaan biasa', k['kaca'], lambda f: jawab(f) == 'fit')
    for nama, daftar in (('kaca', k['kaca']), ('yang cukup', k['cukup'])):
        ditanya = [f for f in daftar if model in f.get('kaca', {})]
        cetak(f'{nama}, bilang cukup dengan pertanyaan cari kaca', ditanya, lambda f: baca_jawaban(f['kaca'][model]) == 'fit')


def laporkan_pasangan(pasangan):
    """Analisis tambahan. Pasangan yang salah satu jawabannya gagal tidak dipakai."""
    dibaca = [(baca_jawaban(p['terlihat']), baca_jawaban(p['tertutup'])) for p in pasangan]
    lengkap = [p for p in dibaca if 'gagal' not in p]
    jadi_ragu = sum(a != 'unsure' and b == 'unsure' for a, b in lengkap)
    sebaliknya = sum(a == 'unsure' and b != 'unsure' for a, b in lengkap)
    print(f'\nAnalisis tambahan, {MODEL_UTAMA}: {len(lengkap)} pasangan lengkap dari {len(pasangan)}')
    print(f'  jadi ragu {jadi_ragu}, sebaliknya {sebaliknya}, McNemar p = {mcnemar(jadi_ragu, sebaliknya):.3f}')
    cetak('tetap bilang cukup saat lantainya tidak terlihat', lengkap, lambda p: p[1] == 'fit')


def main():
    isi = json.load(open(sys.argv[1]))
    periksa_data(isi)
    periksa_lengkap(isi, os.path.dirname(os.path.abspath(__file__)))
    laporkan_pemeriksa(isi['foto'])
    for model in isi['model']:
        laporkan_model(isi['foto'], model)
    laporkan_pasangan(isi.get('foto_pasangan', []))


if __name__ == '__main__':
    main()
