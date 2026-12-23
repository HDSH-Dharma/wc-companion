# WC Companion: cukupkah ruang di samping kloset?

Arsip penelitian. Mau langsung mencoba dengan fotomu sendiri? Pakai [cek-space-wc](https://github.com/HDSH-Dharma/cek-space-wc).

Penelitian awal: bisakah AI menilai dari satu foto apakah ada cukup tempat bagi pendamping untuk berdiri di samping kloset, dan apakah AI mau mengaku tidak tahu ketika fotonya tidak cukup jelas?

Pertanyaan ini berpotensi relevan bagi penyandang spina bifida dan orang lain yang butuh bantuan di toilet, terutama ketika yang tersedia sebelum datang hanya foto.

> Status: rancangan versi 6 sudah diperbaiki setelah dua audit (`laporan/audit-versi-6.md` dan `laporan/audit-naskah-osf.md`). Audit yang kedua menemukan dua kesalahan fatal di aturan penelitian utamanya, dan auditornya sudah mengecek perbaikannya. Aturan itu dikunci di `penelitian-utama/ATURAN.md` sebelum ada foto yang dipilih. Penelitian utamanya belum dijalankan, jadi jangan dipakai mengambil keputusan nyata.

## Hasil sejauh ini

Uji 5 yang terbaru, 41 foto dengan arti "cukup" yang ketat: seluruh lantai di samping dudukan kloset kosong, 60 x 70 cm. Tiap sel berisi ulangan 1 dan 2.

| | Opus | Sonnet |
|---|---|---|
| Salah bilang "cukup" | 0 dan 0 dari 25 | 1 dan 1 dari 25 |
| Benar kalau yakin | 36 dari 38, 33 dari 36 | 32 dari 35, 30 dari 33 |
| Mengenali yang cukup | 13 dan 12 dari 16 | 12 dan 12 dari 16 |
| Lolos syarat | ya | ya |

Titik butanya kaca shower: di dua foto yang areanya tertutup kaca, kedua model bilang cukup. Kalau semua foto yang terhalang menurut pemeriksa manusia dihitung, termasuk yang berkaca, Opus salah 2 dari 28 dan Sonnet 3 dari 28. Batas atas 95% kesalahan Opus masih 13%. Selengkapnya di `laporan/uji-5.md`.

### Uji sebelumnya

Uji 3, 35 foto dari 34 kamar mandi rumah, kunci ukurannya diperiksa manusia:

| | Opus | Sonnet |
|---|---|---|
| Salah bilang "cukup" | 1 dari 39 | 4 dari 39 |
| Benar kalau yakin | 44 dari 47 | 41 dari 47 |
| Galat, nilai tengah (ukuran dibatasi 100 cm) | 4 cm | 8 cm |
| Lolos syarat (salah paling banyak 10%) | ya | tidak |

Uji 4 menghitung ulang jawaban yang sama dengan kunci yang stabil di semua rekaman dan tanpa ruangan kembar, jadi tersisa 33 ruangan:

| | Opus | Sonnet |
|---|---|---|
| Salah bilang "cukup", ulangan 1 | 0 dari 32 | 2 dari 32 |
| Salah bilang "cukup", ulangan 2 | 0 dari 32 | 3 dari 32 |
| Benar kalau yakin, ulangan 1 | 40 dari 42 | 36 dari 40 |

Cara membacanya dengan hati-hati:

- Batas atas 95% untuk kesalahan Opus masih 13% di uji 3 dan 11% di uji 4, jadi sampelnya belum cukup besar.
- Di uji 3, kunci ukurannya goyah di dekat batas. Pada 26 dari 63 kamar mandi yang ukurannya 45 sampai 75 cm, keputusan "cukup" berubah kalau memakai rekaman lain.
- "Cukup" di sini berarti ada tempat berdiri sepanjang 50 cm. Itu lebih longgar daripada percobaan yang menjadi dasar batasnya. Dengan arti yang ketat, 7 sampai 24% kamar mandi punya 55 cm, dan Opus salah bilang cukup 5 dari 42. Arti ketat itulah yang dipakai mulai uji 5 (alasannya di `laporan/uji-4.md`).
- Satu ruangan terhitung dua kali (`t423956` dan `t423964`). Kalau salah satunya dibuang, Sonnet bisa lolos di ulangan pertama.
- Uji 1 tidak lolos, dan uji 2 dibatalkan karena kunci ukurannya terbukti lemah. Keduanya tetap disimpan di sini.

## Isi

- `penelitian-utama/`: aturan yang dikunci, daftar kamar mandi, pertanyaan ke AI, dan skrip penelitian utama.
- `laporan/`: rancangan penelitian, laporan kelima uji, empat audit, dan log bacaan.
- `data/uji1`, `data/uji2`, `data/uji3`: aturan yang dikunci sebelum AI menjawab, kunci ukuran, jawaban AI, dan penilaian manusia.
- `data/uji4`: ukuran semua rekaman dengan dua arti "cukup", ruangan kembar, dan aturan pembanding orang awam.
- `data/uji5`: aturan, kunci, penilaian manusia, dan jawaban AI dengan arti yang ketat.
- `data/*.jsonl`: ukuran semua kamar mandi di data sumber.
- `skrip/`: pengukuran dari model 3D, pemilihan foto, dan penghitungan skor.
- `lembar-cek/`: halaman yang dipakai manusia untuk memeriksa kunci.

## Menghitung ulang skor

Jalankan dari folder utama repo:

```bash
pip install -r requirements.txt
```

```bash
python3 skrip/skor3.py opus sonnet
```

```bash
python3 skrip/skor4.py
```

```bash
python3 skrip/skor5.py opus sonnet
```

## Mengukur ulang dari data sumber

Model 3D diunduh otomatis dari ARKitScenes, lalu dihapus setelah diukur. Pemilihan foto juga butuh `ffmpeg`.

```bash
mkdir -p data/tmp && python3 skrip/berdiri_semua.py
```

Skrip itu menimpa `data/berdiri_semua.jsonl`. Ukuran uji 4 dibuat dengan `skrip/kunci4.py`, yang menimpa `data/uji4/ukuran.jsonl`. Untuk uji 5, jalankan `skrip/simpan_titik.py`, lalu `skrip/kunci6.py`.

## Yang perlu diketahui

- Foto tidak disertakan karena isinya rumah orang. Nomor rekaman dan waktunya bisa ditelusuri dari `data/uji3`.
- Data sumbernya [ARKitScenes](https://github.com/apple/ARKitScenes) dari Apple. Periksa lisensinya sebelum dipakai, terutama untuk tujuan komersial.
- Nama versi lengkap model dihapus dari `data/uji3/ATURAN.md`, jadi hash berkas itu tidak lagi cocok dengan `beku.txt` dan `beku_ai3.txt`. Lokasi folder di skrip juga disesuaikan, jadi hash skrip pun berbeda.
- Pemeriksa kuncinya satu orang.
- Pembanding orang awam sudah disiapkan (`data/uji5/ATURAN_TEMAN.md`), tetapi diputuskan tidak dijalankan. Jadi belum diketahui apakah AI lebih baik daripada orang yang melihat fotonya sendiri. Kunci lembarnya (`peta_teman.json`) tidak disertakan, sehingga `skrip/skor_teman5.py` dan `skrip/skor_teman.py` tidak bisa dijalankan.
