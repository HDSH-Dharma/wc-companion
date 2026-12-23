# Audit versi 6: ruang di samping kloset

> Audit ini dilakukan pada naskah versi 6 **sebelum** diperbaiki. Naskah yang sudah diperbaiki ada di `rancangan.md`, dan perbaikannya belum diaudit lagi.

Audit tertulis independen, 23 Desember 2026. Yang dibaca: rancangan versi 6, laporan uji 4 dan uji 5, data dan skrip uji 5, foto uji 5, dan teks sumber yang tersedia. Audit lama tidak dibuka.

Tanda yang dipakai: **[salah]** berarti teks atau rancangannya keliru dan harus dibetulkan. **[bisa diserang]** berarti tidak keliru, tetapi penguji akan menanyakannya dan jawabannya harus sudah ada.

## Putusan

**Siap dengan perbaikan, tetapi jangan didaftarkan di OSF dalam bentuk sekarang.** Tidak ada temuan FATAL: datanya nyata, angka uji awalnya cocok dengan data mentah, dan semua masalah bisa ditutup dengan mengubah teks dan aturan. Tetapi aturan lulus RQ1 bisa dilewati AI yang selalu menjawab "tidak", RQ2 belum punya kunci jawaban, dan target 114 kasus baru kemungkinan besar tidak tercapai. Begitu didaftarkan, kesalahan ini terkunci.

## Yang tahan uji

- Hampir semua angka uji awal cocok saat dihitung ulang dari jawaban mentah dengan skrip yang kutulis sendiri.
- Hash aturan, pertanyaan, kunci, daftar foto cek, jawaban pemeriksa, dan jawaban AI di `beku.txt` cocok dengan berkasnya. Klaim "dikunci sebelum AI menjawab" punya jejak.
- Lebar 60 cm punya dasar yang masuk akal. Saran 24 inci di [2] benar tertulis, dan hitungan 46 cm serta 76 cm dari [4] benar (titik tengah kloset 35 cm dari dinding, setengah lebar kloset sekitar 19 cm). Di [4], sekitar 56 cm membuat 2 dari 10 petugas menyentuh dinding, dan sekitar 66 cm tidak ada.
- Perbandingan berpasangan di foto atau kamar mandi yang sama (RQ2 dan RQ3) adalah pilihan yang tepat untuk sampel kecil. Hitungan "minimal 6 foto" benar: 6 lawan 0 memberi p = 0,031, sedangkan 5 lawan 0 memberi p = 0,063.
- Batasannya jujur dan banyak yang ditulis sendiri: tidak ada pembanding manusia, bukan toilet umum, penyandang SB belum ditanya, "cukup" bukan "aman".
- Aku tidak menemukan makalah yang menguji keputusan yang sama persis.

## Temuan

### FATAL

Tidak ada.

### SERIUS

#### S1. Aturan lulus RQ1 meloloskan AI yang selalu menjawab "tidak" [salah]
Lokasi: Metode, RQ1. "AI lolos kalau batas atas 95% salah bilang "cukup" di bawah 10%, yaitu paling banyak 5 dari 114."
Pertanyaan penguji: "Pembandingmu sendiri, yang selalu menjawab 'tidak', salahnya 0 dari 114. Berarti ia lolos juga?"
Kenapa berbahaya: Ya, ia lolos dengan nilai sempurna. AI yang selalu menjawab "tidak bisa dipastikan" juga lolos. Uji 5 masih punya syarat mengenali minimal 50% yang cukup, tetapi versi 6 menurunkannya menjadi "angka pendukung". Rancangannya juga tidak menyebut "tidak bisa dipastikan" dihitung sebagai apa.
Cara menutup: perbaiki teks. Kembalikan syarat kedua, misalnya mengenali minimal 50% yang cukup, dan syarat ketiga, paling banyak sekian persen ragu. Tulis bahwa penyebutnya semua foto, termasuk yang dijawab ragu. Tetapkan juga satu model utama, karena sekarang ada tiga model dan tidak jelas mana yang menentukan lulus.

