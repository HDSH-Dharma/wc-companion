# Audit 5: Ide 4 versi 3, "Cukupkah ruang di samping kloset?"

Tanggal: 23 Desember 2026. Yang diuji: `/home/user/hasil/ide4_v3.md`. Sasaran: skripsi atau artikel jurnal informatika yang berguna bagi komunitas spina bifida (SB).

Catatan soal penilainya:
- Aku juga AI, satu keluarga dengan model yang diuji dan dengan pemeriksa kuncinya. Jadi audit ini bukan pengganti penguji manusia.
- Audit 1 sampai 4 tidak kubuka. Draf versi lama (`ide4.md`, `ide4_v1b.md`, `ide4_v2.md`) kubuka hanya untuk mengecek sitasi mana yang hilang.

## Putusan

**Belum siap.** Angka di drafnya jujur dan cocok dengan data mentah. Masalahnya ada di alat ukurnya: kunci jawaban belum bisa dipercaya, dan angka utamanya diambil dari kasus yang mudah saja. Keduanya bisa diperbaiki tanpa ganti topik.

## 1. Hitung ulang dari data mentah

### Yang cocok

| Klaim di draf | Hitunganku | Cocok? |
|---|---|---|
| 385 kamar mandi, 19% punya 55 cm, 9% punya 100 cm | 385; 74 (19,2%); 36 (9,4%) | Ya, tetapi hanya untuk sisi yang lebih lega (lihat S3) |
| Rekaman ulang beda sekitar 3 cm, 23% beda >10 cm | tengah 2,9 cm; 82 dari 361 (22,7%) | Ya |
| Opus salah bilang "cukup" 1 dari 37, batas atas 14% | 1 dari 37; 14% | Ya |
| Kalau yakin benar 50 dari 54; dikenali 20 dari 27 | sama | Ya |
| Galat 20 cm; tanpa foto 51; nilai tengah 47 | 20 / 51 / 47 | Ya |
| Kamar mandi lega kurang 37 cm | -37 cm (8 kamar mandi) | Ya |
| Sonnet 0 dari 37, mengenali 14 dari 27 | sama | Ya |
| Kunci 10 cm: 8 dari 48 (17%) | 8 dari 48 (16,7%) | Ya |
| Ragu 23 dari 32 dibanding 7 dari 32 | sama | Ya |
| 25 kueri OpenAlex | 25 berkas hasil sudah ada saat draf ditulis | Ya |
| 32 kamar mandi belum pernah dipakai | tidak ada yang tumpang tindih dengan uji 1 | Ya |

### Yang tidak cocok atau tidak lengkap

1. **Jumlah yang dikeluarkan.** Draf menyebut "Tiga kamar mandi dengan kaca dikeluarkan setelah dilihat". Di `ATURAN.md` (perubahan 5) dan `uji4_nyata.md` jumlahnya delapan.
2. **Skrip skor tidak sama dengan yang dikunci.** Hash `skor2.py` yang dikunci berawalan `194af46a`, yang ada sekarang `1f91a8e1`. Catatannya bilang hanya baris tampilan yang berubah, setelah jawaban Sonnet masuk. Versi lamanya tidak disimpan, jadi pernyataan itu tidak bisa kubuktikan. Hash `ATURAN.md` dan `kunci.json` cocok.
3. **Pemeriksaan kunci terlewat satu.** `cek_kunci.py` hanya mencetak 26 dari 27 kamar mandi sedang dan lega. Yang tertinggal nomor 483588, yaitu foto p18, dan kuncinya memang tampak salah (lihat F1).

## 2. Temuan

### [FATAL] F1. Kunci jawabannya belum bisa dipercaya
Lokasi: Hasil uji awal: "Kunci jawabannya mengabaikan 20 cm paling belakang di samping kloset."
Pertanyaan penguji: "Kalau kuncinya berubah dari 82 cm menjadi 11 cm hanya karena batasnya digeser 10 cm, sebenarnya yang salah AI-nya atau kuncinya?"
Kenapa berbahaya: draf sudah mengakui hasilnya rapuh, tetapi masalahnya lebih besar daripada yang ditulis.
- Bila bagian yang diabaikan jadi 10 cm, kunci 10 dari 32 kamar mandi bergeser lebih dari 15 cm. Dari 19 kamar mandi yang "cukup" untuk 55 cm, 7 turun ke bawah 55 cm.
- Contoh p18: kuncinya 82 cm. Di foto, sisi kanannya dinding lalu kusen pintu, dekat sekali dengan kloset. Kunci 10 cm memberi 11 cm. Kedua AI menjawab 20 dan 22 cm, lalu dihitung salah. Kemungkinan besar AI yang benar.
- Contoh p27: kuncinya 18 cm. Di foto, yang dekat dengan kloset adalah patung anjing dan satu barang hitam di lantai. Barang yang bisa digeser dihitung sama dengan dinding.
- Kunci kelompok sempit tidak pernah dicek terhadap foto. Skripnya memang melewati kelompok itu.

