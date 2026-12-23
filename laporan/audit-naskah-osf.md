# Audit naskah OSF

Ini ringkasan audit atas naskah pendaftaran penelitian utama. Naskah itu tidak jadi didaftarkan di OSF. Isinya, setelah diperbaiki, menjadi `penelitian-utama/ATURAN.md`.

Putusan: boleh didaftarkan setelah perbaikan. Ada 2 temuan FATAL, 11 SERIUS, dan 9 MINOR. Dilakukan sesi AI terpisah pada 23 Desember 2026. Temuan yang paling penting kucek ulang sendiri, dan semuanya benar. Sesudah diperbaiki, auditornya mengecek lagi: tidak ada FATAL yang tersisa, dan ada lima temuan baru.

## FATAL

- Kesimpulan "belum aman untuk penghalang yang tidak terbaca pemindai" tidak mungkin diuji, karena semua kamar mandi di daftar sudah terhalang menurut pemindai. Kesimpulan itu dihapus, dan naskah sekarang menulis bahwa kaca tidak diuji di hitungan utama.
- Pertanyaan soal foto yang tidak memperlihatkan lantai ditulis seolah baru, padahal ke-31 kamar mandinya sudah pernah dinilai AI. Sekarang statusnya uji ulang, bukan hipotesis.

## SERIUS yang memang salah

- Skrip hitung menganggap jawaban yang tidak dikenalnya sebagai benar. Kalau AI menjawab "FIT" di 91 foto yang terhalang, skrip lama menyatakannya lolos. Skripnya ditulis ulang dan diuji dengan berbagai jawaban dan data buatan.
- Pemeriksa sebenarnya tahu jawaban mesin, karena semua fotonya terhalang. Sekarang fotonya dicampur dengan 96 kamar mandi lain.
- "Belum pernah dilihat siapa pun" keliru untuk 28 kamar mandi, karena denahnya pernah dilihat. Kalimatnya dibetulkan.
- Syarat "mengenali yang cukup" memakai 16 kasus lama yang hasilnya sudah diketahui. Sekarang itu ditulis terang.
- Beberapa hitungan yang dijanjikan naskah tidak ada di skrip. Sekarang ada.
- Studi kaca memakai 5 kamar mandi yang sudah diketahui berkaca. Sekarang ditandai di hasil.

## SERIUS yang belum ditentukan

- Sisi kloset mana yang harus terlihat. Sekarang keduanya, dan skrip pemilih fotonya ditulis ulang. Pada 21 kamar mandi percobaan, 17 mendapat foto dan sekitar 13 jelas memperlihatkan kedua sisi.
- Cara membuang foto, pengaturan AI, tenggat, dan apa yang terjadi kalau model ditarik. Semuanya sekarang tertulis.

## Lima temuan dari pengecekan ulang

- Aku menulis bahwa pemilih foto dicoba bukan pada daftar H1. Itu salah: 9 dari 21 kamar mandinya ada di sana. AI belum pernah ditanya soal kesembilannya. Naskah sekarang menyebut nomornya dan melaporkan hasil tanpa mereka.
- Skrip hitung diam saja kalau ada kamar mandi yang hilang. Sekarang ia berhenti.
- Kappa antara pemeriksa dan mesin menyesatkan, karena mesin tidak punya jawaban pasti untuk 92 dari 96 foto campuran. Sekarang tidak dihitung.
- Arti "terlihat" di naskah berbeda dari yang dijalankan skrip. Kalimatnya disamakan.
- Label 16 kamar mandi yang cukup berasal dari pemeriksaan yang terburu-buru. Sekarang fotonya diperiksa ulang dua kali.

Perbaikan atas lima temuan ini kuuji sendiri dan belum diaudit lagi.

## Yang tetap bisa diserang

- Dari 173 kamar mandi, 151 penghalangnya kurang dari 30 cm dari kloset. Jadi kebanyakan mudah, dan naskah mengakuinya.
- Pemeriksanya cuma satu orang dan ikut menyusun daftarnya.
- Di uji 5, 50 foto diperiksa kurang dari 3 menit. Sekarang waktu tiap jawaban dicatat dan dilaporkan.