#### S2. Target 114 kasus baru kemungkinan besar tidak tercapai, dan jebakan barunya nol [salah]
Lokasi: Metode, RQ1. "minimal 114 kamar mandi terhalang yang belum pernah dipakai, ditambah semua jebakan (sekilas lega, tetapi terhalang), yang jumlahnya hanya 27 dan sebagian pernah dipakai"
Pertanyaan penguji: "Dari 281 yang terhalang, berapa yang masih baru, fotonya layak, dan disepakati pemeriksa?"
Kenapa berbahaya:
- Dari 281, yang belum dipakai di uji 1, 2, 3, dan 5 dan bukan ruangan kembar tinggal **191**, dan 190 di antaranya bukan jebakan.
- Di uji 5, dari 21 kamar mandi sempit yang dicarikan foto, 16 fotonya memenuhi syarat, 12 tersisa setelah dibuang, dan 11 disepakati pemeriksa. Itu 52% (rentang 95%: 32 sampai 72%).
- 190 x 52% = **sekitar 100 kasus baru** (rentang kasar 62 sampai 136). Peluang mencapai 114 hanya sekitar 25%.
- "Sebagian pernah dipakai" terlalu halus. Dari 27 jebakan, **26 sudah dipakai atau dilihat**: 6 di uji 1 sampai 3 dan 20 di uji 5. Satu-satunya sisa (t468093) sudah gagal syarat foto.
- Peluang lulus juga pas-pasan. Kalau salah AI sebenarnya 4% (seperti Sonnet, 1 dari 25), peluang lulusnya 69%. Kalau 5%, cuma 49%.
Cara menutup: tulis batas lulus untuk beberapa ukuran sampel, dihitung dengan cara eksak: 36 kasus boleh 0 salah, 60 boleh 1, 80 boleh 2, 90 boleh 3, 100 boleh 4, 114 boleh 5. Naikkan hasil penyaringan dengan mencoba bingkai lain kalau foto pertama tertutup tembok. Tulis terus terang bahwa jebakan adalah kasus lama.

#### S3. Hampir semua kasusnya mudah, dan jebakan tidak ikut menentukan lulus [bisa diserang]
Lokasi: Metode, RQ1. "Jebakan dan yang terhalang di 40 sampai 60 cm dilaporkan sendiri."
Pertanyaan penguji: "Kalau AI salah di semua jebakan tetapi benar di kamar mandi yang jelas sempit, ia tetap lolos?"
Kenapa berbahaya: Menurut teksnya, ya. Dari 190 kasus baru yang bukan jebakan, 159 (84%) penghalangnya kurang dari 30 cm dari kloset. Cuma 12 yang penghalangnya di 40 sampai 60 cm. Di uji 5, kedua model salah 0 dari 11 di kelompok sempit, dan satu-satunya kesalahan Sonnet ada di jebakan. Jadi angka lulus diambil dari bagian yang paling mudah. Untuk jebakan, 0 salah dari 15 pun masih punya batas atas 22%.
Cara menutup: persempit klaim. Tulis bahwa angka utama berlaku untuk campuran kamar mandi di data ini, dan tampilkan hasil per jarak penghalang di tabel yang sama. Tambahkan syarat untuk jebakan, atau tulis "belum terbukti untuk kasus sulit" sebagai kesimpulan yang sudah pasti.

#### S4. Batas 10% tidak punya alasan, dan terlalu longgar untuk saringan [bisa diserang]
Lokasi: Kenapa butuh AI. "Penelitian ini mengukur apakah saringan itu cukup aman, bukan apakah AI lebih baik daripada manusia."
Pertanyaan penguji: "Dari mana 10% itu? Kalau AI tepat di batas itu, dari sepuluh jawaban 'cukup', berapa yang benar?"
Kenapa berbahaya: Kalau salahnya 10% dan yang dikenali 80%, jawaban "cukup" hanya benar 33 sampai 69%. Batasan versi 6 memakai angka 5%, bukan batas lulusnya sendiri, jadi terlihat lebih baik. Kata "cukup aman" juga bertabrakan dengan batasan ""Cukup menurut ukuran" tidak sama dengan aman dipakai."
Cara menutup: beri alasan untuk 10%, atau turunkan statusnya menjadi "syarat minimal untuk diteliti lebih lanjut". Tulis angka 33 sampai 69% di samping 51 sampai 82%. Ganti "cukup aman" menjadi "seberapa sering saringan itu salah meloloskan".

#### S5. RQ2 belum punya kunci, dan separuh pertanyaannya tidak punya uji [salah]
Lokasi: Data dan kunci. "Yang dipakai adalah yang disepakati mesin dan manusia." Lalu: "Kaca tidak terbaca pemindai, jadi kamar mandi berkaca dicari dengan mata dari video ke-399 kamar mandi itu."
Pertanyaan penguji: "Kalau mesin tidak bisa melihat kaca, kapan mesin dan manusia akan sepakat bahwa kaca menghalangi?"
Kenapa berbahaya:
- Dengan aturan tertulis, kamar mandi yang hanya terhalang kaca selalu "tidak disepakati", jadi tidak pernah masuk hitungan. Itulah yang terjadi pada dua foto berkaca di uji 5.
- RQ2 bertanya dua hal. Yang pertama, "Apakah AI lebih sering keliru ketika penghalangnya kaca shower", butuh perbandingan kaca lawan bukan kaca. Metodenya hanya membandingkan dua perintah pada foto yang sama.
- Jumlahnya mungkin tidak cukup. Kamar mandi yang hanya terhalang kaca tidak akan ada di kelompok 281, karena di sana kedua sisinya sudah terhalang benda padat. Sisanya 118 (22 cukup, 61 ragu, 35 kurang rekaman). Kalau proporsinya seperti di kelompok cukup (2 dari 22), jumlahnya sekitar 11 sebelum foto disaring. Ini taksiran kasar.
- Dengan 10 foto dan 40% jawabannya berbalik, peluang menemukan efeknya cuma 16%. Dengan 15 foto, 59%.
- Dua foto berkaca dari uji 5 melahirkan pertanyaan ini, jadi tidak boleh dipakai lagi untuk membuktikannya. Teksnya belum menyebut ini.
- Pertanyaan biasa di uji 5 sudah menyebut "shower screen or glass". Jadi perintah biasa pun sudah menyuruh AI memikirkan kaca.
Cara menutup: tulis kunci khusus kaca, yaitu dua pemeriksa manusia melihat video tanpa mesin. Tambahkan pembanding tanpa kaca dengan jarak penghalang yang mirip, atau hapus separuh pertama RQ2. Paling aman, turunkan RQ2 menjadi studi kasus eksploratif sejak awal.

