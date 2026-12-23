# Berkas penelitian utama

Semuanya dikunci sebelum ada foto yang dipilih. Mulai dari `ATURAN.md`.

| Berkas | Isinya |
|---|---|
| `ATURAN.md` | Hipotesis, syarat lolos, dan cara kerja. |
| `daftar_h1.json` | 195 kamar mandi yang terhalang menurut mesin. `dua_arti: true` (173) masuk H1. |
| `daftar_campuran.json` | 96 kamar mandi yang tidak disebut terhalang oleh mesin, untuk mencampur foto pemeriksa dan mencari kasus kaca. |
| `daftar_lama.json` | 16 kamar mandi cukup dan 15 jebakan yang sudah pernah dinilai AI di uji awal. |
| `pertanyaan_biasa.txt` | Pertanyaan utama ke AI. |
| `pertanyaan_cari_kaca.txt` | Pertanyaan kedua untuk studi kasus kaca. |
| `siapkan_titik.py` | Mengambil titik 3D di sekitar kloset dari model ARKitScenes. |
| `ukur.py` | Mengukur ruang di samping kloset dan membuat keadaan tiap kamar mandi. |
| `pilih_foto.py` | Memilih foto dari video. |
| `skor_utama.py` | Menghitung semua hasil. |
| `uji_skor.py` | Menguji skrip hitung dengan jawaban buatan. |
| `SHA256.txt` | Sidik semua berkas di atas. |

Arti kolom di daftar: `rekaman` berisi nomor rekaman dan sisi yang lebih lega (1 atau -1), `jarak_cm` jarak penghalang terdekat di sisi itu, `baru` berarti fotonya belum pernah dilihat, dan `denah_pernah_dilihat` berarti denahnya pernah dilihat dari atas.

Data untuk `skor_utama.py` harus memuat semua kamar mandi di ketiga daftar. Yang tidak dihitung ditulis di `dilewati` dengan alasannya, misalnya `tidak ada foto`, `ada orang`, `tertutup`, `kembar`, `tidak bisa dinilai`, atau `belum selesai`. Untuk kasus kaca, `kaca_dipastikan` diisi `true` kalau kacanya juga tampak di video.

Data asalnya ARKitScenes (Apple) dan harus diambil sendiri. Kotak kloset untuk `kotak_kloset.json` diambil dari anotasinya: semua benda berlabel `toilet`, disusun sebagai `[x, y, z, putaran, panjang, lebar, tinggi]` per rekaman, dan hanya rekaman dengan tepat satu kloset yang dipakai.
