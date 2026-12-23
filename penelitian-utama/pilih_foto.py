"""Pilih foto dari video ARKitScenes untuk tiap kamar mandi. Dibekukan sebelum foto dipilih.

pakai: python3 pilih_foto.py daftar.json kotak_kloset.json folder_hasil
daftar.json       : [{"kamar_mandi": "t123", "rekaman": {"41...": 1, ...}}, ...], 1 atau -1 = sisi yang lebih lega menurut ukur.py
kotak_kloset.json : {"41...": [[x, y, z, putaran, panjang, lebar, tinggi]], ...} dari anotasi ARKitScenes
hasil             : folder_hasil/pilihan.jsonl dan paling banyak empat foto per kamar mandi (urutan 0 sampai 3)
Kamar mandi yang galat atau fotonya tidak tersimpan harus dijalankan lagi sampai bersih.
"""
import http.client
import io
import json
import math
import os
import subprocess
import sys
import time
import urllib.request
import zipfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np

SUMBER = 'https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw'
LEBAR, BELAKANG, DEPAN = 0.60, 0.40, 0.30       # kotak di samping kloset, meter
GERAK_MAKS, DEKAT, JAUH = 0.40, 0.9, 3.2        # gerak kamera, jarak kamera ke kloset
KLOSET_MIN, LEGA_MIN, LAIN_MIN = 0.50, 0.50, 0.33   # bagian yang harus terlihat
JEDA, CADANGAN, REKAMAN_MAKS = 2.0, 3, 3        # detik antarfoto, foto pengganti, rekaman per kamar mandi
KELONGGARAN = 0.30                              # penutup sampai 30 cm dari kotak masih dianggap bagian penghalang
UKURAN_FOTO, SEL = (640, 480), 10
ULANG_UNDUH = 4
JARAK_TITIK, LEBAR_MAKS = 0.04, 4                # jarak antartitik model 3D dalam meter, pelebaran dalam sel


def ambil(url):
    """Unduh satu berkas. Unduhan yang putus di tengah diulang."""
    for sisa in range(ULANG_UNDUH, -1, -1):
        try:
            return urllib.request.urlopen(url, timeout=60).read()
        except (OSError, http.client.HTTPException):
            if not sisa:
                raise
            time.sleep(2)


def putaran(w):
    """Vektor putaran menjadi matriks (Rodrigues)."""
    sudut = np.linalg.norm(w)
    if sudut < 1e-12:
        return np.eye(3)
    x, y, z = w / sudut
    k = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + math.sin(sudut) * k + (1 - math.cos(sudut)) * k @ k


def baca_titik(isi):
    """Titik x, y, z dari berkas PLY biner ARKitScenes."""
    batas = isi.index(b'end_header\n') + 11
    kepala = isi[:batas].decode().split('\n')
    n = next(int(b.split()[-1]) for b in kepala if b.startswith('element vertex'))
    ukuran = {'float': '<f4', 'uchar': 'u1'}
    kolom, di_titik = [], False
    for b in kepala:
        if b.startswith('element'):
            di_titik = b.startswith('element vertex')
        elif b.startswith('property') and di_titik:
            _, jenis, nama = b.split()
            kolom.append((nama, ukuran[jenis]))
    t = np.frombuffer(isi, np.dtype(kolom), n, batas)
    return np.c_[t['x'], t['y'], t['z']].astype(float)


