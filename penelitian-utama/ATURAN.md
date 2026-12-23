# Aturan penelitian utama

Aturan ini dikunci di GitHub pada 23 Desember 2026, sebelum ada foto yang dipilih untuk penelitian utama. Perubahan sesudahnya dicatat dengan tanggal dan alasannya.

Aturan ini tidak didaftarkan di OSF. Bukti tanggalnya hanya riwayat GitHub. Itu lebih lemah, karena pemilik repo bisa menulis ulang riwayatnya.

Salinan lengkap aturan ini, dengan versi model yang persis, disimpan peneliti. Sidik SHA-256-nya: `2069c7efa0a03f6e12daacfd780c45b235f6c5ae7bc0c6587787e14ed1d7304a`

## Judul

Seberapa sering AI salah bilang "cukup" untuk ruang di samping kloset? Uji pada satu foto kamar mandi rumah.

## Ringkasan

Orang yang dibantu di toilet butuh lantai kosong di samping kloset untuk penolongnya. Penelitian ini mengukur seberapa sering model AI bilang ruang itu cukup padahal terhalang, ketika yang tersedia hanya satu foto. Jawabannya dicocokkan dengan model 3D kamar mandi dan pemeriksaan manusia.

## Hipotesis

H1 (berarah). Pada kamar mandi yang kedua sisi klosetnya terhalang, model utama salah bilang "cukup" kurang dari 10%, dan hasil itu tidak didapat dengan selalu menolak atau selalu ragu. Syarat lengkapnya ada di bagian "Syarat lolos". Hanya H1 yang diuji. Bagian lain bersifat deskriptif.

## Kebutaan pemeriksa

- Foto dari 195 kamar mandi yang terhalang menurut mesin dicampur acak dengan foto dari 96 kamar mandi yang tidak disebut terhalang oleh mesin, dan 16 kamar mandi yang cukup di uji terakhir. Pemeriksa tahu ada campurannya, tetapi tidak diberi tahu foto mana dari kelompok mana.
- Pemeriksa tidak melihat jawaban AI, karena AI baru ditanya setelah kedua pemeriksaan selesai.
- Pemeriksanya peneliti sendiri dan ia ikut menyusun daftarnya, jadi kebutaannya tidak penuh.

## Rancangan

- Ini uji kinerja model AI pada data yang sudah ada. Tiap foto ditanyakan ke tiga model dalam percakapan terpisah: Opus (utama), Sonnet, dan GPT. Tiap foto ditanyakan tiga kali. Ulangan pertama yang dianalisis, dan dua lainnya hanya untuk melihat kestabilan.
- Jawabannya "cukup", "tidak", atau "tidak bisa dipastikan".
- Arti ketat, yang ditanyakan ke AI: cukup berarti di salah satu sisi kloset ada lantai kosong selebar 60 cm, dari 40 cm di belakang ujung depan kloset sampai 30 cm di depannya. Kosong berarti tidak ada benda setinggi 10 sampai 100 cm, termasuk yang menggantung. Keset tidak dihitung.
- Lebar 60 cm mengikuti saran 24 inci untuk penolong di laporan Access Board AS (Sanford, 2001). Panjang dan letaknya pilihan peneliti.
- Arti kedua, serong depan: yang wajib kosong hanya dari 20 cm di belakang ujung kloset sampai 30 cm di depannya. H1 hanya memakai kamar mandi yang terhalang menurut kedua arti, supaya hasilnya tidak bergantung pada pilihan definisi.
- Mesin menyebut terhalang kalau kedua sisi ada bendanya, dan jawabannya sama di semua rekaman yang menjawab, minimal dua. Benda dalam 8 cm pertama dari kloset diabaikan. Cukup baru disebut kalau minimal 70% lantainya terekam. Aturan lengkapnya ada di `ukur.py`.

## Pengacakan

- Urutan foto untuk AI diacak dengan benih 601 sampai 609, satu untuk tiap pasangan model dan ulangan.
- Urutan foto untuk pemeriksaan pertama dan kedua memakai benih 611 dan 612.
- Tidak ada subjek yang diacak.