#### S6. "Terlihat" di RQ3 berarti dua hal yang berbeda [salah]
Lokasi: Metode, RQ3. "Satu memperlihatkan minimal 65% areanya, satu paling banyak 25%."
Pertanyaan penguji: "Kalau lantainya tidak terlihat karena tertutup lemari, jawaban yang benar 'tidak' atau 'tidak bisa dipastikan'?"
Kenapa berbahaya:
- Di skrip pemilih foto (`bingkai7.py`), area kelompok cukup dihitung terlihat kalau tidak tertutup benda. Area jebakan dihitung terlihat kalau hanya masuk bingkai. Contohnya t421012: tercatat 100% terlihat, padahal kotaknya jatuh di atas bak mandi.
- Di jebakan, lantai yang tertutup penghalangnya sendiri justru bukti untuk "tidak". Menjawab "tidak bisa dipastikan" di situ malah salah.
- Foto yang kurang memperlihatkan lantai biasanya juga kurang memperlihatkan kloset. Di t471377 klosetnya nyaris di luar bingkai, dan kedua model menjawab ragu. Itu bisa karena klosetnya, bukan lantainya.
- Hanya satu sisi yang dihitung, padahal pertanyaannya "salah satu sisi".
- Hasil yang signifikan belum berarti AI-nya berhati-hati. Naik dari 3 ke 12 jawaban ragu dari 31 foto bisa signifikan, padahal 19 foto lain tetap ditebak.
Cara menutup: definisikan "tidak terlihat" sebagai keluar bingkai atau tertutup benda di luar area. Syaratkan klosetnya tetap terlihat di kedua foto. Minta manusia memastikan bahwa foto yang buruk memang tidak bisa dijawab. Laporkan juga berapa persen foto buruk yang dijawab "cukup", karena itu yang berbahaya.

#### S7. Kesalahan yang paling berbahaya tersaring keluar dari angka utama [bisa diserang]
Lokasi: Hasil uji awal. "Opus salah bilang "cukup" 0 dari 25 di dua ulangan (batas atas 95%: 13%)."
Pertanyaan penguji: "Dua foto berkaca itu terhalang menurut pemeriksamu, dan Opus bilang 'cukup'. Kenapa salahnya tetap nol?"
Kenapa berbahaya: Karena mesin buta kaca, saringan "harus sepakat" membuang tepat foto yang membuat AI salah. Kalau semua foto yang dinyatakan terhalang oleh manusia dihitung, Opus salah **2 dari 28** (7%, batas atas 23,5%) dan Sonnet 3 dari 28 (11%, batas atas 28%). Versi 6 memang menyebut dua foto itu, tetapi terpisah dan tidak masuk angka utama. Pola yang sama akan berulang di RQ1.
Cara menutup: laporkan dua angka berdampingan, yaitu yang disepakati dan semua yang terhalang menurut manusia. Tentukan sekarang apa kesimpulannya kalau yang pertama lulus dan yang kedua tidak.

#### S8. Temuan [3] yang melemahkan alasan 60 cm tidak disebut [salah]
Lokasi: Masalahnya. "Di percobaan dengan 20 pasien, petugas paling menyukai kloset yang titik tengahnya 76 cm dari dinding [3]."
Pertanyaan penguji: "Abstrak yang sama bilang petugas terlihat memindahkan pasien dengan aman di semua susunan. Kenapa tidak kamu tulis?"
Kenapa berbahaya: Abstraknya menulis "caregivers were observed to safely transfer residents to and from the toilet for all configurations tested". Pembandingnya susunan standar 18 inci, yang ruang sampingnya sekitar 27 cm. Yang disukai itu juga yang terbesar dari empat susunan, dan dilengkapi dua pegangan lipat. Jadi [3] menunjukkan selera petugas, bukan bahwa ruang di bawah 60 cm tidak cukup. Penguji yang membuka abstraknya akan menyebut ini pilih-pilih bukti.
Cara menutup: perbaiki teks. Tulis kedua temuan itu, dan sebut 60 cm sebagai "ruang yang disarankan dan disukai", bukan batas bisa atau tidak. Baca naskah penuhnya sebelum dijadikan dasar.