class Kloset:
    """Sumbu kloset: maju (ke ujung depan), samping, dan tinggi dari lantai."""

    def __init__(self, titik, kotak):
        x, y, z, a, sx, sy, self.tinggi = kotak
        satu, dua = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        maju, self.samping, self.panjang, self.lebar = (satu, dua, sx, sy) if sx >= sy else (dua, satu, sy, sx)
        self.pusat, self.lantai = np.array([x, y]), z - self.tinggi / 2
        self.maju = maju * self._arah(titik, maju)

    def _arah(self, titik, maju):
        """Ujung depan adalah ujung yang paling sedikit bendanya."""
        d = titik[:, :2] - self.pusat
        m, n, h = d @ maju, d @ self.samping, titik[:, 2] - self.lantai
        dekat = (h > .1) & (h < 1) & (abs(n) < self.lebar / 2 * .9)
        isi = [(dekat & (abs(s * m - self.panjang / 2) < .12)).sum() for s in (1, -1)]
        return 1 if isi[0] < isi[1] else -1

    def ke_dunia(self, m, n, h):
        return np.append(self.pusat + self.maju * m + self.samping * n, self.lantai + h)

    def ke_kloset(self, titik):
        d = titik[:, :2] - self.pusat
        return np.c_[d @ self.maju, d @ self.samping]

    def rentang(self):
        return self.panjang / 2 - BELAKANG, self.panjang / 2 + DEPAN

    def contoh_badan(self):
        return [self.ke_dunia(m * self.panjang / 2, s * self.lebar * .4, self.tinggi * .5) for m in (-.4, .2, .85) for s in (-1, 1)]

    def contoh_sisi(self, sisi):
        awal, akhir = self.rentang()
        return [self.ke_dunia(m, sisi * (self.lebar / 2 + d), 0) for m in np.linspace(awal, akhir, 4) for d in (.05, LEBAR / 2, LEBAR - .02)]

    def pojok_sisi(self, sisi):
        awal, akhir = self.rentang()
        dalam, luar = sisi * self.lebar / 2, sisi * (self.lebar / 2 + LEBAR)
        return [self.ke_dunia(m, n, 0) for m, n in ((awal, dalam), (akhir, dalam), (akhir, luar), (awal, luar))]

    def di_dekat_sisi(self, titik, sisi):
        """Benar kalau titik berada di kotak samping, di kloset, atau di dekatnya."""
        m, n = self.ke_kloset(titik).T
        awal, akhir = self.rentang()
        return (m > awal - KELONGGARAN) & (m < akhir + KELONGGARAN) & (sisi * n > -self.lebar / 2 - KELONGGARAN) & (sisi * n < self.lebar / 2 + LEBAR + KELONGGARAN)