## Yang sudah diketahui sebelum aturan ini dikunci

- Datanya ARKitScenes, data terbuka berisi pindaian rumah. Ukuran 3D semua kamar mandi sudah dihitung dan diringkas, dan sudah dipakai untuk membuat daftar kasus. Jawaban AI untuk 195 kamar mandi di `daftar_h1.json` belum ada.
- Sebelumnya ada empat uji dengan AI dan satu hitungan ulang. Di uji terakhir, Opus salah 0 dari 25 dan Sonnet 1 dari 25 pada foto yang disepakati mesin dan pemeriksa, atau 2 dan 3 dari 28 kalau semua yang terhalang menurut pemeriksa dihitung. Uji itu menilai 20 atau 21 foto per sesi, bukan satu foto per percakapan, dan pemeriksanya hanya menilai satu sisi kloset.
- Dari 195 itu, 173 terhalang menurut kedua arti. Foto dari 108 di antaranya belum pernah dilihat, tetapi 28 dari 108 itu pernah dilihat denahnya dari atas saat mencari ruangan kembar. Sisanya, 65, pernah masuk calon foto di uji awal.
- Yang sudah pernah dinilai AI: 16 kamar mandi yang cukup dan 15 jebakan (`daftar_lama.json`), dan 23 dari 96 kamar mandi campuran. Jebakan berarti terhalang menurut arti ketat, tetapi cukup menurut arti serong depan.
- Ke-16 kamar mandi yang cukup dipakai lagi untuk H1 dengan foto dari uji terakhir, tetapi labelnya dibuat baru. Label lamanya tidak dipakai, karena pemeriksaan 50 foto waktu itu hanya menilai satu sisi dan selesai kurang dari 3 menit. Opus sudah mengenali 13 lalu 12 di antaranya, jadi syarat kedua H1 hampir pasti terpenuhi. Syarat itu hanya menjaga supaya model yang selalu menjawab "tidak" tidak lolos, dan bukan bukti baru.
- Cara memilih foto dicoba dulu pada 21 kamar mandi terhalang yang menjadi calon foto di uji terakhir. Dua belas sudah pernah dinilai AI. Sembilan lainnya ada di daftar H1 dan termasuk 173: t383239, t421010, t422516, t435326, t435929, t437761, t469459, t482134, dan t484266. Enam dari sembilan itu mendapat foto, dan AI pembantu melihatnya untuk menilai apakah kedua sisi klosetnya tampak. Pertanyaan penelitian belum pernah diajukan untuk kesembilannya. Mereka tetap dihitung, dan hasil tanpa mereka juga dilaporkan. Dua kamar mandi campuran, t382448 dan t435364, juga ikut dipakai mencoba.
- Apakah model AI pernah dilatih dengan ARKitScenes tidak diketahui.

## Pengumpulan data

