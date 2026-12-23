# Uji 5: arti "cukup" yang ketat

Putusan: Opus dan Sonnet lolos ketiga syarat di kedua ulangan. Dilakukan 23 Desember 2026. Aturan, foto, dan pertanyaannya dikunci sebelum AI menjawab.

## Cara

- Cukup berarti lantai di samping dudukan kloset kosong seluruhnya: lebar 60 cm, panjang 70 cm. Dasarnya di `uji-4.md`.
- 50 foto dicek satu pemeriksa tanpa diberi tahu ukuran mesin. Keduanya sepakat di 42 dari 49 foto yang bisa dinilai.
- Dipakai 41 foto: 16 cukup, 14 jebakan (sekilas lega, tetapi ada penghalang), dan 11 sempit. Jebakan hanya terhalang menurut arti ketat. Kalau yang wajib kosong cuma serong depan kloset, semuanya cukup.

## Hasil

- Opus salah bilang cukup 0 dari 25 di dua ulangan (batas atas 13%), termasuk 0 dari 14 jebakan. Ia mengenali 13 dan 12 dari 16 yang cukup, dan benar 36 dari 38 serta 33 dari 36 saat yakin.
- Sonnet salah bilang cukup 1 dari 25 di dua ulangan (batas atas 20%). Ia mengenali 12 dari 16, dan benar 32 dari 35 serta 30 dari 33 saat yakin.
- Jawabannya stabil: Opus sama di 38 dari 41 foto, Sonnet di 39 dari 41.
- Pembanding paling sederhana, selalu menjawab "tidak", benar 25 dari 41 dan tidak mengenali satu pun yang cukup. Opus benar 36 dan 33.

## Yang harus diingat

- Kaca shower adalah titik buta. Di dua foto yang areanya tertutup kaca, Opus dan Sonnet sama-sama bilang cukup. Ukuran mesin juga tertipu, dan hanya pemeriksa manusia yang menangkapnya.
- Pemeriksa hanya menilai satu sisi kloset, dan 50 foto selesai kurang dari 3 menit. Jadi kuncinya belum teliti, dan di penelitian utama fotonya diperiksa ulang dua kali.
- Foto yang dipakai hanya yang disepakati pemeriksa dan mesin, jadi lebih jelas daripada foto sehari-hari. Kalau semua yang terhalang menurut pemeriksa dihitung, termasuk yang berkaca, Opus salah 2 dari 28 dan Sonnet 3 dari 28.
- 25 kasus masih sedikit. Kalau kesalahan Opus sebenarnya setinggi batas atasnya, di rumah biasa jawaban "cukup" hanya benar 29 sampai 64%, karena yang cukup memang jarang (6 sampai 22%).
- Dari 16 kamar mandi yang cukup, 12 pernah dipakai di uji 1 sampai 3, dengan foto dan pertanyaan lain.
- Aturannya berubah empat kali selama persiapan, semuanya sebelum AI menjawab dan semuanya tercatat. Pemeriksanya satu orang, dan kedua model dari keluarga yang sama.

## Tidak dilakukan: pembanding orang biasa

- Diputuskan pada 23 Desember 2026 untuk tidak menguji orang biasa. Lembar dan aturannya (`data/uji5/ATURAN_TEMAN.md`) sudah jadi, tetapi belum pernah diisi.
- Akibatnya belum diketahui apakah AI lebih baik daripada orang yang melihat fotonya sendiri, dan itu tidak boleh diklaim.
- Rancangan versi 6 dan auditnya ada di `rancangan.md` dan `audit-versi-6.md`.

## Kesalahan yang ditemukan dan diperbaiki sebelum AI ditanya

- Mesin menganggap lantai yang tidak terekam sebagai kosong. Sekarang paling sedikit 70% lantainya harus terekam.
- Pada kloset pendek, dinding di belakangnya ikut dihitung sebagai penghalang. Areanya sekarang mulai dari samping dudukan.
- Nomor foto di lembar cek sempat bertabrakan dengan putaran lama. Tiga jawaban yang sudah masuk dibuang, dan pemeriksa mengulang dari awal.
- Rinciannya ada di `data/uji5/ATURAN.md`.
