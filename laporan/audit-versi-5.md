# Audit 6: Ide 4 versi 5, "Cukupkah ruang di samping kloset?"
Tanggal 23 Desember 2026. Mode audit tertulis (`penguji`) ditambah lima kriteria Frascati.
Yang diuji: `/home/user/hasil/ide4_v5.md` dan `/home/user/hasil/uji3.md`. Sasaran: skripsi S1 atau artikel jurnal informatika yang berguna bagi komunitas spina bifida (SB).

Catatan kejujuran: aku AI yang sama dengan model utama yang diuji di uji 3. Audit 1 sampai 5 dan ringkasannya tidak kubaca. Tanda "ruangan sama" di bawah kunilai dengan mata dari fotonya.

## Putusan
**Belum siap** untuk dikunci sebagai penelitian utama. Idenya layak diteruskan, dan skor AI di laporan memang benar. Yang belum kuat adalah kunci jawaban di dekat batas dan arti kata "cukup". Dua-duanya bisa ditutup dengan data yang sudah ada.

## Yang tahan uji
- Semua skor di `uji3.md` keluar persis sama saat `skor3.py` dijalankan ulang.
- Hash aturan, pertanyaan, kunci, peta, dan skrip skor cocok dengan `beku_ai3.txt`.
- Titik taksiran salah "cukup" Opus tetap di bawah 10% dengan kunci apa pun yang kucoba: 0 sampai 7% di ulangan 1, dan 0 sampai 9,3% di ulangan 2.
- Pemeriksa tidak asal setuju. Dari 16 foto yang garisnya salah gambar, tidak ada yang ia nilai pas.

## Temuan FATAL

### [FATAL] 1. Kunci di dekat batas lebih goyah daripada kesalahan yang mau diukur
Lokasi: Metode, "Kunci: diukur dari model 3D, lalu diperiksa manusia". Batasan, "Pada 36% kamar mandi, ukuran antar rekaman berbeda lebih dari 10 cm."

Pertanyaan penguji: "Batas salahmu 10%. Kalau kuncimu sendiri berubah jawaban di 16% kamar mandi, yang kamu ukur itu salahnya AI atau salahnya kunci?"

Kenapa berbahaya:
- Dari 374 kamar mandi yang punya dua rekaman atau lebih, keputusan "cukup" berubah antar rekaman pada 61 (16,3%) di batas 55 cm dan 59 (15,8%) di batas 75 cm.
- Khusus yang ukurannya 45 sampai 75 cm, keputusannya berubah pada 26 dari 63 (41%). Padahal RQ1 bertanya justru di daerah itu.
- Di sampel uji 3, 6 dari 35 kamar mandi (9 dari 70 keputusan) berubah kalau memakai rekaman lain.
- Contoh `t381652`: kuncinya 50,6 cm dan dinilai "pas", tetapi dua rekaman lain memberi 118 dan 119 cm.
- Pemeriksa hanya menyetujui garis yang sudah digambar, dan di putaran 1 ia juga melihat angkanya. Ia tidak mengukur sendiri. Di putaran 3 ada tiga foto berurutan yang dinilai dalam sekitar 1,5 detik (z04, z05, z06).
- Untuk ruang 75 cm ke atas, yang ia lihat hanya area 75 cm. Angka seperti 98 atau 317 cm tidak pernah ia periksa, padahal dipakai menghitung galat.

Cara menutup (perbaiki rancangan):
- Pakai semua rekaman. Kalau keputusannya tidak sama di semua rekaman, kamar mandi itu masuk kelompok "kunci tidak pasti" dan dilaporkan terpisah.
- Dua pemeriksa menandai sendiri ujung ruangnya tanpa melihat garis dan angka, lalu selisih antar pemeriksa dilaporkan dalam cm.
- Sisipkan beberapa garis yang sengaja digeser 15 sampai 20 cm untuk mengukur ketelitian pemeriksa.