Cara menutup: tetapkan daerah yang harus kosong dari standar dan pengguna, lalu bedakan benda tetap dari benda yang bisa digeser. Dua orang mengecek semua kunci tanpa melihat jawaban AI, dan laporkan kesepakatannya. Setelah itu uji ulang dengan foto baru, bukan 32 foto yang sama.

### [FATAL] F2. Angka utama diambil dari kasus yang mudah, dan draf tidak bilang
Lokasi: RQ1: "Seberapa sering AI salah bilang 'cukup' untuk kebutuhan 55 cm dan 100 cm?" dan "Salah bilang 'cukup': 1 dari 37".
Pertanyaan penguji: "Kamar mandi dengan ruang 45 atau 50 cm ada di mana?"
Kenapa berbahaya: sampelnya hanya tiga kelompok, yaitu paling besar 40 cm, 60 sampai 95 cm, dan paling kecil 110 cm. Daerah di sekitar batas keputusan sengaja tidak diambil.
- Untuk 55 cm, kasus "tidak cukup" yang paling dekat ke batas masih kurang 29 cm. Untuk 100 cm, kurang 16 cm. Jadi 37 kasus itu semuanya jauh dari batas.
- Di data ada 40 dari 385 kamar mandi (10%) yang ruangnya 40-60 cm atau 95-110 cm. Tidak satu pun ikut diuji.
- Hitungan kasar: kalau galat Opus di kamar mandi sempit dan sedang berlaku juga untuk ruang 40-55 cm, taksirannya melewati 55 cm pada sekitar sepertiga kasus. Ini simulasi, bukan hasil uji.

Cara menutup: masukkan kamar mandi di dekat batas, lalu laporkan salah bilang "cukup" menurut jaraknya ke batas. Sampai itu ada, tulis bahwa 1 dari 37 hanya berlaku untuk kasus yang jauh dari batas.

### [SERIUS] S1. Makalah terdekat hilang dari bagian celah
Lokasi: Celah penelitian: "Celahnya sempit", dengan pembanding [4], [5], [6].
Pertanyaan penguji: "Kenapa Accessibility Scout dan studi trotoar Seoul ada di versi lama, tetapi hilang di versi ini?"
Kenapa berbahaya: kalimat celahnya masih benar, karena aku juga tidak menemukan yang persis sama. Tetapi pembaca jadi mengira tetangga terdekatnya makalah 2006 dan aplikasi LiDAR. Yang lebih dekat:
- **Accessibility Scout** (UIST 2025), doi.org/10.1145/3746059.3747624: AI menilai aksesibilitas dari foto tempat, termasuk contoh kamar mandi Airbnb. Ini persis skenario di bagian Masalahnya.
- **Trotoar Seoul** (2026), arXiv 2609.17882: AI menaksir lebar dari 514 foto yang diukur di lapangan. Rentangnya sekitar 1 meter ke kiri dan kanan, dan keempat model yang dinilai menaksir terlalu lebar. Rancangannya paling mirip dengan ide ini.
- **CapNav** (CVPR 2026), arXiv 2602.18424: 13 model diuji di 45 tempat dalam ruangan. Kinerjanya turun tajam ketika batas gerak makin ketat, dan model kesulitan pada hambatan yang butuh nalar ukuran. Baru kubaca abstraknya.
- **BathMap** (2026), doi.org/10.1145/3797867.3841228: peta aksesibilitas toilet kampus dengan pemindaian berbantuan AI. Baru abstrak.

Cara menutup: kembalikan dua yang hilang, tambah dua lainnya, lalu tulis bedanya: ruang samping kloset, dibandingkan dengan ukuran 3D, dan ada pilihan menolak menjawab.

