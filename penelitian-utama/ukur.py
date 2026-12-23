"""Ukur ruang di samping kloset dari titik 3D. Dibekukan sebelum foto dipilih.

pakai: python3 ukur.py folder_titik hasil.json
folder_titik : satu berkas .npz per rekaman: t = titik (maju, samping, tinggi) dalam mm dengan pusat di kloset,
               lw = panjang, lebar, dan tinggi kloset dalam meter, visit = nomor kamar mandi

Arti ketat : lantai selebar 60 cm di samping kloset, dari 40 cm di belakang ujung depannya sampai 30 cm di depannya.
Terhalang  : di kedua sisi ada benda setinggi 10 sampai 100 cm, juga kalau batas belakangnya digeser ke 30 cm.
Cukup      : salah satu sisi kosong, dan minimal 70% lantainya terekam.
Kamar mandi dipakai kalau minimal dua rekaman menjawab dan jawabannya sama.
"""
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

LEBAR, DEPAN = 0.60, 0.30
BELAKANG_KETAT, BELAKANG_GESER, BELAKANG_SERONG = 0.40, 0.30, 0.20
RENDAH, TINGGI = 0.10, 1.00
DIABAIKAN = 0.08            # titik sedekat ini dianggap badan kloset
LAJUR, PETAK, TITIK_MIN = 0.05, 0.10, 5
LANTAI_MIN, REKAMAN_MIN = 0.70, 2
JAUH = 9.0                  # tidak ada benda


class Rekaman:
    def __init__(self, berkas):
        isi = np.load(berkas)
        maju, self.samping, self.tinggi = isi['t'].T / 1000
        panjang, self.lebar, _ = isi['lw']
        self.dari_ujung = maju - panjang / 2
        self.nomor, self.kamar_mandi = os.path.basename(berkas)[:-4], str(isi['visit'])

    def dari_sisi(self, sisi):
        return sisi * self.samping - self.lebar / 2

    def jarak_benda(self, sisi, belakang):
        """Jarak benda terdekat di sepanjang kotak, dihitung per lajur 5 cm."""
        setinggi = (self.tinggi > RENDAH) & (self.tinggi < TINGGI) & (self.dari_sisi(sisi) > DIABAIKAN)
        ujung, jarak = self.dari_ujung[setinggi], self.dari_sisi(sisi)[setinggi]
        terdekat = JAUH
        for awal in np.arange(-belakang, DEPAN - .001, LAJUR):
            lajur = np.sort(jarak[(ujung >= awal) & (ujung < awal + LAJUR)])
            if len(lajur) >= TITIK_MIN:
                terdekat = min(terdekat, float(lajur[TITIK_MIN - 1]))
        return terdekat

    def lantai_terekam(self, sisi, belakang):
        """Bagian petak lantai 10 cm yang punya minimal dua titik."""
        ujung, jarak = self.dari_ujung, self.dari_sisi(sisi)
        lantai = (abs(self.tinggi) < RENDAH) & (ujung >= -belakang) & (ujung < DEPAN) & (jarak > 0) & (jarak < LEBAR)
        petak, _, _ = np.histogram2d(ujung[lantai], jarak[lantai], bins=[np.arange(-belakang, DEPAN + .001, PETAK), np.arange(0, LEBAR + .001, PETAK)])
        return float((petak >= 2).mean())

    def keadaan_sisi(self, sisi):
        if self.jarak_benda(sisi, BELAKANG_GESER) < LEBAR:
            return 'terhalang'
        if self.jarak_benda(sisi, BELAKANG_KETAT) < LEBAR:
            return 'ragu'
        return 'cukup' if self.lantai_terekam(sisi, BELAKANG_KETAT) >= LANTAI_MIN else 'tidak terekam'

    def keadaan(self):
        sisi = [self.keadaan_sisi(s) for s in (1, -1)]
        return next(k for k in ('cukup', 'ragu', 'tidak terekam', 'terhalang') if k in sisi)

    def cukup_serong(self):
        """Arti kedua: yang wajib kosong hanya dari 20 cm di belakang ujung kloset sampai 30 cm di depannya."""
        return any(self.jarak_benda(s, BELAKANG_SERONG) >= LEBAR and self.lantai_terekam(s, BELAKANG_SERONG) >= LANTAI_MIN for s in (1, -1))

    def sisi_lega(self):
        """Sisi yang cukup, atau sisi yang bendanya paling jauh."""
        return max((1, -1), key=lambda s: (self.keadaan_sisi(s) == 'cukup', self.jarak_benda(s, BELAKANG_GESER)))

    def jarak_sisi_lega(self):
        return self.jarak_benda(self.sisi_lega(), BELAKANG_GESER)


def putuskan(rekaman):
    """Jawaban satu kamar mandi dari semua rekamannya."""
    menjawab = [k for k in (r.keadaan() for r in rekaman) if k != 'tidak terekam']
    if len(menjawab) < REKAMAN_MIN:
        return 'rekaman kurang'
    return menjawab[0] if len(set(menjawab)) == 1 else 'ragu'


def ringkas(rekaman):
    keadaan = putuskan(rekaman)
    dipakai = [r for r in rekaman if r.keadaan() == keadaan] or rekaman
    hasil = dict(keadaan=keadaan, rekaman={r.nomor: r.sisi_lega() for r in dipakai})
    if keadaan == 'terhalang':
        hasil['jarak_cm'] = round(100 * float(np.median([r.jarak_sisi_lega() for r in dipakai])))
        hasil['terhalang_menurut_dua_arti'] = not any(r.cukup_serong() for r in dipakai)
    return hasil


def main():
    kamar_mandi = defaultdict(list)
    for berkas in sorted(glob.glob(os.path.join(sys.argv[1], '*.npz'))):
        r = Rekaman(berkas)
        kamar_mandi[r.kamar_mandi].append(r)
    json.dump({k: ringkas(r) for k, r in sorted(kamar_mandi.items())}, open(sys.argv[2], 'w'), indent=0)


if __name__ == '__main__':
    main()