### [FATAL] 2. "Cukup" di kunci tidak sama dengan "cukup" di sumber batasnya
Lokasi: Metode, "potongan lantai sepanjang 50 cm yang paling lapang", "Daerah carinya mengikuti percobaan [8]", dan "Batas yang diuji 55 cm (di bawahnya sulit) dan 75 cm (leluasa)."

Pertanyaan penguji: "Batasnya kamu ambil dari percobaan yang dindingnya digeser penuh. Kenapa kamu pakai untuk potongan 50 cm?"

Kenapa berbahaya:
- Di [8], lebar 90, 110, dan 130 cm diperoleh dengan menggeser dinding di sepanjang ruang. Daerah kerja penolong untuk pemindahan kira-kira 80 cm panjangnya (300 sampai 1100 mm dari dinding belakang). Jadi angka panjang sebenarnya ada di sumber, dan bukan 50 cm.
- Definisi 50 cm melipatduakan yang "cukup". Pada 389 kamar mandi yang punya kedua ukuran, yang mencapai 55 cm naik dari 17% ke 37%, dan yang mencapai 75 cm naik dari 11% ke 27%.
- Di uji 3, 19 dari 31 kasus "cukup" baru menjadi cukup karena definisinya diganti. Kalau kunci memakai lajur penuh seperti di sumber, jawaban "cukup" Opus salah pada 14 dari 58 kasus. Ini bukan salah AI, karena pertanyaannya memakai definisi 50 cm. Tetapi ini berarti kuncinya sendiri bisa menyebut "cukup" untuk ruang yang menurut sumbernya belum tentu cukup.
- [8] juga mensyaratkan panjang ruang 150 sampai 180 cm. Dari 101 kamar mandi yang sampingnya 75 cm ke atas dan ruang depannya terukur, hanya 38 yang depannya 100 cm atau lebih.
- Penggantian definisi mengikuti penilaian satu pemeriksa, bukan orang yang pernah dibantu atau membantu di kloset.

Cara menutup (pilih satu):
- Jadikan lajur penuh dari [8] sebagai kunci utama, lalu definisi 50 cm sebagai analisis kepekaan.
- Atau ganti nama ukurannya menjadi "lebar tempat berdiri 50 cm", dan jangan memakai kata "cukup untuk dibantu" sebelum penyandang SB atau pendamping membenarkan definisinya.

## Temuan SERIUS

### [SERIUS] 3. Satu kamar mandi masuk dua kali, dan putusan Sonnet bergantung padanya
Lokasi: uji 3, "35 kamar mandi baru". Metode, "unitnya kamar mandi".

Pertanyaan penguji: "Kamu yakin 35 foto ini 35 kamar mandi berbeda?"

Kenapa berbahaya:
- `t423956` dan `t423964` adalah ruangan yang sama: ubin, keset, bak, lemari, dan klosetnya identik. Kuncinya 42,6 dan 17,1 cm, dan rekaman lain dari ruangan ini memberi 206 cm.
- Satu-satunya salah Opus dan 2 dari 4 salah Sonnet terjadi di ruangan ini.
- Kalau `t423956` dibuang, Sonnet salah 2 dari 37 (5,4%) dan lolos semua syarat. Kalau `t423964` yang dibuang, Sonnet 4 dari 37 (10,8%) dan tetap gagal. Di ulangan 2 ia tetap gagal, mana pun yang dibuang.
- Kembaran lain (`t434869`) dulu dibuang dengan alasan yang sama, jadi aturannya belum diterapkan merata.
- Beda Opus dan Sonnet (1 lawan 4 dari 39) juga belum berarti secara statistik (Fisher p = 0,36).

Cara menutup: cari kembaran di seluruh 399 kamar mandi sebelum sampel dipilih, lalu hapus kalimat yang membandingkan kedua model.

### [SERIUS] 4. Penyaringan foto tidak dilaporkan, dan membuat soalnya lebih mudah
Lokasi: "35 kamar mandi baru yang kuncinya sudah dinilai cocok oleh pemeriksa manusia."