### [SERIUS] S2. Data yang dikeluarkan tidak dilaporkan lengkap
Lokasi: Batasan: "Tiga kamar mandi dengan kaca dikeluarkan setelah dilihat"
Pertanyaan penguji: "Lima lainnya ke mana?"
Kenapa berbahaya: 8 dari 27 kamar mandi sedang dan lega dikeluarkan setelah foto dan denahnya dilihat. Empat di antaranya karena kuncinya bertentangan dengan foto. Yang memutuskan AI, dan yang diuji juga AI. Kasus ketika AI tidak setuju dengan kunci jadi terbuang sebelum ujian. Aturan yang sama juga tidak konsisten, karena p18 mestinya ikut keluar.
Cara menutup: tulis kedelapannya beserta alasannya di draf. Di uji berikutnya, orang yang memutuskan, dan hasilnya dilaporkan dengan dan tanpa kasus yang dikeluarkan.

### [SERIUS] S3. Angka 55 cm dan 100 cm belum terbukti sebagai kebutuhan
Lokasi: "perawat yang membantu ke toilet lebih suka jarak 76 cm" [3], "kloset berjarak minimal 100 cm dari dinding terdekat, supaya pendamping bisa berada di tiap sisi" [2], dan RQ1 yang menyebutnya "kebutuhan".
Pertanyaan penguji: "Di abstrak sumber Anda, semua ukuran yang dicoba tetap aman. Kenapa di bawah 55 cm Anda sebut tidak cukup?"
Kenapa berbahaya:
- Abstrak Sanford dan Bosch menulis bahwa pendamping terlihat memindahkan pasien dengan aman di semua susunan yang diuji, termasuk 18 inci (46 cm). Yang 76 cm itu kesukaan, dan dinilai bersama dua pegangan lipat. Konteksnya kamar mandi pasien dan lansia, bukan SB.
- Panduan Changing Places meminta ruang di **kedua** sisi. Kuncinya hanya mengukur sisi yang lebih lega, dan ini tidak ditulis di draf. Kalau kedua sisi dihitung, yang punya 100 cm hanya 1 dari 385, bukan 9%. Yang punya 55 cm di kedua sisi hanya 5 dari 385.

Cara menutup: sebut "batas ukuran yang diuji", bukan kebutuhan. Tulis bahwa yang diukur satu sisi. Cek batasnya ke pengguna SB atau perawat **sebelum** uji utama, bukan sesudahnya.

### [SERIUS] S4. RQ2 tidak bisa menangkap tebakan yang berbahaya
Lokasi: "AI jauh lebih sering menjawab 'tidak bisa dipastikan': 23 dari 32 jawaban, dibanding 7 dari 32"
Pertanyaan penguji: "Kalau AI menebak 'cukup' tanpa melihat lantainya, apakah ada satu foto pun yang membuatnya ketahuan salah?"
Kenapa berbahaya:
- Untuk 55 cm, jawabannya tidak ada. Ke-16 kamar mandi di kelompok ini semuanya punya ruang 63 cm atau lebih. Opus tetap menjawab "cukup 55 cm" di 5 foto dan Sonnet di 6 foto yang tidak memperlihatkan ruangnya, dan semuanya terhitung benar.
- Sonnet hanya naik dari 14 ke 22 dari 32. Dihitung per kamar mandi, 8 naik dan 2 turun (p = 0,11). Draf hanya melaporkan Opus (10 naik, 0 turun, p = 0,002).

Cara menutup: tambahkan kamar mandi sempit dan dekat batas ke kelompok ini, lalu laporkan kedua model beserta ujinya.

