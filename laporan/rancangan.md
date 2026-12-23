# Ide 4 (versi 5): Cukupkah ruang di samping kloset?
Menguji apakah AI bisa menilai dari satu foto bahwa ruang di samping kloset cukup, dan apakah AI menolak menjawab ketika fotonya tidak cukup.
Status: belum siap dikunci sebagai penelitian utama. Uji ketiga menjanjikan, tetapi audit versi 5 menemukan 2 temuan FATAL: kunci di dekat batas masih goyah, dan arti "cukup" lebih longgar daripada sumbernya. Diperbarui 23 Desember 2026.
## Masalahnya
Sekitar 85% penyandang spina bifida (SB) dilaporkan memerlukan kateter, berkala atau menetap [1]. Bilik yang sempit menyulitkan posisi kateter, apalagi kalau butuh pendamping [1].
- Percobaan dengan 10 petugas perawatan lansia di Jepang mempersempit toilet sedikit demi sedikit [8]. Untuk satu penolong, pada lebar 90 cm sebagian tidak bisa memindahkan orang ke kloset, pada 100 cm sulit, dan pada 130 cm leluasa. Itu setara ruang samping sekitar 36, 46, dan 76 cm, menurut hitunganku.
- Panduan toilet Changing Places di Inggris meminta lebih, yaitu 100 cm dari dinding terdekat, supaya pendamping bisa berada di kedua sisi [2].
- Di data yang kupakai, 39% dari 399 kamar mandi rumah punya tempat berdiri selebar 55 cm di samping kloset, dan 29% punya 75 cm.
Peserta studi Accessibility Scout ingin menyaring Airbnb dengan bantuan AI [3]. Penyandang SB sendiri belum ditanya apakah mereka memutuskan dari foto.
## Celah penelitian
AI sudah dipakai menilai aksesibilitas tempat dari foto, termasuk kamar mandi Airbnb [3], dan menaksir lebar trotoar [4]. Kinerja AI juga dilaporkan turun ketika batas geraknya makin ketat [5]. Sejauh pencarianku, belum ada yang menguji ruang samping kloset dari satu foto terhadap ukuran 3D, dengan pilihan menolak menjawab.
Dasarnya 25 kueri OpenAlex dariku dan 13 dari auditor, ditambah arXiv dan web. CNKI, Garuda, dan Google Scholar belum terjangkau.
## Pertanyaan penelitian
- RQ1. Seberapa sering AI salah bilang "cukup", dan seberapa cepat kesalahannya naik ketika ukurannya mendekati batas?
- RQ2. Pada kamar mandi yang sama, apakah AI lebih sering menolak menjawab ketika ruang sampingnya tidak terlihat di foto?
- RQ3. Seberapa besar pengaruh sudut kamera, jarak kamera, dan luas lantai yang terlihat terhadap kesalahan AI?
## Metode
Eksperimen kuantitatif dari data terbuka ARKitScenes, sekitar 400 kamar mandi rumah yang dipindai dengan iPad. Tidak perlu mendatangi toilet.
- Definisi: tempat berdiri pendamping, yaitu potongan lantai sepanjang 50 cm yang paling lapang di samping kloset. Daerah carinya mengikuti percobaan [8], sampai 30 cm di depan ujung kloset. Batas yang diuji 55 cm dan 75 cm. Batas 55 cm berasal dari dua penolong; untuk satu penolong, batas sulitnya sekitar 46 cm.
- Cek kecocokan: tanya 3 sampai 5 penyandang SB, pendamping, atau perawat apakah daerah dan batas itu sesuai dengan yang mereka alami.
- Kunci: diukur dari model 3D, lalu diperiksa manusia lewat foto yang diberi garis ukur, tanpa melihat jawaban AI. Di uji awal pemeriksanya satu orang, di penelitian utama sebaiknya dua.
- Kasus: kamar mandi di dekat batas wajib ikut. Dengan definisi ini ada 65 yang ruangnya 45 sampai 75 cm.
- Jumlah: unitnya kamar mandi. Minimal 114 kasus "tidak cukup". AI lolos hanya kalau batas atas 95% salah bilang "cukup" di bawah 10%, misalnya 5 salah dari 114.
- Foto: tiap kamar mandi punya satu foto yang memperlihatkan ruang samping dan satu yang tidak, termasuk yang sempit. Semua foto ditegakkan.
- AI: satu foto per sesi, diulang 3 kali. Pertanyaan dan versi modelnya disimpan, dan aturannya didaftarkan di OSF sebelum uji.
- Pembanding: tebakan tanpa foto, nilai tengah, 10 sampai 20 orang awam, dan pengukuran kedalaman dari satu foto yang tidak pernah dilatih dengan data ini. Depth Pro [6] tidak bisa dipakai karena pernah.
## Yang sudah diketahui dari uji awal
Uji ketiga memakai 35 foto dari 34 kamar mandi baru yang kuncinya sudah dinilai cocok oleh pemeriksa manusia. Aturannya dikunci sebelum AI menjawab.
- Opus salah bilang "cukup" 1 dari 39 kasus (batas atas 95%: 13%). Kalau yakin, benar 44 dari 47. Separuh taksirannya meleset 4 cm atau kurang, kalau ukuran dibatasi 100 cm. Saat diulang, salahnya tetap 1 dari 39.
- Sonnet salah bilang "cukup" 4 dari 39 (10,3%), melewati batas 10%, jadi tidak lolos.
- Pada 7 kasus yang kurangnya 10 cm atau kurang dari batas, Opus tidak pernah bilang "cukup". Ia menjawab "tidak bisa dipastikan" 6 kali.
- Uji kedua dibatalkan sebagai bukti karena kuncinya terbukti sering terlalu sempit.
## Kenapa butuh AI
Kalau ada orang di lokasi, pita ukur lebih baik dan AI tidak diperlukan. AI berguna hanya ketika yang ada cuma foto. Kalau orang awam sama baiknya dengan AI, ide ini gugur.
## SDG
Target 6.2, sanitasi layak dengan perhatian pada mereka yang rentan [7]. Hubungannya tidak langsung, lewat informasi.
## Batasan
- Isinya kamar mandi rumah. Tidak ada bukti bahwa hasilnya berlaku di toilet umum, hotel, atau Indonesia.
- Ruang depan kloset tidak dinilai, padahal pendamping selalu memakainya di percobaan lain [9]. Satu foto tidak cukup untuk menilainya. Bagian depan samping kloset sudah ikut dalam definisi, tetapi lantai tepat di depannya belum.
- Pemindai tidak membaca kaca.
- Batas 55 dan 75 cm berasal dari percobaan yang orang dibantunya mahasiswa berperan sebagai lansia, bukan penyandang SB.
- Panjang tempat berdiri 50 cm adalah pilihan kami dan belum ada sumbernya. Area di tiap foto dipilih AI, lalu dinilai satu pemeriksa.
- Dari 374 kamar mandi yang punya dua rekaman atau lebih, 37% ukurannya berbeda lebih dari 10 cm antar rekaman.
- "Cukup menurut ukuran" tidak sama dengan aman dipakai.
- Tidak menjawab privasi, kebersihan, dan tempat menaruh alat.
## Sumber
- [1] Herbert dkk. (2023). doi.org/10.3390/ijerph20126079. Dibaca penuh. Angka 85% dikutip dari sumber lain.
- [2] Changing Places: A Practical Guide (2021). Bagian WC dibaca langsung.
- [3] Accessibility Scout (2025). doi.org/10.1145/3746059.3747624. Dibaca sebagian.
- [4] Trotoar Seoul (2026). arXiv 2609.17882, preprint. Dibaca sebagian.
- [5] CapNav (2026). arXiv 2602.18424. Baru abstrak, lewat auditor.
- [6] Depth Pro (2024). arXiv 2410.02073. Judulnya sudah dicek, isinya belum dibaca.
- [7] PBB, SDG 6. sdgs.un.org/goals/goal6. Bunyi targetnya dibaca langsung.
- [8] Yamaguchi (2019). doi.org/10.3130/aijt.25.833. Dibaca penuh, bahasa Jepang.
- [9] Nakamura dkk. (2005). doi.org/10.3130/aija.70.47_2. Dibaca penuh, bahasa Jepang.
- Data: ARKitScenes (2021). arXiv 2111.08897.