Pertanyaan penguji: "Yang tidak cocok ke mana?"

Kenapa berbahaya:
- Alurnya 71 calon, 62 punya foto yang layak, 35 dipakai. `ATURAN.md` berjanji melaporkan jumlah dan alasannya, tetapi v5 dan `uji3.md` tidak memuatnya.
- Yang tersisa adalah foto yang kuncinya terlihat masuk akal di foto itu juga. Foto yang membingungkan manusia ikut hilang, padahal di situlah AI mungkin paling sering salah.
- `t482325` dan `t382840` pernah dibuang di uji 2 karena "kunci bertentangan dengan foto". Di uji 3 keduanya masuk lagi dengan ukuran yang hampir sama, sekitar 62 cm.

Cara menutup: tampilkan bagan alur sampel, jalankan AI juga pada foto yang dibuang, dan laporkan hasilnya terpisah.

### [SERIUS] 5. "Meleset 4 cm" bergantung pada pembatasan 100 cm yang tidak disebut
Lokasi: "Separuh taksirannya meleset 4 cm atau kurang."

Pertanyaan penguji: "Ruang 317 cm yang ditebak 150 kamu hitung meleset berapa?" Jawabannya nol.

Kenapa berbahaya:
- Skrip skor memotong semua ukuran di 100 cm. Akibatnya 9 dari 35 foto punya galat nol.
- Tanpa pemotongan, nilai tengah galat Opus 6,7 cm di ulangan 1 dan 10,6 cm di ulangan 2.
- Pada 23 kamar mandi di bawah 75 cm, Opus meleset 10,7 cm dan tebakan nilai tengah 12,4 cm (p = 0,52). Jadi belum ada bukti Opus mengukur lebih baik daripada menebak di ruang sempit. Yang terbukti, ia bisa membedakan ruang lapang dari ruang sempit.

Cara menutup: sebutkan pemotongannya, dan laporkan galat terpisah untuk ruang di bawah 75 cm.

### [SERIUS] 6. Janji utama ide ini, menolak ketika foto tidak cukup, belum punya bukti di v5
Lokasi: kalimat pembuka, "apakah AI menolak menjawab ketika fotonya tidak cukup", dan RQ2.

Pertanyaan penguji: "Di uji ketiga, foto mana yang tidak cukup?" Tidak ada. Semua foto dipilih karena areanya terlihat.

Kenapa berbahaya:
- Rencana "satu yang tidak, termasuk yang sempit" sudah pernah dicoba di uji 2, lalu dibatalkan karena "pada ruang sempit dinding sampingnya tetap terlihat". v5 tidak menyebut kesulitan ini.
- "Tidak terlihat" belum punya ukuran di v5.

Cara menutup: tetapkan ukurannya, misalnya paling banyak 25% titik lantai terlihat seperti di uji 2, dan batasi RQ2 pada ruang sedang dan lapang. Uji 2 punya data berpasangan yang bisa dipakai sebagai petunjuk awal: pada 16 kamar mandi, jawaban ragu Opus naik dari 7 menjadi 23 dari 32, dan Sonnet dari 14 menjadi 22. Hitungan ragu ini tidak bergantung pada kunci yang bermasalah.

### [SERIUS] 7. Makalah terdekat belum dikutip, jadi celahnya terlihat lebih lebar dari sebenarnya
Lokasi: "Sejauh pencarianku, belum ada yang menguji ruang samping kloset dari satu foto terhadap ukuran 3D, dengan pilihan menolak menjawab."

Pertanyaan penguji: "Selain klosetnya, apa yang baru?"