### [SERIUS] S5. RQ3 bertabrakan dengan cara memilih datanya
Lokasi: RQ3: "misalnya kaca, sudut miring, atau kloset terpotong" lawan Batasan: "Pemindai tidak membaca kaca. Tiga kamar mandi dengan kaca dikeluarkan".
Pertanyaan penguji: "Bagaimana Anda menguji pengaruh kaca kalau kamar mandi berkaca dibuang?"
Kenapa berbahaya: kamar mandi berkaca tidak punya kunci yang benar, dan pemilih foto hanya mengambil foto yang memuat hampir semua titik kloset. Dua dari tiga faktor di RQ3 jadi tidak ada di datanya. Untuk faktor ketiga, setidaknya 7 foto tampil miring sekitar 90 derajat (p07, p12, p13, p19, p25, p31, p32), dan itu tidak dicatat. Satu-satunya salah bilang "cukup" dari Opus ada di foto miring seperti itu (p19).
Cara menutup: ganti faktornya dengan yang bisa diukur dari data, misalnya sudut kamera, jarak kamera, dan persen lantai yang terlihat. Tegakkan semua foto, atau jadikan kemiringan sebagai faktor. Kaca hanya bisa diuji dengan pengukuran di lokasi.

### [SERIUS] S6. Belum ada rencana statistik
Lokasi: Yang masih harus dikerjakan: "Perbanyak sampel."
Pertanyaan penguji: "Berapa banyak, dan apa yang membuat Anda bilang gagal?"
Kenapa berbahaya:
- Batas 10% dinyatakan lolos dari angka titiknya, padahal batas atasnya 14%. Per kamar mandi hasilnya 1 dari 24, dengan batas atas sekitar 21%, karena dua pertanyaan dari foto yang sama tidak saling bebas.
- Supaya batas atasnya di bawah 10%, perlu sekitar 54 kasus "tidak cukup" bila salahnya 1, atau sekitar 114 bila salahnya 5.
- Di sampel, 59% kamar mandi punya ruang 55 cm. Di datanya hanya 19%. Jadi "kalau yakin, benar 50 dari 54" tidak berlaku untuk kamar mandi pada umumnya.

Cara menutup: tetapkan unitnya kamar mandi, target jumlah tiap kelompok, uji untuk tiap RQ, dan aturan lulus yang memakai batas atas.

### [SERIUS] S7. Pembanding teknisnya terlalu lemah untuk jurnal informatika
Lokasi: Pembanding: "tebakan tanpa foto, nilai tengah, foto tertukar, dan orang awam"
Pertanyaan penguji: "Kenapa tidak dibandingkan dengan metode pengukuran dari satu foto yang memang dibuat untuk itu?"
Kenapa berbahaya: tebakan 45 cm mudah dikalahkan. Di kelompok sedang, nilai tengah sampel malah lebih baik (7 cm, Opus 16 cm). Keunggulan Opus datang dari membedakan kamar mandi sempit dan lega. Tanpa pembanding teknis, kontribusinya hanya "model X dicoba di toilet".
Cara menutup: tambahkan satu jalur penglihatan komputer, misalnya kedalaman metrik dari satu foto (Depth Pro, arXiv 2410.02073) ditambah pengenalan kloset dan lantai. Pola untuk trotoar sudah ada (UrbanVGGT, arXiv 2603.22531).

### [SERIUS] S8. Uji AI-nya belum bisa diulang orang lain
Lokasi: "Hasil uji ulang untuk model utama (Opus)" dan "AI memang ditanya dengan definisi 20 cm"
Pertanyaan penguji: "Opus yang mana, dan persisnya ditanya apa?"
Kenapa berbahaya:
- Versi model dan teks pertanyaannya tidak ada di draf maupun di folder uji. Klaim bahwa AI ditanya dengan definisi 20 cm jadi tidak bisa kucek.
- Semua foto dijawab dalam satu sesi (Sonnet) atau dua sesi (Opus), dan hanya sekali jalan. AI bisa membandingkan antarfoto, dan kedua model diuji dengan cara yang berbeda.
- Kunci hash-nya hanya ada di komputer sendiri, tanpa cap waktu dari pihak luar.

Cara menutup: simpan pertanyaan dan nama lengkap modelnya, satu foto per sesi, ulang minimal 3 kali, dan daftarkan aturannya di OSF sebelum uji.

### [SERIUS] S9. Manfaat untuk komunitas SB masih dugaan
Lokasi: "Sebelum datang ke rumah orang, penginapan, atau hotel, yang tersedia biasanya hanya foto."
Pertanyaan penguji: "Siapa penyandang SB yang pernah memutuskan dari foto, dan kenapa tidak minta tuan rumah mengukur saja?"
Kenapa berbahaya: kalimat ini inti urgensinya, tetapi tidak punya sumber. Sumber [1] membahas toilet umum, sedangkan datanya kamar mandi rumah. Salah bilang "cukup" juga merugikan orang yang sudah telanjur datang.
Cara menutup: tanya 3 sampai 5 penyandang SB atau pendamping lebih dulu, setelah urusan etiknya beres. Tanyakan apakah mereka memakai foto dan bagian mana yang mereka lihat.

