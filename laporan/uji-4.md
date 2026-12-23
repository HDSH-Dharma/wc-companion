# Uji 4: perbaikan kunci

Menjawab `audit-versi-5.md`. Semua 1.126 rekaman dari 399 kamar mandi diukur ulang dengan dua arti "cukup". Jawaban AI yang dipakai tetap jawaban uji 3, jadi ini hitungan ulang, bukan uji baru.

## Yang sudah beres

- Kunci goyah: kamar mandi hanya dipakai kalau keputusannya sama di semua rekamannya. Yang berubah-ubah ditandai "tidak pasti" dan dilaporkan terpisah.
- Ruangan kembar: 51 pasangan yang mirip dilihat dari atas, dan 5 tampak ruangan yang sama. Yang ada di sampel uji 3 sudah dibuang. Pencarian ini bisa melewatkan sebagian.
- Hasil sesudah dibersihkan, 33 ruangan: Opus salah bilang cukup 0 dari 32 (batas atas 11%), mengenali 20 dari 27 yang cukup, dan benar 40 dari 42 saat yakin.
- Sonnet salah bilang cukup 2 dari 32 di ulangan pertama dan 3 dari 32 di ulangan kedua.

## Arti "cukup" sudah diputuskan: yang ketat

- Arti longgar (potongan 50 cm paling lapang): 26 sampai 39% kamar mandi punya 55 cm.
- Arti ketat (seluruh samping dudukan kloset kosong): 7 sampai 24%. **Koreksi:** versi pertama laporan ini menulis 10%. Itu salah, karena skripnya menganggap lantai yang tidak terekam sebagai kosong, dan dinding di belakang kloset sebagai penghalang.
- Dengan arti ketat yang sudah dibetulkan, Opus salah bilang cukup 5 dari 42, padahal ia ditanya dengan arti longgar. **Koreksi:** angka 17 dari 59 di versi pertama juga salah.
- Dasarnya [laporan Access Board AS](https://www.access-board.gov/research/building/toilet-bathing-facilities-assisted-transfers/) (Sanford, 2001) yang menyarankan minimal 61 cm antara penghalang apa pun dan sisi dudukan kloset, dan [Yamaguchi (2019)](https://doi.org/10.3130/aijt.25.833) yang mencatat daerah kerja penolong di tempat yang sama. Yang pertama saran ahli, bukan hasil percobaan.
- Hasil arti longgar di atas tidak berubah berarti: dengan syarat lantai terekam, Opus 0 dari 33 dan Sonnet 2 dan 3 dari 33.

## Pembanding orang awam

- Ditunda, karena fotonya dipilih dengan arti longgar.
- 28 foto, 56 keputusan: 30 tidak cukup dan 26 cukup. Opus benar 38 dari 56 tanpa salah bilang cukup.
- Ide gugur kalau orang yang di tengah benar 38 atau lebih dan salah bilang cukupnya paling banyak 3 dari 30 (10%, batas yang sama dengan AI).
- Ide lanjut kalau Opus unggul dari rata-rata orang (p<0,05) dan salah bilang cukupnya tidak lebih banyak.
- Jawaban asal dibuang lebih dulu: di bawah 90 detik, kebanyakan "tidak yakin", atau salah di foto yang mudah.
- Selain itu belum jelas, dan orang atau fotonya harus ditambah. Aturan ini dikunci sebelum ada yang mengisi.

## Penyimpangan dari aturan

- `data/uji4/ATURAN.md` menyebut "pasti cukup" hanya kalau kedua arti terpenuhi. Dengan aturan itu cuma 2 keputusan "cukup" yang tersisa di sampel, jadi hasil di atas dilaporkan terpisah untuk tiap arti. Ini diputuskan setelah kuncinya dihitung.
- Aturan pembanding orang awam dibetulkan tiga kali sebelum ada yang mengisi. Semua hash-nya ada di `data/uji4/beku.txt`.