Kenapa berbahaya: aku tidak menemukan makalah yang mengerjakan hal persis sama, jadi kalimatnya belum terbantah. Tetapi tiap bagiannya sudah ada yang mengerjakan:
- arXiv 2605.30557 (2026), "Seeing Isn't Knowing". Delapan model diuji apakah tahu kapan tidak bisa menjawab soal ruang karena tertutup atau salah sudut. Ini inti RQ2, dengan ruangan simulasi. **Belum dikutip.**
- arXiv 2609.17882 (2026), sumber [4]. Lebar trotoar dari foto dibandingkan ukuran lapangan, dengan rentang ketidakpastian. Yang dekat batas aturan tetap tidak bisa diputuskan. v5 hanya menyebutnya "menaksir lebar trotoar".
- MM-Spatial (ICCV 2025), doi.org/10.1109/iccv51701.2025.00694. Jarak dan ukuran benda dalam satuan meter, termasuk dari satu foto, dengan data turunan ARKitScenes. Muncul di hasil pencarian lama, tetapi tidak dikutip.
- RASSAR (CHI 2024), doi.org/10.1145/3613904.3642140. Memeriksa aksesibilitas rumah dengan LiDAR ponsel. Juga muncul di pencarian lama dan tidak dikutip. Ini jalan lain yang akan ditanyakan penguji.

Cara menutup: kutip keempatnya, lalu persempit kebaruannya ke keputusan "cukup atau tidak" di dekat batas pada foto kamar mandi nyata.

### [SERIUS] 8. Isi sumber [8] tercampur
Lokasi: "Percobaan dengan 10 perawat ... pada 110 cm sulit, dan pada 130 cm leluasa."

Pertanyaan penguji: "Itu untuk satu penolong atau dua?"

Kenapa berbahaya:
- Untuk satu penolong, sumbernya menulis tidak bisa pada 90 cm ke bawah, sulit pada **100** cm ke bawah, dan aman pada 130 cm ke atas.
- Untuk dua penolong, sulitnya 110 cm ke bawah, tetapi 110 cm **juga** ditulis sebagai ukuran aman. v5 mengambil "110 sulit" dari dua penolong dan "130 leluasa" dari satu penolong.
- Akibatnya batas 55 cm tidak punya dasar yang jelas untuk satu penolong. Kalau mengikuti sumber, batas sulitnya sekitar 46 cm.
- Pesertanya petugas perawatan lansia (介護職員), bukan perawat.

Cara menutup: pilih satu skenario, lalu tulis cara menghitungnya: lebar dikurangi 35 cm (dinding ke tengah kloset), dikurangi setengah lebar kloset.

### [SERIUS] 9. Jumlah kasus dan rencana analisis belum bisa menjawab RQ1 dan RQ3
Lokasi: "Minimal 54 kasus 'tidak cukup'", "misalnya 1 salah dari 54 atau 5 dari 114", dan "Dengan definisi ini ada 65."

Pertanyaan penguji: "Kalau AI-nya memang sebagus di uji awal, berapa peluang rancanganmu meloloskannya?"

Kenapa berbahaya:
- Dengan 54 kasus dan salah 2,6% per keputusan, peluang lolos hanya 60%. Dengan 4,3% per kamar mandi, 31%. Dengan 114 kasus, 93% dan 62%.
- Dari 65 kamar mandi dekat batas, tinggal 32 yang belum tersentuh uji 1 sampai 3. Yang "tidak cukup" dengan kurang paling banyak 10 cm tinggal 20, sebelum penyaringan foto.
- RQ1 meminta seberapa cepat kesalahan naik. Opus tidak pernah salah "cukup" di dekat batas, tetapi itu hanya 7 kasus, jadi batas atasnya masih 35%. Satu-satunya salah justru jauh dari batas.
- RQ3 memeriksa tiga pengaruh dengan mungkin 1 sampai 5 kesalahan, dan analisisnya belum ditulis.

Cara menutup: pakai 114 kasus atau lebih, ubah hasil utama RQ1 dan RQ3 menjadi galat cm dan jawaban ragu, dan tulis model analisisnya sebelum mendaftar di OSF.

