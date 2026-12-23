# Cukupkah ruang di samping kloset?

Penelitian awal: bisakah AI menilai dari satu foto apakah ada cukup tempat bagi pendamping untuk berdiri di samping kloset, dan apakah AI mau mengaku tidak tahu ketika fotonya tidak cukup jelas?

Pertanyaan ini penting bagi penyandang spina bifida dan orang lain yang butuh bantuan di toilet, terutama ketika yang tersedia sebelum datang hanya foto.

> Status: uji awal. Hasilnya belum cukup untuk dipakai mengambil keputusan nyata.

## Hasil sejauh ini

Uji 3, 35 kamar mandi rumah, kunci ukurannya diperiksa manusia:

| | Opus | Sonnet |
|---|---|---|
| Salah bilang "cukup" | 1 dari 39 | 4 dari 39 |
| Benar kalau yakin | 44 dari 47 | 41 dari 47 |
| Galat, nilai tengah | 4 cm | 8 cm |
| Lolos syarat (salah paling banyak 10%) | ya | tidak |

Batas atas 95% untuk kesalahan Opus masih 13%, jadi sampelnya belum cukup besar. Uji 1 tidak lolos, dan uji 2 dibatalkan karena kunci ukurannya terbukti lemah. Keduanya tetap disimpan di sini.

## Isi

- `laporan/`: rancangan penelitian, laporan ketiga uji, audit, dan log bacaan.
- `data/uji1`, `data/uji2`, `data/uji3`: aturan yang dikunci sebelum AI menjawab, kunci ukuran, jawaban AI, dan penilaian manusia.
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

## Mengukur ulang dari data sumber

Model 3D diunduh otomatis dari ARKitScenes, lalu dihapus setelah diukur. Pemilihan foto juga butuh `ffmpeg`.

```bash
mkdir -p data/tmp && python3 skrip/berdiri_semua.py
```

Skrip itu menimpa `data/berdiri_semua.jsonl`.

## Yang perlu diketahui

- Foto tidak disertakan karena isinya rumah orang. Nomor rekaman dan waktunya bisa ditelusuri dari `data/uji3`.
- Data sumbernya [ARKitScenes](https://github.com/apple/ARKitScenes) dari Apple. Periksa lisensinya sebelum dipakai, terutama untuk tujuan komersial.
- Nama versi lengkap model dihapus dari `data/uji3/ATURAN.md`, jadi hash berkas itu tidak lagi cocok dengan `beku.txt` dan `beku_ai3.txt`. Lokasi folder di skrip juga disesuaikan, jadi hash skrip pun berbeda.
- Pemeriksa kuncinya satu orang, dan pembanding orang awam belum ada.