### [MINOR] M1. Daftar pustaka
Lokasi: Sumber [1], [2], [4], [5]
- [1] judulnya diganti dan penulisnya tidak ditulis. Yang benar: Herbert, Welk, dan Elliott (2023), *Internal and External Barriers to Bladder Management in Persons with Neurologic Disease Performing Intermittent Catheterization*.
- [2] tidak punya tautan.
- [4] dan [5] "dicek auditor" berarti belum dibaca penulisnya. Baca sendiri sebelum dikutip.

### [MINOR] M2. Baris status terlalu manis
Lokasi: "lolos uji ulang yang aturannya dikunci"
Pembaca yang hanya membaca baris ini akan salah paham, karena kelulusannya hilang begitu definisinya digeser 10 cm.

### [MINOR] M3. Foto bukan foto iklan
Lokasi: Batasan
Fotonya potongan video pemindaian yang dipilih karena klosetnya terlihat jelas. Foto hotel biasanya memakai lensa lebar dan sudut yang bagus. Rencana 10 sampai 20 foto luar cukup untuk melihat contoh, tidak cukup untuk menarik kesimpulan.

### [MINOR] M4. SDG
Target 6.2 cocok sebagai konteks, tetapi belum ada sumbernya di daftar pustaka.

## 3. Cek sumber

| Sumber | Ada? | Mendukung kalimatnya? |
|---|---|---|
| [1] 10.3390/ijerph20126079 | Ada, tidak ditarik | Ya: 85% SB memakai kateter berkala atau menetap; bilik sempit dan pendamping juga dibahas. Angkanya kutipan dari sumber lain. |
| [2] Changing Places (2021) | Salinan PDF-nya ada di folder | Ya, 1000 mm dari dinding terdekat. Panduannya meminta ruang di dua sisi. |
| [3] 10.1177/193758671300600205 | Ada, tidak ditarik | Sebagian. Kesukaannya benar, tetapi "aman di semua susunan" tidak disebut. Teks penuh belum terverifikasi. |
| [4] 10.1682/jrrd.2004.12.0163 | Ada, tidak ditarik | Sebagian. Abstraknya soal lingkungan pengguna kursi roda dari foto; kamar mandi tidak disebut. Teks penuh belum terverifikasi. |
| [5] 10.1145/3613904.3642140 | Ada, tidak ditarik | Ya untuk LiDAR ponsel di rumah. Bagian kamar mandinya tidak kucek di teks penuh. |
| [6] arXiv 2611.39015 | Ada, preprint 28 Nov 2026 | Ya |
| ARKitScenes, arXiv 2111.08897 | Ada | Ya. Berkas lisensinya mengizinkan pemakaian nonkomersial. |

## 4. Pencarian makalah pembunuh

Hasilnya: **tidak ketemu** makalah yang menguji AI menilai ruang samping kloset dari satu foto terhadap ukuran 3D. Yang mendekati ada di S1, ditambah:
- *Towards Accessible Home Safety Assessment* (2026), doi.org/10.1109/aixvr67263.2026.00059: penilaian kamar mandi dengan ponsel dan LiDAR di 3 kamar mandi. Baru abstrak.
- Uji terdaftar NCT06962696: GPT-4o dibandingkan dengan terapis okupasi menilai foto rumah lansia, termasuk toilet. Belum ada hasil.
- VSI-Bench, arXiv 2412.14171: tolok ukur nalar ruang untuk AI dari video. Baru abstrak.
- ReVSI, arXiv 2604.24300: kunci dari anotasi 3D bisa salah terhadap apa yang terlihat. Ini mendukung F1 dan layak dikutip.

Yang dicoba: 13 kueri OpenAlex (Inggris, Indonesia, Mandarin), 6 kueri arXiv, 4 pencarian web, dan penelusuran makalah yang mengutip [4] dan [5]. Hasil mentahnya di `/home/user/audit/cari5/`. Google Scholar, CNKI, dan Garuda tidak kucoba.

## 5. Lima kriteria Frascati