### [SERIUS] 10. Pembanding Depth Pro pernah dilatih dengan ARKitScenes, dan syarat gugur belum diuji
Lokasi: "pengukuran kedalaman dari satu foto (Depth Pro [6])" dan "Kalau orang awam sama baiknya dengan AI, ide ini gugur."

Pertanyaan penguji: "Pembandingmu sudah pernah melihat data ujimu. Adil?"

Kenapa berbahaya:
- Lampiran makalah Depth Pro memasukkan ARKitScenes sebagai data latih, dan makalah MM-Spatial juga mencatatnya.
- Data ini juga dipakai banyak model bahasa-gambar. Apakah Opus dan Sonnet pernah melihatnya tidak diketahui, dan v5 tidak menyebutnya.
- Uji orang awam murah dan bisa menggugurkan seluruh ide, tetapi belum dijalankan.

Cara menutup: jalankan 10 orang awam pada 35 foto yang sama lebih dulu. Ganti atau tambah model kedalaman yang tidak dilatih dengan ARKitScenes, dan tulis kemungkinan data bocor sebagai batasan.

### [SERIUS] 11. Manfaat bagi komunitas SB masih dugaan
Lokasi: "Penyandang SB sendiri belum ditanya apakah mereka memutuskan dari foto."

Pertanyaan penguji: "Siapa penyandang SB yang akan memakai ini, dan untuk keputusan apa?"

Kenapa berbahaya:
- [1] membahas toilet **umum**, sedangkan datanya kamar mandi **rumah**.
- Batasnya soal memindahkan orang dari kursi roda dengan pendamping. Angka 85% soal kateter tidak menunjukkan berapa yang butuh pendamping seperti itu.
- Percobaan asalnya memakai mahasiswa yang berperan sebagai lansia.

Cara menutup: wawancara 3 sampai 5 orang dilakukan **sebelum** definisi dan batas dikunci, dengan izin etik kampus. Tanyakan juga apakah kesalahan "cukup" memang yang paling merugikan. Satu sumber yang lebih dekat untuk dibaca: studi mahasiswa dengan disabilitas fisik tentang kamar mandi kampus (2024), doi.org/10.3389/fped.2024.1397229. Isinya belum kubaca.

## Temuan MINOR
### [MINOR] 12. Angka 36%
"Pada 36% kamar mandi" kuhitung 140 dari 374, atau 37,4%. Kalau ukuran dibatasi 150 cm, 35,6%. Penyebutnya 374 kamar mandi yang punya dua rekaman atau lebih, bukan 399. Tutup dengan memperbaiki angka dan menulis penyebutnya.

### [MINOR] 13. AI menguji AI yang sama
Area di tiap foto dipilih AI, dan model yang diuji juga AI yang sama. v5 mengakui bagian pertama saja. Tulis versi modelnya (`Opus (versi lengkap dihapus)` dan `Sonnet (versi lengkap dihapus)`), dan tambahkan satu model dari perusahaan lain.

### [MINOR] 14. "Termasuk kamar mandi Airbnb [3]"
Di makalahnya, kamar mandi Airbnb adalah contoh skenario pemakaian. Foto yang dievaluasi berasal dari Google Maps dan Yelp. Ganti dengan "termasuk toilet dan penginapan".

### [MINOR] 15. Pencarian belum bisa diulang
"25 kueri OpenAlex dariku dan 13 dari auditor" tidak disertai daftar kuerinya. Lampirkan.

### [MINOR] 16. Izin data dan etik
Foto berasal dari rumah orang dan dikirim ke layanan AI komersial. Lisensi ARKitScenes, izin etik untuk peserta awam dan SB, dan rencana menampilkan foto di naskah belum disebut.

### [MINOR] 17. Aturan berubah berkali-kali
Ada delapan catatan perubahan sebelum AI menjawab. Hash-nya hanya disimpan sendiri. Untuk penelitian utama, daftar di OSF sebelum memilih foto, bukan hanya sebelum uji.