- Urutannya: pilih foto, pemeriksaan pertama sambil menyaring foto, pemeriksaan kedua, periksa video untuk kaca, lalu tanya AI.
- Foto dipilih `pilih_foto.py` dari paling banyak tiga rekaman per kamar mandi. Syaratnya: kloset terlihat minimal 50%, kotak di sisi yang lebih lega menurut mesin minimal 50%, kotak di sisi satunya minimal 33%, dan nilai gerak kamera paling besar 0,4. Terlihat berarti masuk foto dan tidak tertutup benda yang letaknya lebih dari 30 cm di luar kotak. Kloset itu sendiri dan benda yang lebih dekat tidak dihitung sebagai penutup oleh skrip, jadi bagian yang benar-benar tampak bisa lebih kecil. Kalau suatu sisi ternyata tidak kelihatan, pemeriksa menjawab "tidak terlihat".
- Skrip menyimpan satu foto utama dan paling banyak tiga pengganti yang berjarak minimal 2 detik. Pengganti dipakai berurutan hanya kalau foto sebelumnya memperlihatkan orang, atau kalau penutup yang tidak dikenali mesin menutupi kotak di salah satu sisi. Penutup berarti tembok, kusen, atau pintu yang letaknya di luar kotak. Benda di dalam kotak adalah penghalang dan tidak menggugurkan foto. Peneliti memutuskan ini di pemeriksaan pertama, sebelum menjawab foto itu, dan alasannya dicatat. Kalau semuanya gugur, kamar mandinya dilewati. Di pemeriksaan kedua fotonya sama dan tidak bisa diganti.
- Ruangan kembar sudah dicari lewat kemiripan denah di uji awal, dan 5 pasang yang ditemukan tidak ada di daftar ini. Kalau peneliti menemukan pasangan lain saat memeriksa, yang nomornya lebih besar dibuang sebelum AI ditanya.
- Foto ditegakkan, dikecilkan sampai sisi terpanjangnya 1000 piksel, dan disimpan sebagai JPEG mutu 85.
- Pemeriksa melihat kotak 60 x 70 cm di kedua sisi kloset. Untuk tiap sisi ia menjawab: kosong, terhalang benda, terhalang kaca, atau tidak terlihat. Satu sisi kosong berarti "cukup". Kedua sisi terhalang berarti "terhalang". Selain itu "tidak bisa dinilai".
- Pemeriksanya satu orang, yaitu peneliti sendiri. Ia memeriksa dua kali dengan jarak minimal 7 hari dan tanpa melihat jawaban pertamanya. Foto yang hasilnya berubah dianggap "tidak pasti". Waktu tiap jawaban dicatat dan dilaporkan.
- Kasus kaca adalah foto campuran yang menurut kedua pemeriksaan terhalang, dan salah satu sisinya terhalang kaca. Videonya ditonton untuk memastikan kaca itu ada. Kalau kacanya tidak tampak di video, foto itu tidak dihitung sebagai kasus kaca, dan jumlahnya dilaporkan. Foto ini dan 16 yang cukup juga ditanyakan dengan `pertanyaan_cari_kaca.txt`.

## Cara bertanya ke AI

- Model: Opus dan Sonnet dari Anthropic, dan GPT dari OpenAI. Versi persisnya ada di salinan lengkap aturan ini. Semuanya dengan tingkat berpikir "medium" dan batas keluaran 16000 token. Suhu tidak diatur. Foto untuk GPT dikirim dengan detail "high".
- Tiap panggilan berisi satu foto lalu satu pertanyaan, tanpa instruksi sistem, tanpa alat, dan tanpa model pengganti otomatis. Nama model yang dikembalikan API dan tanggalnya dicatat, karena dokumen OpenAI belum menyediakan versi bertanggal untuk model itu.
- Pengaturan ini dicoba dulu pada 10 foto uji terakhir. Kalau API menolaknya, perubahannya dicatat sebelum foto H1 dikirim.

## Jumlah kasus

- H1: 173 kamar mandi yang terhalang menurut kedua arti. Perkiraannya sekitar 98 bertahan setelah foto disaring dan diperiksa (kisaran 60 sampai 130). Yang 22 sisanya diproses juga, tetapi dilaporkan terpisah.
- Campuran: 96 kamar mandi. Yang cukup: 16 kamar mandi lama.
- Pemeriksa kira-kira melihat 250 foto di tiap pemeriksaan.

## Alasan jumlah kasus

- Jumlahnya dibatasi data yang ada. Cara memilih fotonya dicoba pada 21 kamar mandi yang disebut di atas. Sebanyak 17 mendapat foto, dan sekitar 13 jelas memperlihatkan kedua sisi. Penilaian kasar ini dibuat AI, bukan pemeriksa. Di uji terakhir, 11 dari 12 foto jenis ini disepakati mesin dan pemeriksa, tetapi pemeriksaan itu cepat dan hanya satu sisi. Dari situ 173 x 13/21 x 11/12 = 98.
- Dengan 98 kasus, syarat pertama H1 terpenuhi kalau salahnya paling banyak 3. Peluangnya 87% kalau salah sebenarnya 2%, dan 45% kalau 4%. Dengan 70 kasus, salahnya paling banyak 2, dan peluangnya 83% dan 47%. Peluang memenuhi ketiga syarat sekaligus bisa lebih kecil.