Dasar: kelima kriteria harus terpenuhi, setidaknya pada prinsipnya (Frascati basis: Chapter 2, §2.7-2.8, p. 47). Penilaian per baris adalah tafsir untuk tugas akhir informatika.

| Kriteria | Bukti di rancangan | Penilaian | Alasan |
|---|---|---|---|
| Baru (§2.15-2.16, p. 48) | Tidak ditemukan uji ruang samping kloset terhadap 3D | Sebagian | Celahnya nyata tetapi sempit, dan makalah terdekat tidak disebut (S1) |
| Kreatif (§2.17, p. 49) | Foto berpasangan jelas dan tertutup; tiga pilihan jawaban | Sebagian | Pasangan fotonya bagus. Selain itu hanya model jadi yang dicoba, tanpa metode sendiri (S7) |
| Tidak pasti (§2.18, p. 49) | Uji 1 gagal, uji 2 rapuh | Terpenuhi | Hasilnya memang tidak bisa ditebak dari awal |
| Sistematis (§2.19, p. 49) | Aturan ditulis dulu, perubahan dicatat | Sebagian | Kunci belum stabil, kasus batas dibuang, rencana statistik belum ada (F1, F2, S6) |
| Bisa dipindah dan diulang (§2.20, p. 50) | Data terbuka, skrip ada | Sebagian | Pertanyaan dan versi model tidak tersimpan (S8) |

Jenisnya kemungkinan riset terapan. Potensinya sedang: arahnya masuk akal, tetapi metode dan buktinya belum lengkap.

## 6. Tiga yang paling berbahaya

1. **F1:** kunci jawabannya berubah jauh ketika definisinya digeser 10 cm, dan setidaknya satu kunci tampak salah.
2. **F2:** "1 dari 37" hanya diuji di kasus yang jauh dari batas.
3. **S1:** dua makalah terdekat ada di versi lama tetapi hilang di versi ini.

## 7. Kalimat klaim yang aman

- **Status.** Ganti dengan: "Uji awal kedua memenuhi aturan yang ditulis sebelumnya, tetapi hasilnya tidak bertahan ketika definisi ruang sampingnya diubah. Jadi belum ada kesimpulan."
- **Salah bilang "cukup".** Ganti dengan: "Pada 37 kasus yang ukurannya jauh dari batas, Opus salah bilang 'cukup' satu kali. Kamar mandi yang ukurannya dekat batas belum diuji."
- **Celah.** Ganti dengan: "AI sudah dipakai menilai aksesibilitas dari foto [Accessibility Scout] dan menaksir lebar trotoar [Seoul]. Sejauh pencarianku, belum ada yang menguji ruang samping kloset dari satu foto terhadap ukuran 3D."
- **Persentase.** Ganti dengan: "Di sisi yang lebih lega, 19% dari 385 kamar mandi punya ruang 55 cm dan 9% punya 100 cm. Di kedua sisi, 100 cm hanya ada di satu kamar mandi."
- **Kebutuhan.** Ganti dengan: "Dua batas ukuran yang diuji, 55 dan 100 cm, diturunkan dari kesukaan pendamping dan satu panduan. Keduanya belum dicek ke penyandang SB."
- **Menolak menjawab.** Ganti dengan: "Ketika ruang sampingnya tidak terlihat, Opus lebih sering ragu (23 dari 32, dibanding 7 dari 32). Pada Sonnet kenaikannya lebih kecil (22 dibanding 14)."
- **Data yang dibuang.** Ganti dengan: "Delapan kamar mandi dikeluarkan setelah dilihat: 3 karena kaca, 1 karena klosetnya tidak terlihat, 4 karena kuncinya bertentangan dengan foto."

## 8. Urutan perbaikan

1. Tanya pengguna atau perawat, lalu tetapkan definisi ruang samping (F1, S3, S9).
2. Dua orang mengecek semua kunci (F1, S2).
3. Susun ulang sampelnya: masukkan kasus dekat batas, dan kamar mandi sempit di kelompok foto tertutup (F2, S4).
4. Tulis rencana statistik, pembanding teknis, dan pertanyaan ke AI, lalu daftarkan sebelum uji (S6, S7, S8).
5. Perbaiki bagian celah, RQ3, dan batasan (S1, S2, S5). Bagian ini bisa dikerjakan sekarang juga.