## Pengecekan angka
| Klaim | Hitunganku | Cocok? |
|---|---|---|
| 39% dan 29% dari 399 | 39,3% dan 29,3% (nilai tengah antar rekaman) | ya |
| 65 kamar mandi 45 sampai 75 cm | 65, tetapi 33 sudah terpakai di uji 1 sampai 3 | ya, perlu catatan |
| 36% beda lebih dari 10 cm | 37,4% (140 dari 374) | tidak persis |
| Opus salah "cukup" 1 dari 39, batas atas 13% | sama (Wilson 13,2%; Clopper-Pearson 13,5%) | ya |
| Benar 44 dari 47 kalau yakin | sama | ya |
| Separuh meleset 4 cm atau kurang | nilai tengah 4,2 dengan pemotongan 100 cm; 6,7 tanpa | hanya dengan pemotongan |
| Sonnet 4 dari 39 (10,3%) | sama; 2 dari 37 kalau kembaran `t423956` dibuang | ya, tetapi rapuh |
| 7 kasus dekat batas, 6 ragu | sama | ya |
| 1 dari 54 dan 5 dari 114 di bawah 10% | batas atas 9,8% dan 9,9% | ya |
| 35 kamar mandi baru | 34 ruangan berbeda; 2 pernah dibuang di uji 2 | tidak |
| Setara ruang samping 36, 56, 76 cm | cocok kalau lebar kloset 38 cm | ya |
| Isi `uji3.md` lainnya (16/7/12, 39/31, 24 cm, 21%, 58 dan 51 dari 70, 5 dari 6) | sama | ya |

## Pengecekan sumber
| No | Ada? | Mendukung kalimatnya? |
|---|---|---|
| [1] | ya | ya untuk 85% dan bilik sempit; konteksnya toilet umum |
| [2] | ya, salinan lokal | ya, "at least 1000mm from the nearest wall" |
| [3] | ya | sebagian, lihat temuan 14 |
| [4] | ya | ya, tetapi bagian ketidakpastiannya tidak disebut |
| [5] | ya | ya menurut abstrak; sekarang juga terbit di CVPR 2026 |
| [6] | ya | ada, tetapi data latihnya memuat ARKitScenes |
| [7] | ya | ya |
| [8] | ya | tidak sepenuhnya, lihat temuan 8 |
| [9] | ya | ya, semua arah pemindahan memakai ruang depan |
| ARKitScenes | ya | ya |

Status ditarik sudah dicek di OpenAlex untuk [1], [3], [8], dan [9]: tidak ada yang ditarik. Belum terverifikasi: laman penerbit aslinya, karena doi.org tidak bisa dibuka dari sini.

[8] dan [9] kubaca dari teks hasil ekstraksi PDF berbahasa Jepang. Teks [9] agak rusak, jadi yang kucek hanya kalimat tentang ruang depan.

## Pencarian makalah pembunuh
Tiga belas kueri OpenAlex, enam kueri arXiv, dan enam pencarian web, ditambah 15 makalah yang mengutip Accessibility Scout. Hasilnya di `/home/user/audit/cari6/`. Tidak ada yang menguji ruang samping kloset dari satu foto terhadap ukuran 3D. Yang terdekat untuk idenya arXiv 2605.30557, dan yang terdekat untuk caranya arXiv 2609.17882. Dua lagi layak dibaca:
- BathMap (2026), doi.org/10.1145/3797867.3841228: pemetaan toilet kampus dengan pindaian berbantuan AI. Baru abstrak yang kubaca.
- MAP (2026), arXiv 2608.28384: uji AI untuk merencanakan kunjungan sesuai kebutuhan akses. Baru abstrak yang kubaca.

Google Scholar, Garuda, dan CNKI tidak kucoba.

