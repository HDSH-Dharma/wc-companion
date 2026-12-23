# Ide 4 (versi 6): Cukupkah ruang di samping kloset?

Mengukur seberapa sering AI salah bilang "cukup" ketika menilai dari satu foto apakah lantai di samping kloset cukup lega untuk orang yang membantu.

Status: siap dengan perbaikan. Audit ulang tidak menemukan temuan FATAL, dan 11 temuan SERIUS-nya sudah dijawab di teks ini. Aturan penelitian utamanya lalu diaudit sendiri dan ditemukan 2 FATAL. Keduanya sudah diperbaiki, dan auditornya sudah mengecek perbaikannya. Lima temuan dari pengecekan itu juga sudah diperbaiki (`audit-naskah-osf.md`). Diperbarui 23 Desember 2026.

## Masalahnya

Bilik toilet yang sempit menyulitkan posisi kateter, apalagi kalau butuh pendamping [1]. Sekitar 85% penyandang spina bifida (SB) dilaporkan memerlukan kateter [1]. Berapa yang dibantu berpindah ke kloset belum kutemukan angkanya, jadi penelitian ini berpotensi relevan bagi mereka, bukan terbukti membantu.

- Laporan untuk Access Board AS menyarankan minimal 61 cm antara penghalang apa pun dan sisi dudukan kloset, supaya penolong bisa berdiri di sana [2]. Ini saran ahli, bukan hasil percobaan.
- Percobaan dengan 18 petugas dan 20 penghuni panti berusia 27 sampai 100 tahun di AS membandingkan empat susunan toilet [3]. Yang terbesar paling disukai (58%), tetapi beda nilainya hanya nyata soal letak dan jenis pegangan, bukan soal ruang. Satu sisi kloset selalu terbuka, jadi percobaan ini tidak menguji lebar minimalnya.
- Percobaan di Jepang dengan 10 petugas perawatan lansia, yang memindahkan mahasiswa berkostum lansia, menemukan satu penolong kesulitan pada ruang samping sekitar 46 cm dan leluasa pada sekitar 76 cm, menurut hitunganku dari lebar ruangnya [4].
- Jadi 60 cm adalah ruang yang disarankan ahli [2], dan letaknya di antara sulit dan leluasa menurut [4]. Ini bukan batas bisa atau tidak bisa.
- Di data yang kupakai, hanya 6 sampai 22% dari 388 kamar mandi rumah yang punya lantai kosong selebar itu.

Orang yang mau bepergian sering hanya punya foto. Peserta studi Accessibility Scout ingin menyaring tempat dari foto dengan bantuan AI [5]. Penyandang SB sendiri belum kutanya.

## Celah penelitian

- CapNav menguji 13 model AI pada 45 ruangan nyata, termasuk untuk pengguna kursi roda. Kelemahan menilai ruang yang sempit sudah terlihat di sana, tetapi untuk rute dalam video, bukan ruang di samping kloset [6].
- Lebar trotoar dari foto sudah diuji pada empat model terhadap ukuran lapangan. Hasilnya belum cukup teliti untuk kasus di dekat batas aturan [7].
- Delapan model diuji apakah tahu kapan tidak bisa menjawab soal ruang. Mereka tidak selalu menjadi lebih hati-hati saat buktinya hilang [8]. Sebagian besar gambarnya simulasi.
- AI umum yang membaca foto lokasi jatuh di rumah kesulitan mengenali ruang justru di toilet dan kamar mandi [9].
- AI bahasa-gambar dikenal lemah pada benda bening dan pantulan [10].
- Aksesibilitas rumah bisa dipindai dengan LiDAR ponsel [11], tetapi orangnya harus sudah ada di lokasi.

Sejauh pencarianku dan auditor, belum ada yang mengukurnya untuk ruang penolong di samping kloset dari satu foto kamar mandi nyata. Google Scholar, Garuda, dan CNKI belum terjangkau.

## Pertanyaan penelitian

- RQ1 (utama). Seberapa sering AI bilang "cukup" padahal lantai di samping kloset terhalang?
- RQ2 (studi kasus). Bagaimana AI menilai kamar mandi yang hanya terhalang kaca shower, dan apakah jawabannya berubah kalau ia disuruh mencari kaca lebih dulu?
- RQ3 (tambahan). Pada kamar mandi lama yang sama, apakah AI lebih sering menjawab "tidak bisa dipastikan" ketika lantai sampingnya tidak terlihat di foto?

## Arti "cukup"