class Rekaman:
    def __init__(self, bagian, nomor, kotak, sisi_lega):
        self.alamat, self.nomor, self.sisi_lega = f'{SUMBER}/{bagian}/{nomor}', nomor, sisi_lega
        self.lintasan = np.loadtxt(io.BytesIO(ambil(f'{self.alamat}/lowres_wide.traj')))
        self._baca_kamera()
        self.titik = baca_titik(ambil(f'{self.alamat}/{nomor}_3dod_mesh.ply'))
        self.kloset = Kloset(self.titik, kotak)

    def _baca_kamera(self):
        arsip = zipfile.ZipFile(io.BytesIO(ambil(f'{self.alamat}/vga_wide_intrinsics.zip')))
        nama = [n for n in arsip.namelist() if n.endswith('.pincam')]
        self.mulai = min(float(n.rsplit('_', 1)[1][:-7]) for n in nama)
        angka = [float(x) for x in arsip.read(nama[len(nama) // 2]).split()]
        self.fokus, self.cx, self.cy = angka[2], angka[4], angka[5]

    def proyeksi(self, titik, pose):
        c = np.asarray(titik) @ putaran(pose[1:4]).T + pose[4:7]
        z = np.where(c[:, 2] > .05, c[:, 2], np.nan)
        return self.fokus * c[:, 0] / z + self.cx, self.fokus * c[:, 1] / z + self.cy, z

    def gerak(self, i):
        a, b = self.lintasan[i - 2], self.lintasan[i + 2]
        tempat = lambda p: -putaran(p[1:4]).T @ p[4:7]
        return float(np.linalg.norm(b[1:4] - a[1:4]) + np.linalg.norm(tempat(b) - tempat(a)))


def di_dalam(u, v, tepi=12):
    with np.errstate(invalid='ignore'):
        return (u > tepi) & (u < UKURAN_FOTO[0] - tepi) & (v > tepi) & (v < UKURAN_FOTO[1] - tepi)


def titik_terdepan(rekaman, pose):
    """Untuk tiap sel foto, nomor titik 3D yang paling dekat ke kamera.

    Titik di dekat kamera dilebarkan ke sel sekitarnya. Kalau tidak, kusen dan pintu yang dekat tampak berlubang.
    """
    u, v, z = rekaman.proyeksi(rekaman.titik, pose)
    ada = np.flatnonzero(di_dalam(u, v, 0))
    ada = ada[np.argsort(-z[ada])]
    baris, kolom = (v[ada] // SEL).astype(int), (u[ada] // SEL).astype(int)
    lebar = np.minimum(np.round(JARAK_TITIK * rekaman.fokus / z[ada] / SEL / 2), LEBAR_MAKS).astype(int)
    tinggi_peta, lebar_peta = UKURAN_FOTO[1] // SEL, UKURAN_FOTO[0] // SEL
    peta, terdekat = np.full((tinggi_peta, lebar_peta), -1), np.full((tinggi_peta, lebar_peta), np.inf)
    for geser_b in range(-LEBAR_MAKS, LEBAR_MAKS + 1):
        for geser_k in range(-LEBAR_MAKS, LEBAR_MAKS + 1):
            b, k = baris + geser_b, kolom + geser_k
            pakai = (lebar >= max(abs(geser_b), abs(geser_k))) & (b >= 0) & (b < tinggi_peta) & (k >= 0) & (k < lebar_peta)
            lapis = np.full_like(peta, -1)
            lapis[b[pakai], k[pakai]] = ada[pakai]
            jarak = np.where(lapis >= 0, z[lapis], np.inf)
            lebih_dekat = jarak < terdekat
            peta[lebih_dekat], terdekat[lebih_dekat] = lapis[lebih_dekat], jarak[lebih_dekat]
    return peta, z


def ukur_terlihat(rekaman, pose):
    """Bagian kloset, sisi yang lebih lega, dan sisi satunya yang terlihat di foto (0 sampai 1).

    Sisi dianggap terlihat kalau masuk foto dan tidak tertutup benda dari luar kotak.
    Benda di dalam kotak adalah penghalang yang dicari, jadi tidak menggugurkan foto.
    """
    peta, kedalaman = titik_terdepan(rekaman, pose)

    def penutup(contoh):
        u, v, z = rekaman.proyeksi(contoh, pose)
        masuk = di_dalam(u, v)
        nomor = np.array([peta[int(b) // SEL, int(a) // SEL] if m else -1 for a, b, m in zip(u, v, masuk)])
        tertutup = np.array([n >= 0 and kedalaman[n] < c - .18 for n, c in zip(nomor, z)])
        return masuk, tertutup, nomor

    masuk, tertutup, _ = penutup(rekaman.kloset.contoh_badan())
    hasil = dict(kloset=float((masuk & ~tertutup).mean()))
    for nama, sisi in (('lega', rekaman.sisi_lega), ('lain', -rekaman.sisi_lega)):
        masuk, tertutup, nomor = penutup(rekaman.kloset.contoh_sisi(sisi))
        dari_luar = tertutup & ~rekaman.kloset.di_dekat_sisi(rekaman.titik[nomor], sisi)
        hasil[nama] = float((masuk & ~dari_luar).mean())
    return hasil


def layak(h):
    return h['kloset'] >= KLOSET_MIN and h['lega'] >= LEGA_MIN and h['lain'] >= LAIN_MIN


def nilai(h):
    return h['kloset'] + 1.6 * h['lega'] + .8 * h['lain'] - .6 * h['gerak'] - .2 * abs(h['jarak'] - 1.9)


def bingkai_kasar(rekaman, banyak=120):
    """Bingkai yang jaraknya pas dan kameranya tenang, diambil merata sepanjang video."""
    lolos = []
    for i in range(3, len(rekaman.lintasan) - 3):
        pose = rekaman.lintasan[i]
        u, v, z = rekaman.proyeksi(rekaman.kloset.contoh_badan(), pose)
        if di_dalam(u, v).mean() < KLOSET_MIN or not DEKAT < np.nanmean(z) < JAUH:
            continue
        gerak = rekaman.gerak(i)
        if gerak <= GERAK_MAKS:
            lolos.append((i, gerak, float(np.nanmean(z))))
    return lolos[::max(1, len(lolos) // banyak)]


def nilai_rekaman(rekaman):
    hasil = []
    for i, gerak, jarak in bingkai_kasar(rekaman):
        h = dict(ukur_terlihat(rekaman, rekaman.lintasan[i]), gerak=gerak, jarak=jarak, rekaman=rekaman.nomor, detik=float(rekaman.lintasan[i][0]), baris=i)
        hasil.append(dict(h, nilai=nilai(h)))
    return hasil


def pilih(semua):
    """Nilai tertinggi lebih dulu. Penggantinya berjarak minimal dua detik dari yang sudah dipilih."""
    terpilih = []
    for h in sorted(filter(layak, semua), key=lambda h: -h['nilai']):
        if all(h['rekaman'] != p['rekaman'] or abs(h['detik'] - p['detik']) >= JEDA for p in terpilih):
            terpilih.append(h)
        if len(terpilih) > CADANGAN:
            break
    return terpilih


def simpan_foto(rekaman, h, berkas):
    perintah = ['timeout', '40', 'ffmpeg', '-loglevel', 'error', '-y', '-noautorotate']
    if os.environ.get('SSL_CERT_FILE'):
        perintah += ['-ca_file', os.environ['SSL_CERT_FILE']]
    perintah += ['-ss', f"{h['detik'] - rekaman.mulai:.3f}", '-i', f'{rekaman.alamat}/{rekaman.nomor}.mov', '-frames:v', '1', '-q:v', '3', berkas]
    for _ in range(ULANG_UNDUH):
        subprocess.run(perintah, env=dict(os.environ, http_proxy=os.environ.get('HTTPS_PROXY', '')))
        if os.path.exists(berkas) and os.path.getsize(berkas) > 20000:
            return True
    return False


def garis_kotak(rekaman, pose):
    """Pojok kotak di foto (0 sampai 1) untuk lembar periksa, dan berapa kali 90 derajat foto harus ditegakkan."""
    kotak = {}
    for sisi in (1, -1):
        u, v, _ = rekaman.proyeksi(rekaman.kloset.pojok_sisi(sisi), pose)
        kotak[f'{sisi:+d}'] = [[None if np.isnan(a) else round(a / UKURAN_FOTO[0], 4), None if np.isnan(b) else round(b / UKURAN_FOTO[1], 4)] for a, b in zip(u, v)]
    atas = putaran(pose[1:4]) @ np.array([0, 0, 1.])
    return kotak, int(round(math.degrees(math.atan2(atas[0], -atas[1])) / 90)) % 4


def kerjakan(tugas):
    butir, kotak_kloset, folder = tugas
    bagian = 'Training' if butir['kamar_mandi'][0] == 't' else 'Validation'
    rekaman, semua, galat = {}, [], []
    for nomor, sisi_lega in list(butir['rekaman'].items())[:REKAMAN_MAKS]:
        try:
            rekaman[nomor] = Rekaman(bagian, nomor, kotak_kloset[nomor][0], sisi_lega)
            semua += nilai_rekaman(rekaman[nomor])
        except Exception as e:
            galat.append(f'{nomor}: {e!r}'[:120])
    pilihan = pilih(semua)
    for urutan, h in enumerate(pilihan):
        r = rekaman[h['rekaman']]
        h['berkas'] = f"{butir['kamar_mandi']}_{urutan}.jpg"
        h['tersimpan'] = simpan_foto(r, h, os.path.join(folder, h['berkas']))
        h['kotak'], h['putar'] = garis_kotak(r, r.lintasan[h['baris']])
    return dict(kamar_mandi=butir['kamar_mandi'], diperiksa=len(semua), pilihan=pilihan, galat=galat)


def main():
    daftar, kotak_kloset, folder = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
    os.makedirs(folder, exist_ok=True)
    tugas = [(b, {r: kotak_kloset[r] for r in b['rekaman']}, folder) for b in daftar]
    with ProcessPoolExecutor(4) as kolam, open(os.path.join(folder, 'pilihan.jsonl'), 'w') as keluar:
        for hasil in kolam.map(kerjakan, tugas):
            keluar.write(json.dumps(hasil) + '\n')
            keluar.flush()
            bersih = not hasil['galat'] and all(h['tersimpan'] for h in hasil['pilihan'])
            print(hasil['kamar_mandi'], hasil['diperiksa'], len(hasil['pilihan']), 'bersih' if bersih else 'ULANGI', *hasil['galat'], flush=True)


if __name__ == '__main__':
    main()