## Lima kriteria Frascati
| Kriteria | Bukti | Status | Yang kurang |
|---|---|---|---|
| Novel | Belum ditemukan uji yang sama; bagian-bagiannya sudah ada | sebagian didukung | Kutip 2605.30557, MM-Spatial, dan RASSAR, lalu persempit klaim |
| Creative | Keputusan dekat batas dengan kesalahan yang tidak simetris, dan foto berpasangan | sebagian didukung | Alasan definisi 50 cm |
| Uncertain | Sonnet gagal, uji 1 gagal, dan hasil dekat batas belum diketahui | didukung | Tidak ada |
| Systematic | Aturan, hash, dan skrip ada | sebagian didukung | Kunci, kembaran, alur sampel, dan rencana analisis |
| Transferable/reproducible | Data terbuka dan skrip tersimpan | sebagian didukung | Daftar kueri, versi model, dan izin data |

Frascati basis: Chapter 2, §2.7, p. 47; §2.13, p. 48; §2.15, p. 48; §2.18, p. 49; §2.19, p. 49; §2.20, p. 50.

- Jenis: riset terapan (Frascati basis: Chapter 2, §2.29, p. 53).
- Kedalaman: penyelidikan empiris (S2 Informatics interpretation). Untuk S1 ini sudah lebih dari cukup.
- Status: Moderate research potential (S2 Informatics interpretation), dengan syarat dua temuan FATAL ditutup.

## Tiga yang paling berbahaya
1. Kunci berubah keputusan di 41% kamar mandi dekat batas, tepat di daerah yang ditanyakan RQ1.
2. Definisi 50 cm melipatduakan yang "cukup" dan tidak sesuai dengan percobaan asal batasnya.
3. Satu ruangan yang terhitung dua kali menentukan lolos atau gagalnya Sonnet.

## Kalimat klaim yang aman
- Status: "Uji awal menunjukkan Opus jarang salah bilang 'cukup' pada foto yang sudah disaring. Kunci di dekat batas dan definisinya masih harus diperkuat."
- Hasil Opus: "Pada 35 foto dari 34 kamar mandi, Opus salah bilang 'cukup' 1 dari 39 keputusan (batas atas 95%: 13%). Satu kesalahan itu ada di ruangan yang kuncinya sendiri tidak konsisten."
- Ketepatan: "Dengan ukuran dibatasi 100 cm, separuh taksiran Opus meleset sekitar 4 cm. Pada ruang di bawah 75 cm, ia belum terbukti lebih baik daripada menebak nilai tengah."
- Dekat batas: "Pada 7 kasus yang kurangnya 10 cm atau kurang, Opus tidak pernah bilang 'cukup', dan lebih sering ragu. Sampelnya terlalu kecil untuk disimpulkan."
- Sonnet: "Sonnet salah 4 dari 39. Hasil lolosnya bergantung pada satu kamar mandi yang terhitung dua kali."
- Celah: "Penelitian terdahulu sudah menguji taksiran lebar trotoar dan kemampuan AI menolak soal ruang. Sejauh pencarian kami, belum ada yang menguji keputusan cukup atau tidaknya ruang di samping kloset dari satu foto kamar mandi nyata."
- Dasar batas: "Untuk satu penolong, percobaan di Jepang menemukan pemindahan tidak bisa dilakukan pada lebar 90 cm ke bawah, sulit pada 100 cm ke bawah, dan aman mulai 130 cm, dengan panjang ruang yang juga cukup."
- Manfaat: "Hasilnya mungkin berguna bagi penyandang SB yang dibantu berpindah ke kloset. Kebutuhan itu belum ditanyakan langsung kepada mereka."

## Urutan perbaikan yang kusarankan
1. Wawancara 3 sampai 5 orang tentang definisi dan batas.
2. Kunci definisi, lalu ukur ulang memakai semua rekaman dan buang kembaran.
3. Uji 10 orang awam pada 35 foto yang sudah ada. Kalau mereka sama baiknya dengan AI, berhenti di sini.
4. Tulis rencana analisis per RQ, daftarkan di OSF, baru pilih foto.