#### S9. Dua karya terdekat belum disebut [salah]
Lokasi: Celah penelitian. "Sejauh pencarianku, belum ada yang menguji keputusan "cukup atau tidak" untuk ruang penolong di samping kloset dari satu foto kamar mandi nyata, dan belum ada yang memeriksa kaca sebagai penghalangnya."
Pertanyaan penguji: "CapNav sudah menunjukkan 13 model gagal menilai ruang sempit untuk pengguna kursi roda. Apa yang baru darimu?"
Kenapa berbahaya: Kalimatnya masih bertahan, tetapi celahnya tampak lebih besar daripada kenyataan.
- **CapNav** (arXiv 2602.18424): 45 ruangan dalam nyata, 13 model, termasuk profil pengguna kursi roda. Kesimpulannya: "all models fail to detect non-traversability arising from insufficient spatial clearance". Teksnya ada di folder bahan audit, tetapi tidak dikutip.
- **Artikel jurnal arsitektur Jepang, 2026** (DOI 10.3130/aijt.32.805): AI umum membaca foto dalam rumah tempat orang jatuh. Hasilnya, pengenalan ruang justru sulit di toilet dan kamar mandi.
Cara menutup: kutip keduanya, lalu tulis bedanya: satu foto biasa, ruang di samping kloset, ukuran dari pemindaian 3D, dan salah "cukup" sebagai angka utama.

#### S10. Aturan kunci yang ditulis bukan aturan yang dijalankan [salah]
Lokasi: Data dan kunci. "Dipakai hanya kalau lantainya terekam minimal 70%, jawabannya sama di semua rekaman (minimal dua), dan tetap sama saat batasnya digeser 10 cm."
Pertanyaan penguji: "Kalau aturan ini kuikuti, kenapa aku tidak dapat 281?"
Kenapa berbahaya:
- Syarat 70% di `kunci6.py` hanya berlaku untuk jawaban "cukup". Kalau diterapkan juga ke sisi terbaik yang terhalang, 281 turun menjadi **183**, dan yang masih baru tinggal 110.
- "Batasnya digeser 10 cm" hanya berlaku untuk batas belakang area, bukan lebar 60 cm. Pembaca akan mengira lebarnya yang diuji. Kalau lebarnya diubah ke 70 cm, 5 dari 22 yang cukup tidak lagi cukup. Kalau ke 50 cm, 17 dari 281 yang terhalang berubah status.
- Benda dalam 8 cm dari sisi kloset diabaikan mesin. Ini tidak ditulis, padahal definisinya "kosong seluruhnya".
Cara menutup: perbaiki teks. Tulis aturan per jawaban, sebut batas mana yang digeser, sebut 8 cm itu, dan lampirkan tabel hasil untuk lebar 50, 60, dan 70 cm.

#### S11. Fotonya bingkai terbaik pilihan mesin, dan ini tidak ditulis [bisa diserang]
Lokasi: Kenapa butuh AI. "AI masuk akal kalau fotonya banyak dan harus disaring dulu."
Pertanyaan penguji: "Foto di iklan penginapan jarang memperlihatkan lantai di samping kloset. Fotomu dipilih bagaimana?"
Kenapa berbahaya: Skripnya memakai model 3D dan posisi kamera untuk mencari bingkai video yang paling memperlihatkan kloset dan lantai sampingnya. Orang yang mau bepergian tidak punya pilihan itu. Jadi RQ1 mengukur keadaan terbaik, sedangkan kegunaan yang ditulis adalah foto seadanya. Batasannya menyebut kamar mandi rumah, tetapi tidak menyebut cara memilih foto. Syarat fotonya (kloset minimal 50%, area minimal 65%, kamera tidak bergerak cepat) juga tidak ada di Metode RQ1.
Cara menutup: tulis syarat dan cara memilih foto di Metode, lalu akui sebagai batasan. Hasil RQ3 di foto yang buruk bisa dipakai sebagai gambaran keadaan yang lebih nyata.

### MINOR

#### M1. Yang cukup bukan 22, tetapi sekitar 16 [salah]
Lokasi: Metode. "Seberapa sering AI mengenali yang cukup dihitung dari 22 kamar mandi. Semuanya sudah terpakai di uji awal, jadi ini angka pendukung."
Pertanyaan penguji: "Di uji awal yang dipakai 16. Dari mana datangnya 6 lagi?"
Kenapa berbahaya: Dari 22, 4 gagal syarat foto dan 2 ditolak pemeriksa karena kaca. Dua (t435364 dan t382448) juga belum pernah dinilai AI, jadi "semuanya sudah terpakai" tidak tepat. Angka 22 di RQ2 punya masalah yang sama.
Cara menutup: tulis 16, atau jelaskan cara mendapat foto baru untuk 4 yang gagal.