Di salah satu sisi kloset, lantai selebar 60 cm kosong seluruhnya, dari 40 cm di belakang ujung depan kloset sampai 30 cm di depannya. Kosong berarti tidak ada benda setinggi 10 sampai 100 cm, termasuk yang menggantung. Keset tidak dihitung.

- Lebarnya mengikuti [2] dan [4]. Panjang dan letaknya pilihanku sendiri, dengan melihat daerah kerja penolong di [4]. Ini disebut arti ketat, dan inilah yang ditanyakan ke AI.
- Daerah kerja di [4] mulai 50 cm di belakang ujung kloset. Kupendekkan menjadi 40 cm setelah melihat foto calon, karena pada kloset pendek area itu mengenai dinding belakang. Perubahan ini terjadi sebelum AI ditanya. Di [3], penolong tunggal lebih sering berdiri di serong depan kloset (38 dari 70 pemindahan) daripada tepat di sampingnya (15 dari 70). Penulisnya menduga itu karena petugas enggan melipat pegangan. Jadi dihitung juga arti kedua, serong depan: yang harus kosong hanya dari 20 cm di belakang ujung kloset sampai 30 cm di depannya. Angka 20 dan 30 cm itu pilihanku, bukan dari [3].
- Hasilnya juga dihitung untuk lebar 50 dan 70 cm. Kalau 70 cm, 5 dari 22 yang cukup berubah. Kalau 50 cm, sekitar 16 dari 281 yang terhalang berubah.

## Data dan kunci

- Data terbuka ARKitScenes: 399 kunjungan pindai kamar mandi rumah dengan iPad. Minimal 5 pasang tampak ruangan yang sama, dan kembarannya dibuang.
- Mesin menyebut "cukup" kalau tidak ada benda di area itu, lantainya terekam minimal 70%, dan jawabannya tetap sama saat batas belakang area digeser 10 cm. Mesin menyebut "terhalang" kalau ada benda di kedua sisi. Benda dalam 8 cm pertama dari kloset diabaikan, karena itu bibir kloset dan derau.
- Jawabannya harus sama di minimal dua rekaman. Hasilnya 22 cukup, 281 terhalang, 61 ragu, dan 35 kurang rekaman.
- Pemeriksa manusia melihat kotak 60 x 70 cm di foto tanpa tahu jawaban mesin. Kotaknya dari letak kloset menurut mesin, jadi keduanya tidak sepenuhnya terpisah. Di penelitian utama ia menilai kedua sisi. Pemeriksanya satu orang, yaitu peneliti sendiri. Ia memeriksa dua kali dengan jarak minimal seminggu dan urutan foto yang diacak ulang. Foto yang jawabannya berubah dianggap tidak pasti dan dilaporkan terpisah. Fotonya dicampur dengan foto dari 96 kamar mandi yang tidak disebut terhalang oleh mesin dan 16 yang cukup di uji 5, supaya jawabannya tidak bisa ditebak. Waktu tiap jawaban dicatat.
- Dua angka selalu dilaporkan berdampingan: foto yang disepakati mesin dan manusia, dan semua foto yang terhalang menurut manusia. RQ1 tidak menguji penghalang yang tidak terbaca pemindai, misalnya kaca, karena semua kamar mandinya sudah terhalang menurut mesin.

## Metode RQ1

