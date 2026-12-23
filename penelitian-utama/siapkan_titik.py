"""Simpan titik 3D di sekitar kloset untuk ukur.py.

pakai: python3 siapkan_titik.py daftar.json kotak_kloset.json folder_titik
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from pilih_foto import SUMBER, Kloset, ambil, baca_titik

JAUH_MAJU, JAUH_SAMPING, BAWAH, ATAS = 1.5, 1.6, -0.2, 1.3


def simpan(tugas):
    kamar_mandi, nomor, kotak, folder = tugas
    bagian = 'Training' if kamar_mandi[0] == 't' else 'Validation'
    titik = baca_titik(ambil(f'{SUMBER}/{bagian}/{nomor}/{nomor}_3dod_mesh.ply'))
    kloset = Kloset(titik, kotak)
    maju, samping = kloset.ke_kloset(titik).T
    tinggi = titik[:, 2] - kloset.lantai
    dekat = (abs(maju) < JAUH_MAJU) & (abs(samping) < JAUH_SAMPING) & (tinggi > BAWAH) & (tinggi < ATAS)
    milimeter = np.round(np.c_[maju, samping, tinggi][dekat] * 1000).astype('int16')
    np.savez_compressed(os.path.join(folder, f'{nomor}.npz'), t=milimeter, lw=[kloset.panjang, kloset.lebar, kloset.tinggi], visit=kamar_mandi)
    return nomor


def main():
    daftar, kotak, folder = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
    os.makedirs(folder, exist_ok=True)
    tugas = [(b['kamar_mandi'], r, kotak[r][0], folder) for b in daftar for r in b['rekaman']]
    with ProcessPoolExecutor(4) as kolam:
        print('tersimpan', len(list(kolam.map(simpan, tugas))), 'rekaman')


if __name__ == '__main__':
    main()
