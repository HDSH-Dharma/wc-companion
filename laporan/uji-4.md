# Uji 4: perbaikan kunci

Menjawab `audit-versi-5.md`. Semua 1.126 rekaman dari 399 kamar mandi diukur ulang dengan dua arti "cukup". Jawaban AI yang dipakai tetap jawaban uji 3, jadi ini hitungan ulang, bukan uji baru.

## Yang sudah beres

- Kunci goyah: kamar mandi hanya dipakai kalau keputusannya sama di semua rekamannya. Yang berubah-ubah ditandai "tidak pasti" dan dilaporkan terpisah.
- Ruangan kembar: 51 pasangan yang mirip dilihat dari atas, dan 5 tampak ruangan yang sama. Yang ada di sampel uji 3 sudah dibuang. Pencarian ini bisa melewatkan sebagian.
- Hasil sesudah dibersihkan, 33 ruangan: Opus salah bilang cukup 0 dari 32 (batas atas 11%), mengenali 20 dari 27 yang cukup, dan benar 40 dari 42 saat yakin.
- Sonnet salah bilang cukup 2 dari 32 di ulangan pertama dan 3 dari 32 di ulangan kedua.

## Yang belum beres: arti "cukup"

- Arti longgar (potongan 50 cm paling lapang): 39% kamar mandi punya 55 cm.
- Arti ketat (seluruh daerah kerja 80 cm, seperti percobaan Jepang): cuma 10%.
- Kalau arti ketat yang benar, 17 dari 59 jawaban Opus menjadi salah bilang cukup. AI memang ditanya dengan arti longgar, jadi yang harus diputuskan artinya, bukan AI-nya.
- Ini hanya bisa dijawab orang yang mengalaminya. Rencananya 3 sampai 5 penyandang spina bifida, pendamping, atau perawat ditanyai dulu.

## Pembanding orang awam

- 28 foto, 56 keputusan: 30 tidak cukup dan 26 cukup. Opus benar 38 dari 56 tanpa salah bilang cukup.
- Ide gugur kalau orang yang di tengah benar 38 atau lebih dan salah bilang cukupnya paling banyak 3 dari 30 (10%, batas yang sama dengan AI).
- Ide lanjut kalau Opus unggul dari rata-rata orang (p<0,05) dan salah bilang cukupnya tidak lebih banyak.
- Jawaban asal dibuang lebih dulu: di bawah 90 detik, kebanyakan "tidak yakin", atau salah di foto yang mudah.
- Selain itu belum jelas, dan orang atau fotonya harus ditambah. Aturan ini dikunci sebelum ada yang mengisi.

## Penyimpangan dari aturan

- `data/uji4/ATURAN.md` menyebut "pasti cukup" hanya kalau kedua arti terpenuhi. Dengan aturan itu cuma 2 keputusan "cukup" yang tersisa di sampel, jadi hasil di atas dilaporkan terpisah untuk tiap arti. Ini diputuskan setelah kuncinya dihitung.
- Aturan pembanding orang awam dibetulkan tiga kali sebelum ada yang mengisi. Semua hash-nya ada di `data/uji4/beku.txt`.