- Kasus: 195 kamar mandi terhalang yang belum pernah dinilai AI. Hitungan utama hanya memakai 173 yang terhalang menurut kedua arti, supaya hasilnya tidak bergantung pada definisi. Foto dari 108 kamar mandi itu belum pernah dilihat, tetapi 28 di antaranya pernah dilihat denahnya. Hasil untuk 108 itu juga dilaporkan sendiri. Cara memilih fotonya dicoba pada 21 calon foto uji 5, dan 9 di antaranya ada di daftar ini. AI belum pernah ditanya soal kesembilannya, dan hasil tanpa mereka juga dilaporkan. Dari percobaan itu perkiraannya sekitar 98 bertahan (kisaran 60 sampai 130).
- Foto: bingkai video yang memperlihatkan kloset minimal 50%, sisi yang lebih lega minimal 50%, dan sisi satunya minimal 33%, saat kamera tidak bergerak cepat. Yang tertutup kusen atau pintu lebih dari 30 cm di luar kotak dikenali mesin. Kalau masih lolos, dipakai foto pengganti yang sudah disiapkan.
- RQ1 terjawab ya kalau tiga syarat terpenuhi pada model utama: batas atas 95% (eksak) salah bilang "cukup" di bawah 10%, mengenali minimal 50% yang cukup, dan ragu paling banyak 40%. Penyebutnya semua foto, termasuk yang dijawab ragu.
- Kesalahan yang diperbolehkan: 1 dari 60, 2 dari 80, 3 dari 90, 4 dari 100, atau 5 dari 114.
- Batas 10% adalah syarat minimal untuk diteliti lebih lanjut, bukan tanda aman. Tepat di batas itu, jawaban "cukup" di rumah biasa hanya benar sekitar sepertiga sampai 69%.
- Yang cukup hanya 16 dan sudah terpakai di uji awal. Fotonya sama, tetapi diperiksa ulang dua kali. Opus mengenali 13 dan 12 di antaranya, jadi syarat kedua hampir pasti terpenuhi. Gunanya hanya supaya model yang selalu menjawab "tidak" tidak lolos.
- Hasilnya dipecah menurut jarak penghalang. Dari 281 yang terhalang, 223 penghalangnya kurang dari 30 cm dari kloset, jadi kebanyakan mudah. Jebakan (sekilas lega, tetapi terhalang) cuma 27. Hampir semuanya sudah dipakai atau dilihat, dan 24 di antaranya hanya terhalang menurut arti ketat, jadi dilaporkan terpisah sebagai kasus lama.

## Metode RQ2 dan RQ3

- RQ2: kuncinya dari manusia saja, karena mesin tidak membaca kaca. Kasusnya dicari dari foto campuran, lalu dipastikan lewat videonya. Jumlahnya kemungkinan kecil, jadi ini studi kasus tanpa uji statistik. Dua foto berkaca dari uji 5 yang melahirkan pertanyaan ini tidak ikut. Lima yang sudah diketahui dari uji 2 dan 3 ditandai.
- Pertanyaan kedua di RQ2 menyuruh mencari kaca dan menegaskan bahwa kaca adalah penghalang, jadi pengaruh keduanya tidak bisa dipisahkan. Pertanyaan itu juga diajukan pada 16 yang cukup, untuk melihat apakah AI jadi menolak semuanya.
- RQ3: 31 kamar mandi (16 cukup dan 15 jebakan), masing-masing dua foto dari video yang sama, satu memperlihatkan area sampingnya dan satu tidak. Semuanya sudah pernah dinilai AI, dan uji 2 sudah mencoba hal serupa pada 8 di antaranya. Jadi ini uji ulang, bukan bukti baru.
- "Tidak terlihat" berarti areanya keluar bingkai atau tertutup benda di luar area itu. Penghalang di dalam area tidak dihitung, karena itu justru bukti untuk "tidak". Klosetnya harus terlihat di kedua foto, dan manusia memastikan foto kedua memang tidak bisa dijawab.
- RQ3 diuji dengan McNemar eksak. Dilaporkan juga berapa foto kedua yang tetap dijawab "cukup", karena itu yang berbahaya.

## Model dan pembanding

- Model utama Opus. Sonnet dan GPT (OpenAI) sebagai pembanding. GPT dipilih karena keluarganya juga dipakai di [6], [7], dan [8]. Satu foto per percakapan, diulang tiga kali, dan ulangan pertama yang utama. Versi model, tanggal, dan pengaturannya dicatat.
- Pembanding sederhana: selalu menjawab "tidak". Ini gagal di syarat kedua.
- Pembanding tanpa AI bahasa, sebagai tambahan di luar aturan yang dikunci: ukuran dari satu foto dengan Depth Anything V2 versi dalam ruangan. Daftar data latihnya tidak memuat ARKitScenes [12]. Langkah dari peta kedalaman ke jawaban ditulis dan dicoba di foto uji 5 dulu.
- Aturan, daftar kamar mandi, dan skripnya dikunci di GitHub sebelum foto dipilih, di folder `penelitian-utama`. Aturan itu tidak didaftarkan di OSF, jadi bukti tanggalnya lebih lemah.

## Hasil uji awal (uji 5)