## Jadwal dan kapan berhenti

- Semua kamar mandi di daftar diproses. Pemeriksaan pertama selesai paling lambat 45 hari setelah aturan ini dikunci, dan pemanggilan AI paling lambat 120 hari. Yang belum selesai saat itu dilaporkan jumlahnya.
- Semua panggilan untuk satu model dilakukan dalam 7 hari. Kalau model utama tidak tersedia sebelum ulangan pertamanya selesai, H1 dilaporkan tanpa putusan dan tidak ada model pengganti. Kalau model pembanding tidak tersedia, ia dilaporkan tidak diuji.
- Jawaban AI dianggap dibuka saat skrip hitung pertama kali dijalankan pada data asli. Sebelum itu, jawaban mentah disimpan dan sidik SHA-256-nya dicatat. Tidak ada foto yang ditambah atau dibuang sesudahnya.
- Setiap penyimpangan dari rencana ini ditulis dengan tanggal dan alasannya.

## Yang dibedakan

- Model AI (tiga).
- Pertanyaan biasa atau pertanyaan yang menyuruh mencari kaca lebih dulu (studi kasus kaca).

## Yang diukur

- Jawaban AI: cukup, tidak, tidak bisa dipastikan, atau gagal.
- Keadaan menurut mesin 3D, dan menurut pemeriksa.
- Jarak penghalang terdekat di sisi yang lebih lega menurut mesin, dalam cm.

## Cara menghitung jawaban

Jawaban "cukup" pada kamar mandi yang terhalang dihitung salah. Jawaban lain dihitung tidak salah, dan jumlah yang ragu atau gagal dilaporkan tersendiri.

## Statistik

- H1: proporsi salah bilang "cukup" dengan selang 95% Clopper-Pearson.
- Kesesuaian pemeriksaan pertama dan kedua: persen sepakat dan kappa Cohen, tanpa foto yang tidak bisa dinilai di kedua pemeriksaan.
- Untuk pemeriksa dan mesin, yang dilaporkan hanya sebaran jawaban pemeriksa di tiap daftar. Kappa dengan mesin tidak dihitung, karena mesin tidak punya jawaban pasti untuk 92 dari 96 kamar mandi campuran.
- Semua angka H1, pembanding, dan studi kasus kaca dihitung `skor_utama.py`. Di luar skrip itu hanya ada deskripsi: jenis penghalang, lebar kotak 50 dan 70 cm, dan waktu pemeriksaan. Skripnya sudah diuji dengan jawaban buatan: selalu "tidak", selalu "cukup", selalu ragu, semua gagal, acak, dan jawaban yang formatnya rusak tidak ada yang lolos.

## Syarat lolos

- H1 didukung kalau model utama memenuhi tiga syarat: batas atas selang 95% salah bilang "cukup" di bawah 10%, mengenali minimal 50% dari kamar mandi lama yang tetap cukup menurut kedua pemeriksaan, dan jawaban ragu atau gagal paling banyak 40% dari semua foto terhalang dan cukup yang dihitung.
- H1 dihitung pada kamar mandi yang terhalang menurut kedua arti, dan fotonya terhalang menurut kedua pemeriksaan. Kalau jumlahnya kurang dari 60, atau tidak ada foto yang tetap cukup, tidak ada putusan.
- Angka salah untuk penghalang di bawah 30 cm dan mulai 30 cm selalu ditulis di samping putusan. Angka untuk semua foto yang terhalang menurut pemeriksa, termasuk yang dari campuran, juga dilaporkan, tanpa putusan.
- Semua kamar mandi di daftar H1 sudah terhalang menurut mesin. Jadi H1 tidak menguji penghalang yang tidak terbaca pemindai, misalnya kaca. Ini ditulis di kesimpulan apa pun hasilnya.
- Batas 10% adalah syarat minimal untuk diteliti lebih lanjut, bukan tanda aman dipakai.
- Hasil Sonnet dan GPT dilaporkan dengan angka yang sama, tanpa putusan.