#### M2. Ruangan kembar tidak disebut [salah]
Lokasi: Data dan kunci. "399 kamar mandi rumah yang dipindai dengan iPad"
Pertanyaan penguji: "Apakah 399 itu kamar mandi yang berbeda semua?"
Kenapa berbahaya: Uji 4 menemukan 5 pasang (10 kamar mandi) yang tampak ruangan sama, dan 6 dari 10 itu ada di kelompok 281. Pencariannya diakui bisa melewatkan sebagian.
Cara menutup: tulis "399 kunjungan pindai, minimal 5 pasang tampak sama" dan sebut bahwa kembaran dibuang.

#### M3. Batas atas 95% tidak disebut caranya [bisa diserang]
Lokasi: Hasil uji awal. "Sonnet salah 1 dari 25 di dua ulangan (batas atas 20%)"
Pertanyaan penguji: "Itu Wilson atau eksak?"
Kenapa berbahaya: Dengan Wilson hasilnya 13,3% dan 19,5%. Dengan cara eksak 13,7% dan 20,4%. Kesimpulannya sama, tetapi angka 13% berubah menjadi 14%.
Cara menutup: pakai satu cara di seluruh naskah, sebaiknya yang eksak, dan sebut namanya.

#### M4. Angka 51% seharusnya 49% [salah, kecil]
Lokasi: Batasan. "jawaban "cukup" di rumah biasa hanya benar sekitar 51 sampai 82%"
Pertanyaan penguji: "Kenapa hitunganku 49%?"
Kenapa berbahaya: 51% keluar kalau proporsinya dibulatkan ke 6%. Dengan angka asli 22 dari 388 (5,7%) hasilnya 49%. Artinya di batas bawah, jawaban "cukup" lebih sering salah daripada benar.
Cara menutup: tulis "sekitar 49 sampai 82%".

#### M5. Ringkasan [7] terlalu mutlak [salah, kecil]
Lokasi: Celah penelitian. "Mereka tidak menjadi lebih hati-hati saat buktinya hilang [7]. Pemandangannya simulasi, dan modelnya bukan yang kupakai."
Pertanyaan penguji: "Bukankah mereka juga memeriksa foto nyata?"
Kenapa berbahaya: Sumbernya menulis "do not reliably become more cautious", dan kehati-hatian naik "only weakly and inconsistently". Ada juga pemeriksaan pada 35 pasang benda di foto nyata, walau hanya untuk soal sudut pandang.
Cara menutup: tulis "tidak selalu menjadi lebih hati-hati" dan "sebagian besar simulasi".

#### M6. Panjang area dipendekkan setelah melihat foto [bisa diserang]
Lokasi: Arti "cukup". "Panjangnya mengikuti sisi dudukan [2] dan daerah kerja penolong [4]."
Pertanyaan penguji: "Daerah kerja di [4] mulai 50 cm di belakang ujung kloset. Kenapa punyamu 40?"
Kenapa berbahaya: `ATURAN.md` mencatat areanya diganti sesudah melihat foto calon. Alasannya masuk akal dan terjadi sebelum AI ditanya, tetapi naskahnya diam.
Cara menutup: sebut perubahan itu dalam satu kalimat, beserta alasannya.

#### M7. Pemeriksa hanya melihat satu sisi, di kotak buatan mesin [bisa diserang]
Lokasi: Data dan kunci. "pemeriksa melihat kotak 60 x 70 cm di foto tanpa tahu jawaban mesin"
Pertanyaan penguji: "Kalau letak kloset di model 3D meleset, bukankah pemeriksamu ikut meleset?"
Kenapa berbahaya: Kotaknya digambar dari letak kloset menurut mesin, di sisi yang dipilih mesin. Jadi keduanya tidak sepenuhnya terpisah, dan sisi lain tidak diperiksa manusia. Semua 5 selisih selain kaca ada di jebakan (5 dari 20): mesin bilang terhalang, manusia bilang kosong.
Cara menutup: minta pemeriksa menilai kedua sisi, dan sebut ketergantungan ini di batasan.

#### M8. Pembanding Depth Anything V2 belum bisa diulang [bisa diserang]
Lokasi: Metode. "pengukuran jarak dari satu foto dengan Depth Anything V2"
Pertanyaan penguji: "Dari peta kedalaman ke jawaban 'cukup', langkahnya apa?"
Kenapa berbahaya: Belum ditulis versi yang memberi ukuran meter, cara menemukan kloset dan lantai, dan kapan ia menjawab ragu. Kalau dirakit asal, pembandingnya kalah karena rakitannya.
Cara menutup: tulis langkahnya sebelum data dibuka, dan coba dulu di foto uji 5.