- Alurnya: 64 kamar mandi dicarikan foto, 54 memenuhi syarat, 4 dibuang (ada orang atau tertutup tembok), 50 diperiksa, 42 disepakati, 41 dipakai. Yang satu lagi jebakan yang melebihi jatah 14.
- Foto yang disepakati: Opus salah bilang "cukup" 0 dari 25 di dua ulangan (batas atas eksak 14%), Sonnet 1 dari 25 (20%). Dari 25 itu, 14 jebakan hanya terhalang menurut arti ketat.
- Semua yang terhalang menurut pemeriksa: Opus 2 dari 28 (24%), Sonnet 3 dari 28. Tambahannya tiga foto, dan dua di antaranya terhalang kaca shower.
- Opus mengenali 13 dan 12 dari 16 yang cukup, Sonnet 12 dan 12.
- Mesin dan manusia sepakat di 42 dari 49 foto (kappa 0,70). Pemeriksaan 50 foto itu selesai kurang dari 3 menit, jadi kuncinya belum teliti.
- Tiga uji sebelumnya memakai arti "cukup" yang lebih longgar, jadi hasilnya tidak digabung.

## Kenapa butuh AI

Kalau ada orang di lokasi, pita ukur lebih baik. Kalau fotonya cuma satu, melihat sendiri mungkin sama baiknya, dan ini tidak diuji. AI masuk akal kalau fotonya banyak dan harus disaring dulu. Penelitian ini mengukur seberapa sering saringan itu salah meloloskan.

## SDG

Target 6.2, sanitasi layak dengan perhatian pada mereka yang rentan [13]. Hubungannya tidak langsung, lewat informasi.

## Batasan

- Tidak ada pembanding manusia. Keunggulan AI atas orang yang melihat fotonya sendiri tidak boleh diklaim. Pemeriksa kuncinya juga hanya satu orang, yaitu peneliti sendiri.
- Fotonya bingkai terbaik pilihan mesin. Foto di iklan penginapan biasanya tidak sebaik itu.
- Isinya kamar mandi rumah, bukan toilet umum, hotel, atau tempat di Indonesia.
- Kebanyakan kasusnya mudah. Untuk kasus sulit dan kaca, hasilnya belum bisa membuktikan apa pun.
- Yang cukup itu jarang. Kalau AI salah 5% dan mengenali 80%, jawaban "cukup" di rumah biasa hanya benar sekitar 49 sampai 82%.
- Penyandang SB dan pendampingnya belum ditanya. Lebar 60 cm berasal dari perawatan lansia dan pasien.
- Ruang di depan kloset tidak dinilai, padahal penolong juga memakainya [3], [14].
- Model AI mungkin pernah melihat ARKitScenes saat dilatih. Ini tidak bisa dicek dari luar.
- "Cukup menurut ukuran" tidak sama dengan aman dipakai.

## Etik dan izin

- ARKitScenes boleh dipakai dan dibagikan untuk tujuan nonkomersial. Foto yang ada orangnya dibuang. Foto dikirim ke layanan AI komersial, dan ini disebut di naskah.
- Pemeriksa kunci bukan subjek penelitian. Kalau nanti penyandang SB atau pendamping diwawancarai, izin etik kampus diurus dulu.

## Sumber

- [1] Herbert dkk. (2023). doi.org/10.3390/ijerph20126079. Dibaca penuh. Angka 85% dikutip dari sumber lain, dan konteksnya toilet umum.
- [2] Sanford (2001), laporan untuk US Access Board, Toileting and Bathing Facilities for Assisted Transfers. access-board.gov. Dibaca langsung.
- [3] Sanford dan Bosch (2013). doi.org/10.1177/193758671300600205. Dibaca penuh, dalam versi naskah penulis.
- [4] Yamaguchi (2019). doi.org/10.3130/aijt.25.833. Dibaca penuh, bahasa Jepang.
- [5] Accessibility Scout (2025). doi.org/10.1145/3746059.3747624. Dibaca sebagian.
- [6] CapNav (2026). arXiv 2602.18424. Dibaca sebagian.
- [7] Trotoar Seoul (2026). arXiv 2609.17882, preprint. Dibaca sebagian.
- [8] Seeing Isn't Knowing (2026). arXiv 2605.30557, preprint. Dibaca sebagian.
- [9] Yatogo, Tomita, dan Muta (2026). doi.org/10.3130/aijt.32.805. Baru abstrak.
- [10] PolarVLM (2026). arXiv 2605.07574, preprint. Baru abstrak.
- [11] RASSAR (2024). doi.org/10.1145/3613904.3642140. Baru abstrak.
- [12] Depth Anything V2 (2024). arXiv 2406.09414. Bagian data latihnya dibaca.
- [13] PBB, SDG 6. sdgs.un.org/goals/goal6. Bunyi targetnya dibaca langsung.
- [14] Nakamura dkk. (2005). doi.org/10.3130/aija.70.47_2. Dibaca penuh, bahasa Jepang.
- Data: ARKitScenes (2021). arXiv 2111.08897.
