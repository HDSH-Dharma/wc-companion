# Uji foto nyata ide 4
Dua uji memakai foto dan model 3D kamar mandi dari ARKitScenes. Aturannya dikunci sebelum AI menjawab.
## Uji 1: 21 kamar mandi, tidak lolos
AI menaksir ruang depan dan ruang samping dari satu foto. Angka di bawah dari 14 foto jelas.
- Ruang samping: Opus meleset 13 cm, Sonnet 24 cm, tebakan tanpa foto 32 cm.
- Ruang depan: Opus 19 cm, Sonnet 19 cm, tebakan tanpa foto 16 cm. Satu foto tidak memperlihatkan ruang di belakang kamera.
Fokus ke ruang samping baru dipilih setelah hasil ini terlihat, jadi harus diuji ulang.
## Uji 2: kamar mandi baru, lolos
Sampelnya 32 kamar mandi yang belum pernah dipakai: 13 sempit, 11 sedang, 8 lega. Enam belas di antaranya punya foto kedua yang tidak memperlihatkan ruang sampingnya.
Empat syarat lolos, semuanya terpenuhi pada kedua model:
- Galat cm lebih kecil daripada tebakan tanpa foto dan nilai tengah (p < 0,05). Opus 20 cm dan Sonnet 25 cm, dibanding 51 dan 47 cm.
- Salah bilang "cukup" paling banyak 10%. Opus 1 dari 37, Sonnet 0 dari 37.
- Kalau yakin, benar minimal 85%, dan ragu paling banyak 40%. Opus benar 50 dari 54 dan ragu 10 dari 64. Sonnet benar 44 dari 46 dan ragu 18 dari 64.
- Mengenali minimal 50% yang memang cukup. Opus 20 dari 27, Sonnet 14 dari 27.
## Yang membuat hasilnya rapuh
Ini dihitung setelah hasilnya terlihat. Kunci jawaban diukur ulang dengan bagian belakang kloset yang diabaikan makin pendek:
- Diabaikan 20 cm (yang dikunci): salah bilang "cukup" Opus 1 dari 37, Sonnet 0 dari 37.
- Diabaikan 10 cm: Opus 8 dari 48, Sonnet 4 dari 48.
- Diabaikan 5 cm: Opus 13 dari 53, Sonnet 8 dari 53.
Dari 4 jawaban yakin Opus yang salah di foto jelas, 1 murni salah AI. Pada 3 lainnya kuncinya bisa diperdebatkan, karena ada perabot di dekat bagian belakang kloset.
## Yang perlu diketahui
- Aturan uji 2 diubah enam kali sebelum AI menjawab, termasuk definisi ruang samping dan syarat foto.
- Delapan kamar mandi sedang dan lega dikeluarkan setelah foto dan denahnya dilihat: 3 karena kaca, 1 karena kloset tidak terlihat, 4 karena kuncinya bertentangan dengan foto.
- Sesi pertama Opus macet tanpa jawaban, lalu diulang dalam dua bagian. Keduanya sempat terputus limit dan dilanjutkan.
- Setelah jawaban Sonnet masuk, satu baris tampilan di skrip skor dibetulkan. Rumus syaratnya tidak berubah.