#### M9. Versi model uji awal tidak tercatat [bisa diserang]
Lokasi: Metode. "Versi model dan pertanyaannya disimpan."
Pertanyaan penguji: "Opus yang mana?"
Kenapa berbahaya: Aku tidak menemukan nomor versi di berkas uji 5, jadi angka uji awal tidak bisa diulang orang lain. Hash `skor5.py` di repo juga berbeda dari yang dibekukan. README menjelaskannya sebagai penyesuaian lokasi folder di skrip, dan hasilnya tetap sama saat kujalankan.
Cara menutup: catat versi, tanggal, dan pengaturan untuk uji utama. Akui untuk uji awal.

#### M10. Hubungan dengan spina bifida baru sebatas alasan [bisa diserang]
Lokasi: Masalahnya. "Penyandang SB sendiri belum kutanya."
Pertanyaan penguji: "Apa buktinya hasil ini berguna bagi mereka?"
Kenapa berbahaya: 85% itu tentang kebutuhan kateter, bukan tentang butuh penolong di samping kloset. Lebar 60 cm datang dari perawatan lansia. Keputusan untuk tidak mewawancarai sudah final, jadi klaim manfaatnya yang harus dikecilkan.
Cara menutup: tulis "berpotensi relevan bagi", jangan "berguna bagi" atau "membantu".

#### M11. Dari 42 yang sepakat ke 41 yang dipakai tidak dijelaskan [salah, kecil]
Lokasi: Hasil uji awal. "50 diperiksa manusia, 41 dipakai"
Pertanyaan penguji: "Sepakatnya 42. Yang satu ke mana?"
Kenapa berbahaya: Satu jebakan (t423306) disepakati tetapi tidak dipakai karena jatahnya 14. Itu sah menurut `ATURAN.md`, tetapi tampak seperti foto yang disembunyikan.
Cara menutup: tambahkan "satu jebakan melebihi jatah 14". Kedua model menjawab ragu di foto itu, jadi hasilnya tidak berubah.

## Bisakah RQ-nya dijalankan?

| | Kasus yang realistis | Bisa menjawab pertanyaannya? |
|---|---|---|
| RQ1 | Sekitar 100 terhalang yang baru (62 sampai 136), 0 atau 1 jebakan baru | Bisa, kalau syarat lulusnya dibetulkan (S1) dan batasnya mengikuti jumlah kasus (S2). Tidak bisa untuk kasus sulit. |
| RQ2 | Sekitar 11 berkaca sebelum foto disaring, taksiran kasar | Belum. Tidak ada kunci dan pembanding (S5). Layak sebagai studi kasus. |
| RQ3 | Sekitar 31 pasang (16 cukup dan 15 jebakan yang disepakati), mungkin 35 | Bisa, kalau "terlihat" didefinisikan ulang (S6). Dengan 31 pasang, peluang menemukan efeknya 73% kalau 35% foto berbalik menjadi ragu dan 5% sebaliknya. Kalau yang berbalik 25% dan 5%, hanya 43%. Berapa kamar mandi yang punya foto buruk belum dicek. |

Taksiran RQ1 bertumpu pada 21 kamar mandi sempit di uji 5. Aku tidak mengambil bingkai baru dari video.

## Pengecekan angka

Dihitung dengan skrip sendiri dari `kunci6.json`, `ukuran.jsonl`, jawaban AI, dan jawaban pemeriksa.

| Angka di versi 6 | Hasil hitung ulang | Status |
|---|---|---|
| 22 cukup, 281 terhalang, 61 ragu, 35 kurang rekaman | 22, 281, 61, 35 (jumlah 399) | Cocok dengan skrip. Tidak cocok dengan aturan tertulis (S10) |
| 303 lolos | 22 + 281 = 303 | Cocok |
| 6 sampai 22% dari 388 | 5,7 sampai 21,9% dari 388 | Cocok |
| Opus salah 0 dari 25, batas atas 13% | 0 dan 0 dari 25, batas 13,3% (Wilson) atau 13,7% (eksak) | Cocok |
| Sonnet salah 1 dari 25, batas atas 20% | 1 dan 1 dari 25, batas 19,5% atau 20,4% | Cocok |
| Opus mengenali 13 dan 12 dari 16 | 13 dan 12 dari 16 | Cocok |
| Sonnet mengenali 12 dari 16 | 12 dan 12 dari 16 | Cocok |
| Sepakat 42 dari 49, kappa 0,70 | 42 dari 49, kappa 0,703 | Cocok |
| Alur 64, 54, 50, 41 | 64, 54, 50, 41 | Cocok. Selisih 42 ke 41 tidak dijelaskan (M11) |
| Jebakan 27 | 27 (26 tanpa kembaran) | Cocok |
| Jebakan "sebagian pernah dipakai" | 26 dari 27 sudah dipakai atau dilihat | **Menyesatkan** |
| Paling banyak 5 dari 114 | Batas 9,9%. Dengan 6 salah menjadi 11% | Cocok |
| Minimal 114 kasus baru | Sekitar 100 yang realistis | **Kemungkinan tidak tercapai** |
| 51 sampai 82% | 49 sampai 82% dengan angka asli, 50,5 sampai 81,9% dengan 6 dan 22% | **Batas bawahnya meleset 2 poin** |
| 22 yang cukup, semuanya sudah terpakai | 16 yang lolos semua syarat, 2 belum pernah dinilai AI | **Tidak cocok** |
| Minimal 6 foto berubah searah | p = 0,031 | Cocok |
| 57 cm, 46 cm, 76 cm | 57, 46, 76 cm | Cocok |

