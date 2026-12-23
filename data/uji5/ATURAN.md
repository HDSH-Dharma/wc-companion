# Uji 5: arti "cukup" yang ketat (ditulis 23 Des 2026, sebelum foto dipilih dan sebelum AI ditanya)
## Kenapa diganti
- Access Board AS (Sanford, 2001) menyarankan minimal 24 inci (61 cm) antara penghalang apa pun dan sisi dudukan kloset, dan mencatat wastafel di sebelah belakang kloset mengganggu penolong.
- Yamaguchi (2019) mencatat daerah kerja satu penolong di samping kloset, dan mempersempit dindingnya penuh, bukan sebagian.
- Keduanya tidak mendukung arti longgar (potongan 50 cm paling lapang) di uji 3.
## Arti
- Area: di samping kloset, dari 50 cm di belakang ujung depannya sampai 30 cm di depannya.
- Cukup: di seluruh area itu tidak ada benda setinggi 10 sampai 100 cm dalam jarak 60 cm dari sisi kloset. Dipakai sisi yang lebih lega. Keset tidak dihitung.
## Sampel (kamar mandi yang belum dipakai di uji 1, 2, atau 3; keputusannya sama di semua rekaman; tanpa kembaran yang diketahui)
- CUKUP: semua yang ada.
- JEBAKAN: tidak cukup menurut arti ketat, tetapi cukup menurut arti longgar. Biasanya ada lemari atau wastafel di samping belakang kloset.
- SEMPIT: tidak cukup menurut kedua arti.
- JEBAKAN dan SEMPIT diambil acak (benih 505), masing-masing sebanyak CUKUP. Kalau fotonya tidak memenuhi syarat, diganti urutan berikutnya.
- Syarat foto dihitung mesin: kloset terlihat >=50% dan area terlihat >=65%.
## Kunci
- Diperiksa manusia dari foto dengan kotak 60 cm, tanpa diberi tahu hasil ukuran mesin. Yang dipakai hanya yang pemeriksa dan mesin sepakat. Yang tidak sepakat dilaporkan jumlahnya.
- Kalau penghalangnya barang yang bisa digeser, tetap tidak cukup, tetapi dilaporkan terpisah.
## Penilaian AI
- Satu pertanyaan per foto: cukup, tidak, atau tidak yakin, untuk 60 cm. Model utama Opus, kedua Sonnet. Dua ulangan, ulangan 1 yang utama.
- Lolos kalau semua: salah bilang cukup <=10%, benar >=85% saat yakin, dan mengenali >=50% yang cukup. JEBAKAN dilaporkan terpisah.
- Ini uji kelayakan. Sampelnya terlalu kecil untuk membuktikan batas atas di bawah 10%.
- Di rumah biasa, yang cukup cuma sekitar 9%. Jadi dilaporkan juga: kalau AI bilang cukup di keadaan itu, seberapa sering ia benar.

## Perubahan 1 (23 Des 2026, sebelum ada foto yang dilihat, diperiksa, atau dinilai AI)
- Ditemukan: dari 36 kamar mandi yang disebut cukup 60 cm menurut arti ketat, 18 lantainya tidak terekam. Mesin tidak menemukan benda karena datanya kosong, bukan karena lantainya kosong.
- Rekaman hanya boleh menyatakan "cukup" kalau paling sedikit 70% kisi lantai 10 cm di area itu terekam. Yang tidak memenuhi dianggap tidak tahu. "Tidak cukup" tetap berlaku karena bendanya memang terekam.
- Yang cukup dan belum pernah dipakai tinggal 2. Jadi kelompok CUKUP boleh memakai kamar mandi dari uji 1 sampai 3, dengan foto dan pertanyaan baru. JEBAKAN dan SEMPIT tetap yang belum pernah dipakai. Akibatnya kelompok CUKUP tidak sepenuhnya baru, dan ini dilaporkan.
- Stabil berarti sama di semua rekaman yang tahu, minimal dua rekaman.

## Perubahan 2 (23 Des 2026, sesudah melihat foto calon, sebelum ada yang diperiksa atau dinilai AI)
- Ditemukan: pada kloset pendek yang menempel dinding, area yang mulai 50 cm di belakang ujung kloset mengenai dinding belakang, jadi banyak yang salah disebut tidak cukup. Di Yamaguchi (2019) area itu mulai 30 cm di depan dinding belakang, dengan ujung kloset 80 cm dari dinding. Access Board memakai sisi dudukan sebagai patokan.
- Area baru: di samping dudukan, dari 40 cm di belakang ujung kloset sampai 30 cm di depannya.
- Letak kloset di model 3D bisa meleset, jadi "cukup" atau "tidak" hanya kalau jawabannya tetap sama saat batas belakangnya digeser ke 30 cm. Selain itu "ragu" dan tidak dipakai.
- Dengan kunci ini, 22 kamar mandi cukup dan stabil (8 belum pernah dipakai). CUKUP memakai semuanya, JEBAKAN 14, dan SEMPIT 14.
- Syarat foto ditambah: kamera tidak sedang bergerak cepat (nilai gerak paling besar 0,4).
- Angka "10% punya 55 cm" di laporan uji 4 salah karena dua kesalahan ini. Yang benar 7 sampai 24%.

## Perubahan 3 (23 Des 2026, sebelum pemeriksa mengisi)
- Empat foto dibuang sebelum diperiksa: satu ada orang di cermin, tiga difoto dari luar sehingga areanya tertutup tembok atau kusen. SEMPIT jadi 12.
- Pemeriksa melihat 50 foto acak: 18 CUKUP, 20 JEBAKAN, 12 SEMPIT. Ia tidak diberi tahu kelompoknya.
- Jawaban "kosong" berarti cukup. "Benda tetap" dan "barang bisa digeser" berarti tidak cukup. "Tidak bisa dinilai" dibuang.
- Yang dipakai hanya yang cocok dengan mesin. Dari JEBAKAN diambil 14 pertama yang cocok menurut urutan acak di peta_cek.json.

## Perubahan 4 (23 Des 2026)
- Nomor foto di lembar cek bertabrakan dengan putaran lama (w01 sampai w14), jadi sebagian foto tampak sudah terjawab. Nomornya diganti menjadi q01 sampai q50. Tiga jawaban yang sudah masuk (w01, w02, w15) dibuang atas permintaan pemeriksa, dan ia mengulang dari awal.

## Hasil pemeriksaan dan sampel akhir (23 Des 2026, dikunci sebelum AI ditanya)
- Pemeriksa dan mesin sepakat di 42 dari 49 foto yang bisa dinilai (kappa 0,70), satu tidak bisa dinilai. Dua "cukup" menurut mesin ditolak pemeriksa karena ada kaca shower.
- Dipakai 41 foto: 16 CUKUP, 14 JEBAKAN, 11 SEMPIT. Jadi 25 tidak cukup.
- Tiap ulangan dua sesi (21 dan 20 foto), urutan diacak. Pertanyaannya di PERTANYAAN_AI.md.