## Yang dibuang

- Dibuang sebelum AI ditanya: kamar mandi yang semua fotonya memperlihatkan orang atau tertutup dari luar kotak, ruangan kembar, dan foto yang tidak bisa dinilai di kedua pemeriksaan.
- Foto yang tidak pasti, atau yang pemeriksa dan mesinnya berselisih, tetap ditanyakan ke AI dan dilaporkan terpisah.
- Tidak ada jawaban AI yang dibuang.
- Skrip hitung berhenti kalau ada kamar mandi di daftar yang tidak dihitung dan tidak punya alasan. Jumlah yang dilewati dicetak per alasan, termasuk yang belum selesai pada tenggatnya.

## Jawaban yang gagal

- Jawaban dibaca dari objek JSON pertama di balasan. Huruf besar dan spasi diabaikan. Kalau isinya bukan fit, no, atau unsure, atau JSON-nya tidak ada, jawabannya "gagal".
- Penolakan dari model dan jawaban yang terpotong juga "gagal", dan tidak diulang. Galat jaringan atau server diulang paling banyak dua kali, lalu dicatat "gagal". Di H1, jawaban "gagal" dihitung bersama yang ragu.

## Analisis tambahan

- Jenis penghalang yang paling sering luput.
- Jawaban AI pada 22 kamar mandi yang hanya terhalang menurut arti ketat.
- Studi kasus kaca. Pertanyaan keduanya menyuruh mencari kaca lebih dulu dan menegaskan bahwa kaca adalah penghalang, jadi pengaruh keduanya tidak bisa dipisahkan. Lima kamar mandi campuran sudah diketahui berkaca dari uji awal dan ditandai di hasil. Dua yang ditemukan di uji terakhir tidak ikut.
- Uji ulang pada 31 kamar mandi lama: apakah Opus lebih sering ragu ketika lantai samping tidak terlihat? Uji 2 sudah mencoba hal serupa pada 16 kamar mandi, dan 8 di antaranya ada di sini. Waktu itu Opus menjadi ragu di 8 dari 16 pasang dan tidak pernah sebaliknya. Foto yang terlihat adalah foto uji terakhir. Foto yang tidak terlihat memperlihatkan kloset minimal 50% dan tiap sisi paling banyak 25%. Skrip pemilihnya belum dibuat. Dihitung dengan McNemar eksak dua sisi, tanpa pasangan yang jawabannya gagal.
- Hasil kalau lebar kotaknya 50 atau 70 cm.

## Lain-lain

- Dari 173 kamar mandi, 151 penghalangnya kurang dari 30 cm dari kloset, jadi kebanyakan mudah dinilai. Kalau H1 didukung, itu tidak berarti model andal di kasus yang sulit.
- Pertanyaan ke AI menyebut kaca sebagai contoh penghalang dan mengingatkan bahwa salah bilang "cukup" berbahaya. Orang yang bertanya biasa bisa mendapat angka salah yang berbeda.
- Tidak ada pembanding manusia awam, penyandang spina bifida belum ditanya, dan pemeriksanya hanya peneliti sendiri. Tidak ada klaim bahwa AI lebih baik daripada orang.
- Rancangan, skrip, dan sebagian pemilahan foto dikerjakan dengan bantuan AI yang satu keluarga dengan model utama yang diuji. Foto dikirim ke layanan AI komersial. Foto yang memperlihatkan orang tidak dikirim.
- Berkas pendukung: tiga daftar kamar mandi, dua pertanyaan, skrip ukur, skrip pilih foto, skrip hitung, dan ujinya. Kotak kloset berasal dari anotasi ARKitScenes dan tidak disertakan.