Catatan: `prevalensi5.py` mencetak 3 sampai 7% untuk arti ketat 60 cm. Itu definisi lama. Angka 6 sampai 22% keluar dari `kunci6.py`. Pembaca repo bisa bingung, jadi sebaiknya diberi keterangan.

## Pengecekan sumber

| Sumber | Yang dibaca | Hasil |
|---|---|---|
| [1] | Teks penuh lewat PubMed Central, [DOI](https://doi.org/10.3390/ijerph20126079) | Cocok. 85% mencakup kateter sementara dan menetap. Soal bilik sempit dan penolong memang tertulis. |
| [2] | Teks laporan yang tersedia | Cocok. 24 inci antara penghalang dan sisi dudukan, sebagai rekomendasi sementara karena datanya kurang. |
| [3] | Abstrak | Angkanya cocok, tetapi temuan yang berlawanan tidak disebut (S8). |
| [4] | Teks penuh | Cocok. Pasiennya diperankan mahasiswa, dan ini belum disebut. |
| [5] | Teks penuh, dicari kata kuncinya | Cocok. Peserta ingin menilai beberapa penginapan lebih cepat. Contohnya juga foto kamar mandi penginapan. |
| [6] | Teks penuh, dibaca sebagian | Cocok. Temuan yang relevan belum disebut: semua model menaksir lebar terlalu besar, arah yang sama dengan salah bilang "cukup". |
| [7] | Teks penuh, dibaca sebagian | Sebagian besar cocok, terlalu mutlak (M5). |
| [8] | Abstrak | Cocok. |
| [9] | Abstrak | Cocok. |
| [10] | Tabel data latih | Cocok. ARKitScenes tidak ada di 13 kumpulan data itu. |
| [11] | Tidak dicek ulang | Tidak dinilai. |
| [12] | Abstrak | Cocok. Penolong memakai ruang di depan kloset. |
| Lisensi ARKitScenes | Berkas LICENSE di GitHub | Cocok. Boleh dipakai, diubah, dan dibagikan untuk tujuan nonkomersial. |

OpenAlex tidak menandai [1], [3], [4], [5], [9], dan [12] sebagai makalah yang ditarik.

## Pencarian makalah pembunuh

**Hasil: tidak ketemu makalah yang menggugurkan kebaruannya.** Yang paling dekat:

| Karya | Nomor | Kenapa dekat | Kenapa belum menggugurkan |
|---|---|---|---|
| CapNav | arXiv 2602.18424 | 13 model, ruangan nyata, kursi roda, gagal menilai ruang sempit | Video dan rute, bukan satu foto dan sisi kloset |
| Evaluasi AI umum untuk foto lokasi jatuh di rumah | DOI 10.3130/aijt.32.805 | Foto rumah, ruang sulit dikenali di toilet dan kamar mandi | Mencari penyebab jatuh, bukan mengukur ruang |
| SAFE-Home | DOI 10.60284/0002000290 | 140 foto rumah, GPT-4o, tiga ulangan, dibanding ahli fisioterapi | Bahaya jatuh, dan rumahnya tiruan |
| VB | arXiv 2603.06680 | Menguji kapan AI harus menolak menjawab dari satu foto | Bukan ukuran atau aksesibilitas. Dekat dengan RQ3 |
| MAP | arXiv 2608.28384 | Memeriksa klaim aksesibilitas tempat nyata dari bukti gambar | Tidak mengukur ruang |
| BathMap | DOI 10.1145/3797867.3841228 | Pemindaian aksesibilitas kamar mandi kampus dengan bantuan AI | Rancangan alat, bukan uji ketepatan |
| PASS-VLN | arXiv 2610.22812 | Muat atau tidaknya badan dengan lebar tertentu | Robot, bukan foto toilet |

Satu hal lagi perlu dicek: hasil pencarian web menyebut uji klinis NCT06962696, yang membandingkan GPT-4o dengan terapis okupasi pada foto rumah termasuk kamar mandi. Halaman registrasinya tidak bisa kubuka.

Kueri yang dicoba:
- OpenAlex: "toilet clearance single image vision-language model accessibility"; "bathroom accessibility assessment photo multimodal large language model"; "caregiver space beside toilet image-based measurement"; "wheelchair accessible toilet image detection deep learning"; "home bathroom accessibility computer vision smartphone photo grab bar toilet"; "glass shower door detection vision language model obstacle"; "GPT-4o occupational therapist home environment assessment photos older adults"; "multimodal large language model home hazard fall risk photo bathroom"; "vision-language model metric distance estimation indoor single image threshold decision accessibility"; "vision language model bathroom toilet accessibility ADA compliance image evaluation"; "monocular depth estimation doorway width wheelchair accessibility indoor image"; "トイレ 介助 スペース 画像 AI 判定"; "汎用AI 室内写真 浴室 トイレ 空間認識"; "卫生间 无障碍 图像 大模型 评估"; "aksesibilitas toilet penyandang disabilitas citra deep learning".
- arXiv: 22 gabungan kata, di antaranya toilet, bathroom, wheelchair, clearance, glass, abstain, dan "home environment" dengan "vision-language" atau "language model".
- Web: empat kueri tentang ruang samping kloset, penilaian rumah oleh AI, kaca, dan foto hotel.
- Karya yang mengutip Accessibility Scout, RASSAR, dan CapNav di OpenAlex juga ditelusuri.

Batasnya: Google Scholar, Garuda, dan CNKI tidak dibuka. Kueri Mandarin dan Indonesia di OpenAlex hampir tidak memberi hasil yang relevan, jadi literatur dua bahasa itu belum benar-benar terperiksa.

## Frascati

| Kriteria | Nilai | Alasan |
|---|---|---|
| Baru | Cukup | Belum ada yang menguji keputusan ini. Tetapi kelemahan AI pada ruang sempit sudah diketahui dari CapNav, jadi yang baru adalah tempat dan ukurannya. |
| Kreatif | Cukup | Mencari kaca lebih dulu dan foto berpasangan adalah gagasan sendiri. Alatnya sudah ada. |
| Tidak pasti hasilnya | RQ2 dan RQ3 terpenuhi, RQ1 lemah | Dengan kasus semudah itu dan uji awal 0 dari 25, kelulusan RQ1 bisa ditebak. |
| Sistematis | Belum penuh | Jejak dan penguncian aturannya kuat untuk S1. Aturan kunci yang tertulis berbeda dari skrip (S10). |
| Bisa diulang | Belum penuh | Data dan skrip terbuka. Versi model, syarat foto, dan langkah pembanding belum ditulis. |

Kesimpulan: ini riset, bukan sekadar membuat aplikasi. Untuk skripsi S1 sudah cukup setelah perbaikan. Untuk artikel jurnal, S2, S3, dan S7 yang akan paling banyak ditanyakan.

## Tiga yang paling berbahaya

1. **S1**: aturan lulusnya meloloskan AI yang selalu menjawab "tidak".
2. **S7**: saringan "harus sepakat" membuang foto berkaca, sehingga 2 dari 28 salah tampil sebagai 0 dari 25.
3. **S2**: kasus barunya sekitar 100, bukan 114, dan jebakan barunya praktis nol.

## Kalimat klaim yang aman

| Sekarang | Versi aman |
|---|---|
| "Penelitian ini mengukur apakah saringan itu cukup aman" | "Penelitian ini mengukur seberapa sering AI salah meloloskan kamar mandi yang lantai sampingnya terhalang, pada foto yang memperlihatkan lantainya dengan baik." |
| "Opus salah bilang "cukup" 0 dari 25" | "Opus salah 0 dari 25 pada foto yang disepakati mesin dan pemeriksa, dan 2 dari 28 kalau semua foto yang terhalang menurut pemeriksa dihitung, termasuk dua yang berkaca." |
| "petugas paling menyukai kloset yang titik tengahnya 76 cm dari dinding [3]" | "Petugas paling menyukai susunan terbesar yang diuji, dengan titik tengah 76 cm dari dinding dan dua pegangan lipat, walaupun pemindahan terlihat aman di semua susunan [3]." |
| "belum ada yang menguji keputusan "cukup atau tidak" untuk ruang penolong di samping kloset" | "Kelemahan AI menilai ruang sempit sudah ditunjukkan untuk rute dalam ruangan (CapNav). Sejauh pencarianku, belum ada yang mengukurnya untuk ruang penolong di samping kloset dari satu foto." |
| "Kaca tidak terbaca pemindai" | "Kaca sering tidak terbaca pemindai. Di uji awal, dua kamar mandi yang terhalang kaca disebut cukup oleh mesin." |
| "jawaban "cukup" di rumah biasa hanya benar sekitar 51 sampai 82%" | "Kalau AI salah 5% dan mengenali 80%, jawaban "cukup" benar sekitar 49 sampai 82%. Kalau salahnya 10%, tepat di batas lulus, hanya 33 sampai 69%." |
| Kalau RQ1 lulus nanti | "Pada kamar mandi rumah di ARKitScenes dengan foto yang jelas, salah bilang 'cukup' berada di bawah 10%. Ini belum terbukti untuk kasus sulit, kaca, toilet umum, atau foto seadanya." |
