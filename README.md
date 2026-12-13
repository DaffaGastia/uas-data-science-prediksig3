<div align="center">

# 📘 PrediksiG3

### Analisis Faktor Sosial, Keluarga, dan Kebiasaan Belajar serta Prediksi Prestasi Akademik Siswa

_Multiple Linear Regression vs Random Forest Regressor pada Student Performance Dataset_

<br>

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Regression-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Altair](https://img.shields.io/badge/Altair-Visualisasi-1F77B4?style=for-the-badge)

![Dataset](https://img.shields.io/badge/Dataset-UCI%20Student%20Performance-0A7B83?style=flat-square)
![Observasi](https://img.shields.io/badge/Observasi-649%20siswa-5b6b8c?style=flat-square)
![Model](https://img.shields.io/badge/Model%20terbaik-Multiple%20Linear%20Regression-2f6fd0?style=flat-square)
![R2](https://img.shields.io/badge/R%C2%B2-0.1680-e4572e?style=flat-square)
![Status](https://img.shields.io/badge/Tugas-UAS%20Data%20Science-ffd23f?style=flat-square&labelColor=14213d)

<br>

<table>
  <tr>
    <td align="center"><b>649</b><br><sub>siswa dianalisis</sub></td>
    <td align="center"><b>7</b><br><sub>variabel input</sub></td>
    <td align="center"><b>2</b><br><sub>algoritma dibandingkan</sub></td>
    <td align="center"><b>2,1761</b><br><sub>MAE model terbaik</sub></td>
    <td align="center"><b>Real-time</b><br><sub>prediksi di web</sub></td>
  </tr>
</table>

<br>

**[Ringkasan](#-ringkasan) · [Tampilan](#-tampilan-aplikasi) · [Panduan](#-panduan-penggunaan-aplikasi) · [Alur](#-alur-penelitian-crisp-dm) · [Dataset](#-dataset) · [Temuan EDA](#-temuan-eda-dan-uji-statistik) · [Model](#-pemodelan) · [Evaluasi](#-evaluasi-model) · [Arsitektur](#-arsitektur-dan-cara-kerja-aplikasi) · [Menjalankan](#-cara-menjalankan) · [FAQ](#-faq) · [Tim](#-tim-penyusun)**

</div>

---

## 📑 Daftar Isi

1. [Ringkasan](#-ringkasan)
2. [Tampilan Aplikasi](#-tampilan-aplikasi)
3. [Latar Belakang dan Rumusan Masalah](#-latar-belakang-dan-rumusan-masalah)
4. [Fitur Aplikasi](#-fitur-aplikasi)
5. [Panduan Penggunaan Aplikasi](#-panduan-penggunaan-aplikasi)
6. [Alur Penelitian (CRISP-DM)](#-alur-penelitian-crisp-dm)
7. [Dataset](#-dataset)
8. [Persiapan Data](#-persiapan-data)
9. [Temuan EDA dan Uji Statistik](#-temuan-eda-dan-uji-statistik)
10. [Pemodelan](#-pemodelan)
11. [Evaluasi Model](#-evaluasi-model)
12. [Arsitektur dan Cara Kerja Aplikasi](#-arsitektur-dan-cara-kerja-aplikasi)
13. [Struktur Repository](#-struktur-repository)
14. [Cara Menjalankan](#-cara-menjalankan)
15. [Deploy ke Streamlit Community Cloud](#-deploy-ke-streamlit-community-cloud)
16. [Rekomendasi Berbasis Data](#-rekomendasi-berbasis-data)
17. [Batasan dan Catatan Etis](#-batasan-dan-catatan-etis)
18. [Saran Pengembangan dan Roadmap](#-saran-pengembangan-dan-roadmap)
19. [FAQ](#-faq)
20. [Glosarium](#-glosarium)
21. [Tim Penyusun](#-tim-penyusun)
22. [Referensi](#-referensi)
23. [Lisensi dan Penggunaan](#-lisensi-dan-penggunaan)

---

## ✨ Ringkasan

**PrediksiG3** adalah aplikasi web berbasis machine learning yang memperkirakan **nilai akhir siswa (G3, skala 0–20)** dari tujuh variabel: kebiasaan belajar, kehadiran, riwayat kegagalan akademik, pendidikan orang tua, dan dukungan pendidikan.

Proyek ini merupakan tindak lanjut dari penelitian **Data Science end-to-end** pada _Student Performance Dataset_ (UCI Machine Learning Repository), mulai dari pemahaman bisnis, persiapan data, EDA dan uji statistik, pemodelan, evaluasi, sampai penerapan ke aplikasi **Streamlit**.

|                           |                                                           |
| ------------------------- | --------------------------------------------------------- |
| 🎯 **Target prediksi**    | `G3`, nilai akhir mata pelajaran Bahasa Portugis (0–20)   |
| 🧮 **Model terbaik**      | Multiple Linear Regression                                |
| 📏 **Kinerja (data uji)** | MAE **2,1761** · RMSE **2,8484** · R² **0,1680**          |
| 🗂 **Data**               | `student-por.csv`, 649 siswa, 33 atribut                  |
| 🖥 **Aplikasi**           | Streamlit, prediksi real-time + simulasi "bagaimana jika" |

### Tujuh temuan utama

| #   | Temuan                                                                                                       |
| --- | ------------------------------------------------------------------------------------------------------------ |
| 1   | Rata-rata nilai akhir **11,91** dari skala 0–20; sebagian besar siswa berada pada kelompok nilai 10–14       |
| 2   | Waktu belajar berhubungan **positif** dan signifikan dengan nilai akhir (ρ = 0,275)                          |
| 3   | Ketidakhadiran berhubungan **negatif** lemah dengan nilai akhir (ρ = −0,159)                                 |
| 4   | Riwayat kegagalan adalah faktor dengan hubungan negatif **terkuat** (ρ = −0,448)                             |
| 5   | Pendidikan ibu dan ayah berhubungan positif dengan nilai akhir (ρ = 0,284 dan 0,235)                         |
| 6   | Dukungan keluarga **tidak** menunjukkan perbedaan nilai yang signifikan (p = 0,455)                          |
| 7   | Dukungan sekolah signifikan pada uji tunggal (p = 0,026) tetapi **tidak** setelah koreksi Holm (p = 0,052) |

> ⚠️ **Hasil prediksi adalah estimasi awal**, bukan nilai resmi dan bukan satu-satunya dasar keputusan akademik. Nilai R² yang masih rendah (0,1680) menunjukkan bahwa tujuh variabel ini hanya menjelaskan sebagian kecil variasi nilai siswa.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 📸 Tampilan Aplikasi

Aplikasi berupa website satu halaman dengan navigasi di bagian atas.

| Bagian         | Isi                                                                              |
| -------------- | -------------------------------------------------------------------------------- |
| **Beranda**    | Hero bertema buku tulis, tombol ajakan, dan strip statistik                      |
| **Cara kerja** | Tiga langkah penggunaan                                                          |
| **Prediksi**   | Skenario contoh, form input, panel hasil berisi gauge, simulasi, dan unduh CSV  |
| **Faktor**     | Tujuh kartu penjelasan variabel beserta kode dan rentang nilainya                |
| **Tentang**    | Dataset, model (beserta metrik jika tersimpan di berkas model), dan batasan      |
| **FAQ**        | Pertanyaan yang sering muncul                                                    |
| **Footer**     | Navigasi, sumber data, dan catatan batasan                                       |

<!-- Tambahkan tangkapan layar setelah repository dibuat (simpan di folder docs/):

<p align="center">
  <img src="docs/screenshot-beranda.png" width="48%" alt="Beranda PrediksiG3">
  <img src="docs/screenshot-prediksi.png" width="48%" alt="Halaman prediksi PrediksiG3">
</p>
-->

---

## 🎓 Latar Belakang dan Rumusan Masalah

Penilaian prestasi siswa sering hanya berfokus pada nilai, padahal ada informasi lain yang berkaitan dengan hasil belajar, seperti kebiasaan belajar, kehadiran, dukungan keluarga, dan riwayat kegagalan akademik. Keterkaitan faktor-faktor tersebut perlu dianalisis dengan data agar keputusan sekolah tidak hanya berdasarkan asumsi.

Contohnya, siswa dengan ketidakhadiran tinggi mungkin membutuhkan perhatian khusus, dan siswa dengan riwayat kegagalan atau waktu belajar rendah mungkin membutuhkan pendekatan pembelajaran yang berbeda. Masalah ini relevan dengan kondisi pendidikan di Indonesia, ketika sekolah membutuhkan informasi untuk mengevaluasi perkembangan akademik dan menentukan kebutuhan pendampingan.

### Pemangku kepentingan

| Pemangku kepentingan | Kebutuhan                                         |
| -------------------- | ------------------------------------------------- |
| Kepala sekolah       | Mengevaluasi program pendidikan                   |
| Guru                 | Memahami perkembangan siswa                       |
| Guru BK              | Menentukan kebutuhan pendampingan                 |
| Orang tua            | Mendukung kegiatan belajar siswa                  |

### Rumusan masalah

1. Bagaimana karakteristik umum siswa (demografi, kondisi keluarga, kebiasaan belajar)?
2. Bagaimana distribusi prestasi akademik berdasarkan nilai akhir (G3)?
3. Bagaimana hubungan waktu belajar (`studytime`) dan ketidakhadiran (`absences`) dengan nilai akhir?
4. Bagaimana hubungan riwayat kegagalan (`failures`) dengan prestasi akademik?
5. Bagaimana keterkaitan pendidikan orang tua (`Medu`, `Fedu`) dan dukungan keluarga (`famsup`) dengan nilai akhir?
6. Faktor apa yang menunjukkan hubungan paling kuat dengan prestasi akademik?
7. Bagaimana hasil analisis dimanfaatkan untuk rekomendasi peningkatan pembelajaran dan pendampingan akademik?

### Tujuan analisis

1. Memahami karakteristik dan struktur dataset.
2. Mengidentifikasi gambaran umum prestasi akademik berdasarkan nilai akhir.
3. Menganalisis hubungan kebiasaan belajar, kehadiran, dan riwayat kegagalan dengan nilai akhir.
4. Menganalisis keterkaitan pendidikan orang tua dan dukungan keluarga dengan prestasi.
5. Mengetahui faktor dengan hubungan paling kuat berdasarkan analisis statistik.
6. Menghasilkan visualisasi dan informasi yang mudah dipahami.
7. Menyusun rekomendasi berbasis data untuk evaluasi dan peningkatan kualitas pembelajaran.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🚀 Fitur Aplikasi

| Fitur                            | Keterangan                                                                                                  |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| ⚡ **Prediksi real-time**        | Estimasi G3 langsung berubah setiap kali input diubah, tanpa tombol submit                                  |
| 🧾 **Tujuh variabel input**      | `studytime`, `absences`, `failures`, `Medu`, `Fedu`, `famsup`, `schoolsup`                                  |
| 🎛 **Gauge nilai**               | Tampilan nilai estimasi dengan kategori deskriptif dan ringkasan input                                      |
| 🔮 **Simulasi "bagaimana jika"** | Grafik estimasi G3 saat satu faktor diubah dan faktor lain tetap (waktu belajar, ketidakhadiran, kegagalan) |
| 🧪 **Skenario contoh**           | Tombol cepat: _Rata-rata_, _Rajin & terdukung_, _Berisiko_ (bukan data siswa nyata)                         |
| ⬇️ **Unduh hasil**               | Ekspor input dan hasil prediksi ke berkas CSV                                                               |
| 📚 **Panduan terintegrasi**      | Penjelasan tiap variabel, tentang data dan model, serta FAQ                                                 |
| 🌗 **Tampilan responsif**        | Navbar, kartu, dan panel hasil yang menempel saat scroll, nyaman di mode terang maupun gelap                |
| 🛡 **Penanganan galat**          | Pesan jelas bila berkas model tidak ditemukan, gagal dimuat, atau prediksi gagal                            |

---

## 🧭 Panduan Penggunaan Aplikasi

### Langkah demi langkah

1. **Buka aplikasi** dan klik **Mulai prediksi** (atau pilih menu **Prediksi**).
2. **(Opsional) Pilih skenario contoh** untuk mengisi form otomatis.
3. **Isi empat kelompok input**: kebiasaan belajar dan kehadiran, riwayat akademik, pendidikan orang tua, dan dukungan pendidikan.
4. **Baca panel hasil** di sebelah kanan. Nilai estimasi, gauge, dan ringkasan input berubah otomatis.
5. **Buka simulasi "bagaimana jika"** untuk melihat bagaimana estimasi bergeser saat satu faktor diubah.
6. **Unduh hasil (CSV)** bila ingin menyimpan input dan estimasinya.

### Arti kode kategori

| Variabel    | Kode | Arti                                  |
| ----------- | ---- | ------------------------------------- |
| `studytime` | 1    | Kurang dari 2 jam per minggu          |
|             | 2    | 2 sampai 5 jam per minggu             |
|             | 3    | 5 sampai 10 jam per minggu            |
|             | 4    | Lebih dari 10 jam per minggu          |
| `failures`  | 0–3  | Jumlah kegagalan; 3 adalah kategori tertinggi pada dataset |
| `Medu` / `Fedu` | 0 | Tidak pernah mengenyam pendidikan formal |
|             | 1    | Pendidikan dasar (sekitar kelas 4)    |
|             | 2    | Kelas 5 sampai kelas 9                |
|             | 3    | Pendidikan menengah                   |
|             | 4    | Pendidikan tinggi                     |
| `famsup` / `schoolsup` | yes | Dukungan ada / diterima    |
|             | no   | Dukungan tidak ada / tidak tercatat   |
| `absences`  | 0–32 | Jumlah hari tidak hadir               |

> ℹ️ Pilihan **yes/no** hanya menunjukkan ada atau tidaknya dukungan, bukan menilai baik atau buruk. Model mempelajari pola dari data, sehingga memilih _yes_ tidak otomatis menaikkan prediksi.

### Skenario contoh

| Skenario                | `studytime` | `absences` | `failures` | `Medu` | `Fedu` | `famsup` | `schoolsup` |
| ----------------------- | :---------: | :--------: | :--------: | :----: | :----: | :------: | :---------: |
| 📊 **Rata-rata**        | 2           | 2          | 0          | 2      | 2      | yes      | no          |
| 🌟 **Rajin & terdukung** | 4          | 0          | 0          | 4      | 4      | yes      | no          |
| ⚠️ **Berisiko**         | 1           | 15         | 2          | 1      | 1      | no       | no          |

Ketiganya hanya contoh untuk mencoba aplikasi, **bukan data siswa nyata**.

### Cara membaca hasil

```mermaid
flowchart TD
    A(["Estimasi G3 muncul"]) --> B{"Estimasi rendah<br/>dibanding rata-rata kelas?"}
    B -- "Ya" --> C["Lihat faktor yang paling mungkin berkaitan:<br/>kegagalan, ketidakhadiran, waktu belajar"]
    B -- "Tidak" --> D["Pertahankan kebiasaan belajar<br/>dan pantau berkala"]
    C --> E["Buka simulasi bagaimana jika<br/>untuk melihat arah perubahan"]
    E --> F["Verifikasi dengan data lain<br/>nilai harian, catatan guru, kondisi siswa"]
    D --> F
    F --> G(["Keputusan pendampingan<br/>diambil oleh manusia"])

    classDef start fill:#14213d,stroke:#ffd23f,color:#ffffff
    classDef decide fill:#ffd23f,stroke:#14213d,color:#14213d
    class A,G start
    class B decide
```

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🔄 Alur Penelitian (CRISP-DM)

Penelitian mengikuti kerangka **CRISP-DM** (Chapman dkk., 2000).

### Gambaran besar

```mermaid
flowchart LR
    A["1. Business<br/>Understanding"] --> B["2. Data Understanding<br/>dan Preparation"]
    B --> C["3. EDA dan Uji<br/>Statistik"]
    C --> D["4. Modeling<br/>MLR dan Random Forest"]
    D --> E["5. Evaluation<br/>MAE, RMSE, R²"]
    E --> F["6. Deployment<br/>Aplikasi Streamlit"]
    E -. "R² rendah: tambah variabel,<br/>data, atau algoritma" .-> B

    classDef s fill:#14213d,stroke:#ffd23f,color:#ffffff
    class A,B,C,D,E,F s
```

### Alur terperinci per tahap

```mermaid
flowchart TB
    subgraph BU["Bab I · Business Understanding"]
        direction LR
        A1["Identifikasi masalah:<br/>evaluasi hanya dari nilai"] --> A2["Rumusan masalah<br/>7 pertanyaan"] --> A3["Tujuan analisis<br/>dan pemangku kepentingan"]
    end
    subgraph DU["Bab II · Data Understanding dan Preparation"]
        direction LR
        B1["Pilih student-por.csv"] --> B2["Pahami 33 atribut"] --> B3["Periksa kualitas data"] --> B4["Pilih 7 fitur dan target G3"]
    end
    subgraph EDA["Bab III · EDA dan Statistical Analysis"]
        direction LR
        C1["Univariat"] --> C2["Bivariat:<br/>Spearman, Mann-Whitney U"] --> C3["Multivariat:<br/>matriks korelasi"] --> C4["Ringkasan 7 temuan"]
    end
    subgraph MD["Bab IV · Modeling"]
        direction LR
        D1["Tentukan variabel"] --> D2["One-Hot Encoding<br/>dan StandardScaler"] --> D3["Split 80:20"] --> D4["Latih MLR<br/>dan Random Forest"]
    end
    subgraph EV["Bab V · Evaluation dan Deployment"]
        direction LR
        E1["MAE, RMSE, R²"] --> E2["5-Fold Cross Validation"] --> E3["Pilih model terbaik:<br/>MLR"] --> E4["Aplikasi Streamlit"]
    end
    subgraph KS["Bab VI · Kesimpulan dan Saran"]
        direction LR
        F1["Kesimpulan"] --> F2["Keterbatasan"] --> F3["Saran pengembangan"]
    end
    BU --> DU --> EDA --> MD --> EV --> KS
```

| Tahap                                          | Isi utama                                                                                  |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Bab I, Business Understanding**              | Latar belakang, rumusan masalah, tujuan, pemangku kepentingan, ruang lingkup               |
| **Bab II, Data Understanding dan Preparation** | Sumber data, data dictionary, pemeriksaan kualitas, pemilihan variabel                     |
| **Bab III, EDA dan Statistical Analysis**      | Analisis univariat, bivariat, multivariat; korelasi Spearman, Mann-Whitney U, koreksi Holm |
| **Bab IV, Modeling**                           | Penentuan fitur, One-Hot Encoding, StandardScaler, split 80:20, MLR dan Random Forest      |
| **Bab V, Evaluation dan Deployment**           | MAE, RMSE, R², 5-Fold CV, rekomendasi, aplikasi Streamlit                                  |
| **Bab VI, Kesimpulan dan Saran**               | Model terbaik, keterbatasan, arah pengembangan                                             |

### Ruang lingkup

- Hanya dataset **Bahasa Portugis** (`student-por.csv`); dataset Matematika tidak digabungkan.
- Fokus pada analisis deskriptif, eksploratif, dan statistik; pemodelan dipakai sebagai analisis tambahan.
- Hasil menunjukkan **hubungan**, bukan **sebab-akibat**, dan tidak otomatis berlaku untuk siswa di Indonesia.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 📦 Dataset

| Informasi        | Keterangan                                         |
| ---------------- | -------------------------------------------------- |
| Nama dataset     | Student Performance                                |
| Sumber           | UCI Machine Learning Repository (Cortez, 2008)     |
| File utama       | `student-por.csv` (mata pelajaran Bahasa Portugis) |
| Jumlah observasi | **649** siswa                                      |
| Jumlah atribut   | **33** kolom (17 bertipe object, 16 integer)       |
| Wilayah          | Dua sekolah menengah di Portugal (GP dan MS)       |
| Format           | CSV, pemisah titik koma (`;`)                      |
| Target           | `G3`, nilai akhir (0–20)                           |
| Kualitas data    | 0 _missing value_, 0 baris duplikat identik        |

Dataset Matematika (`student-mat.csv`, 395 observasi) **tidak digabungkan** dalam analisis utama.

### Peta atribut

Pengelompokan berikut bersifat ilustratif; **huruf tebal** menandai variabel yang dipakai dalam pemodelan.

```mermaid
mindmap
  root((33 atribut))
    Demografi
      school
      sex
      age
      address
    Keluarga
      famsize
      Pstatus
      guardian
      famrel
    Orang tua
      Medu
      Fedu
      Mjob
      Fjob
    Kebiasaan belajar
      studytime
      failures
      traveltime
      higher
    Dukungan
      famsup
      schoolsup
      paid
    Aktivitas dan sosial
      reason
      nursery
      activities
      internet
      romantic
      freetime
      goout
      Dalc
      Walc
      health
    Kehadiran
      absences
    Nilai
      G1
      G2
      G3 target
```

### Variabel yang dipakai

| Peran      | Variabel    | Arti                                 | Rentang                                            |
| ---------- | ----------- | ------------------------------------ | -------------------------------------------------- |
| Input      | `studytime` | Waktu belajar mingguan               | 1 (<2 jam), 2 (2–5 jam), 3 (5–10 jam), 4 (>10 jam) |
| Input      | `absences`  | Jumlah ketidakhadiran                | 0–32                                               |
| Input      | `failures`  | Jumlah kegagalan akademik sebelumnya | 0–3                                                |
| Input      | `Medu`      | Pendidikan ibu                       | 0–4                                                |
| Input      | `Fedu`      | Pendidikan ayah                      | 0–4                                                |
| Input      | `famsup`    | Dukungan pendidikan keluarga         | yes / no                                           |
| Input      | `schoolsup` | Dukungan pendidikan tambahan sekolah | yes / no                                           |
| **Target** | **`G3`**    | **Nilai akhir siswa**                | **0–20**                                           |

> `G1` dan `G2` (nilai periode sebelumnya) **sengaja tidak dipakai** karena berkorelasi sangat kuat dengan `G3`. Penelitian ini berfokus pada faktor sosial, keluarga, dan kebiasaan belajar.

<details>
<summary><b>📋 Data dictionary lengkap (33 atribut)</b></summary>

<br>

| No  | Atribut      | Tipe        | Deskripsi                                                     |
| --- | ------------ | ----------- | ------------------------------------------------------------- |
| 1   | `school`     | Kategorikal | Sekolah tempat siswa belajar, yaitu GP atau MS                |
| 2   | `sex`        | Kategorikal | Jenis kelamin siswa, F atau M                                 |
| 3   | `age`        | Numerik     | Usia siswa, berkisar 15–22 tahun                              |
| 4   | `address`    | Kategorikal | Jenis tempat tinggal, U (perkotaan) atau R (pedesaan)         |
| 5   | `famsize`    | Kategorikal | Ukuran keluarga, LE3 (maksimal 3 anggota) atau GT3 (lebih dari 3) |
| 6   | `Pstatus`    | Kategorikal | Status tinggal orang tua, T (bersama) atau A (terpisah)       |
| 7   | `Medu`       | Ordinal     | Tingkat pendidikan ibu, skala 0–4                             |
| 8   | `Fedu`       | Ordinal     | Tingkat pendidikan ayah, skala 0–4                            |
| 9   | `Mjob`       | Kategorikal | Jenis pekerjaan ibu                                           |
| 10  | `Fjob`       | Kategorikal | Jenis pekerjaan ayah                                          |
| 11  | `reason`     | Kategorikal | Alasan memilih sekolah                                        |
| 12  | `guardian`   | Kategorikal | Wali siswa: ibu, ayah, atau lainnya                           |
| 13  | `traveltime` | Ordinal     | Waktu perjalanan dari rumah ke sekolah                        |
| 14  | `studytime`  | Ordinal     | Waktu belajar mingguan, skala 1–4                             |
| 15  | `failures`   | Numerik     | Jumlah kegagalan kelas sebelumnya                             |
| 16  | `schoolsup`  | Kategorikal | Dukungan pendidikan tambahan dari sekolah                     |
| 17  | `famsup`     | Kategorikal | Dukungan pendidikan dari keluarga                             |
| 18  | `paid`       | Kategorikal | Keikutsertaan dalam kelas tambahan berbayar                   |
| 19  | `activities` | Kategorikal | Keikutsertaan dalam kegiatan ekstrakurikuler                  |
| 20  | `nursery`    | Kategorikal | Riwayat mengikuti pendidikan prasekolah                       |
| 21  | `higher`     | Kategorikal | Keinginan melanjutkan pendidikan tinggi                       |
| 22  | `internet`   | Kategorikal | Ketersediaan akses internet di rumah                          |
| 23  | `romantic`   | Kategorikal | Status hubungan romantis siswa                                |
| 24  | `famrel`     | Ordinal     | Kualitas hubungan keluarga, skala 1–5                         |
| 25  | `freetime`   | Ordinal     | Waktu luang setelah sekolah, skala 1–5                        |
| 26  | `goout`      | Ordinal     | Frekuensi keluar bersama teman, skala 1–5                     |
| 27  | `Dalc`       | Ordinal     | Konsumsi alkohol pada hari kerja, skala 1–5                   |
| 28  | `Walc`       | Ordinal     | Konsumsi alkohol pada akhir pekan, skala 1–5                  |
| 29  | `health`     | Ordinal     | Kondisi kesehatan siswa, skala 1–5                            |
| 30  | `absences`   | Numerik     | Jumlah ketidakhadiran siswa                                   |
| 31  | `G1`         | Numerik     | Nilai siswa pada periode pertama                              |
| 32  | `G2`         | Numerik     | Nilai siswa pada periode kedua                                |
| 33  | `G3`         | Numerik     | Nilai akhir siswa (target)                                    |

</details>

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🧹 Persiapan Data

```mermaid
flowchart TD
    A(["Mulai"]) --> B["Muat student-por.csv<br/>dengan pemisah titik koma"]
    B --> C["Periksa bentuk dan tipe data<br/>649 baris, 33 kolom"]
    C --> D{"Ada missing value?"}
    D -- "Tidak ada: 0" --> E{"Ada baris duplikat identik?"}
    D -- "Ada" --> D2["Tangani:<br/>imputasi atau hapus"]
    D2 --> E
    E -- "Tidak ada: 0" --> F{"Ada nilai di luar<br/>rentang yang valid?"}
    E -- "Ada" --> E2["Hapus duplikat"]
    E2 --> F
    F -- "Tidak" --> G["Pertahankan nilai ekstrem<br/>seperti absences tinggi:<br/>bisa merupakan kondisi nyata"]
    F -- "Ya" --> F2["Perbaiki atau keluarkan"]
    F2 --> G
    G --> H["Pilih 7 fitur dan target G3<br/>G1 dan G2 tidak dipakai"]
    H --> I["Encoding dan scaling<br/>sesuai kebutuhan model"]
    I --> J(["Data siap dimodelkan"])

    classDef start fill:#14213d,stroke:#ffd23f,color:#ffffff
    classDef decide fill:#ffd23f,stroke:#14213d,color:#14213d
    class A,J start
    class D,E,F decide
```

> Pada dataset ini, semua pemeriksaan menghasilkan jalur **"Tidak ada"**: 0 _missing value_, 0 duplikat identik, sehingga tidak diperlukan imputasi maupun penghapusan baris.

### Langkah rinci

1. **Memuat data** dengan Pandas menggunakan `sep=";"`.
2. **Memeriksa struktur dan tipe data** (baris, kolom, nama atribut).
3. **Memeriksa _missing value_ dan duplikasi.** Hasilnya nol, sehingga tidak perlu imputasi.
4. **Memeriksa rentang dan konsistensi nilai** sesuai dokumentasi dataset (usia 15–22, nilai 0–20, ketidakhadiran tidak negatif). Nilai ketidakhadiran yang tinggi **tidak dihapus** karena bisa menggambarkan kondisi nyata.
5. **Memilih variabel** penelitian (tujuh input + target `G3`).
6. **Menyesuaikan data untuk pemodelan:** _One-Hot Encoding_ untuk `famsup` dan `schoolsup`; _StandardScaler_ untuk variabel numerik pada Multiple Linear Regression.

Variabel ordinal (`studytime`, `Medu`, `Fedu`) tetap diperlakukan sebagai data bertingkat pada tahap analisis statistik, bukan pengukuran dengan jarak yang sama.

### Statistik deskriptif

| Variabel    | Min | Maks | Rata-rata | Median |
| ----------- | --: | ---: | --------: | -----: |
| `age`       |  15 |   22 |     16,74 |     17 |
| `studytime` |   1 |    4 |      1,93 |      2 |
| `absences`  |   0 |   32 |      3,66 |      2 |
| `G1`        |   0 |   19 |     11,40 |     11 |
| `G2`        |   0 |   19 |     11,57 |     11 |
| `G3`        |   0 |   19 |     11,91 |     12 |

Standar deviasi `G3` adalah **3,23**.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🔍 Temuan EDA dan Uji Statistik

### Metodologi

| Pendekatan     | Metode                                                                 | Dipakai untuk                                            |
| -------------- | ---------------------------------------------------------------------- | -------------------------------------------------------- |
| Univariat      | Frekuensi, persentase, min, maks, rata-rata, median, standar deviasi   | Karakteristik tiap variabel                              |
| Bivariat       | **Korelasi Spearman**                                                  | Variabel numerik/ordinal vs `G3`                         |
| Bivariat       | **Uji Mann-Whitney U**                                                 | Dua kelompok independen (ada/tidak dukungan) vs `G3`     |
| Multivariat    | Matriks korelasi Spearman                                              | Hubungan antarvariabel penjelas sekaligus dengan `G3`    |
| Koreksi        | **Holm**                                                               | Mengendalikan risiko galat akibat banyak pengujian       |
| Taraf nyata    | α = 0,05                                                               | Batas signifikansi                                       |

### Gambaran umum siswa

```mermaid
pie showData title "Sekolah (649 siswa)"
    "GP" : 423
    "MS" : 226
```

```mermaid
pie showData title "Jenis kelamin (649 siswa)"
    "Perempuan" : 383
    "Laki-laki" : 266
```

```mermaid
pie showData title "Tempat tinggal (649 siswa)"
    "Perkotaan" : 452
    "Pedesaan" : 197
```

| Atribut       | Kategori  | Jumlah | Persentase |
| ------------- | --------- | -----: | ---------: |
| Sekolah       | GP        |    423 |     65,18% |
|               | MS        |    226 |     34,82% |
| Jenis kelamin | Perempuan |    383 |     59,01% |
|               | Laki-laki |    266 |     40,99% |
| Tempat tinggal | Perkotaan |   452 |     69,65% |
|               | Pedesaan  |    197 |     30,35% |

### Distribusi nilai akhir (G3)

```mermaid
pie showData title "Kelompok nilai G3 (649 siswa)"
    "0 sampai 9" : 100
    "10 sampai 14" : 418
    "15 sampai 20" : 131
```

| Kelompok nilai | Jumlah siswa | Persentase |
| -------------- | -----------: | ---------: |
| 0–9            |          100 |     15,41% |
| 10–14          |          418 |     64,41% |
| 15–20          |          131 |     20,18% |

> Pengelompokan ini hanya untuk memudahkan visualisasi dan **bukan batas kelulusan resmi**.

### Kebiasaan belajar dan riwayat akademik

```mermaid
pie showData title "Waktu belajar mingguan (649 siswa)"
    "Kurang dari 2 jam" : 212
    "2 sampai 5 jam" : 305
    "5 sampai 10 jam" : 97
    "Lebih dari 10 jam" : 35
```

```mermaid
pie showData title "Riwayat kegagalan akademik (649 siswa)"
    "0 kali" : 549
    "1 kali" : 70
    "2 kali" : 16
    "3 kali" : 14
```

### Hubungan tiap faktor dengan nilai akhir

| Faktor      | Uji            | Hasil                       | Kekuatan \|ρ\|       | Interpretasi                                                           |
| ----------- | -------------- | --------------------------- | -------------------- | ---------------------------------------------------------------------- |
| `failures`  | Spearman       | ρ = **−0,448**, p < 0,001   | `███████████`             | Hubungan negatif **terkuat** di antara faktor utama                    |
| `Medu`      | Spearman       | ρ = 0,284, p < 0,001        | `███████`              | Positif, lemah                                                         |
| `studytime` | Spearman       | ρ = 0,275, p < 0,001        | `███████`              | Positif, lemah                                                         |
| `Fedu`      | Spearman       | ρ = 0,235, p < 0,001        | `██████`              | Positif, lemah                                                         |
| `absences`  | Spearman       | ρ = −0,159, p < 0,001       | `████`              | Negatif, lemah                                                         |
| `famsup`    | Mann-Whitney U | p = 0,455                   | tidak signifikan     | Tidak ada perbedaan signifikan                                         |
| `schoolsup` | Mann-Whitney U | p = 0,026 (Holm: **0,052**) | tidak signifikan     | Signifikan pada uji tunggal, **tidak signifikan** setelah koreksi Holm |

```mermaid
mindmap
  root((G3 nilai akhir))
    Hubungan negatif
      failures -0.448
      absences -0.159
    Hubungan positif
      Medu 0.284
      studytime 0.275
      Fedu 0.235
    Tidak signifikan
      famsup p 0.455
      schoolsup Holm 0.052
```

### Rata-rata G3 per kelompok

Batang di bawah dihitung dari nol (skala 1 blok ≈ 0,5 poin) sehingga selisih antarkelompok terlihat apa adanya.

| Waktu belajar | Rata-rata G3 | Grafik                  |
| ------------- | -----------: | ----------------------- |
| < 2 jam       |        10,84 | `██████████████████████`                |
| 2–5 jam       |        12,09 | `████████████████████████`                |
| 5–10 jam      |        13,23 | `██████████████████████████`                |
| > 10 jam      |        13,06 | `██████████████████████████`                |

| Riwayat kegagalan | Rata-rata G3 | Grafik                  |
| ----------------- | -----------: | ----------------------- |
| 0 kali            |        12,51 | `█████████████████████████`                |
| 1 kali            |         8,64 | `█████████████████`                |
| 2 kali            |         8,81 | `██████████████████`                |
| 3 kali            |         8,07 | `████████████████`                |

| Ketidakhadiran | Rata-rata G3 | Grafik                  |
| -------------- | -----------: | ----------------------- |
| 0 kali         |        12,04 | `████████████████████████`                |
| 1–3 kali       |        12,12 | `████████████████████████`                |
| 4–10 kali      |        11,91 | `████████████████████████`                |
| > 10 kali      |        10,65 | `█████████████████████`                |

Catatan: rata-rata G3 pada waktu belajar > 10 jam (13,06) sedikit lebih rendah daripada 5–10 jam (13,23), sehingga kenaikan durasi belajar tidak selalu diikuti kenaikan nilai secara konsisten.

### Dukungan pendidikan

| Variabel           | Kelompok | Jumlah siswa | Rata-rata G3 |
| ------------------ | -------- | -----------: | -----------: |
| Dukungan keluarga  | Ya       |          398 |        12,06 |
|                    | Tidak    |          251 |        11,67 |
| Dukungan sekolah   | Ya       |           68 |        11,28 |
|                    | Tidak    |          581 |        11,98 |

### Matriks korelasi Spearman

|           | studytime | absences | failures |   Medu |   Fedu |     G3 |
| --------- | --------: | -------: | -------: | -----: | -----: | -----: |
| studytime |     1,000 |   −0,117 |   −0,160 |  0,098 |  0,069 |  0,275 |
| absences  |    −0,117 |    1,000 |    0,121 | −0,006 |  0,032 | −0,159 |
| failures  |    −0,160 |    0,121 |    1,000 | −0,208 | −0,161 | −0,448 |
| Medu      |     0,098 |   −0,006 |   −0,208 |  1,000 |  0,647 |  0,284 |
| Fedu      |     0,069 |    0,032 |   −0,161 |  0,647 |  1,000 |  0,235 |
| G3        |     0,275 |   −0,159 |   −0,448 |  0,284 |  0,235 |  1,000 |

### Poin penting

- Pendidikan ibu dan ayah berkorelasi cukup kuat satu sama lain (ρ = **0,647**).
- `failures` berkorelasi negatif dengan waktu belajar, pendidikan ibu, dan pendidikan ayah.
- Rata-rata G3 kelompok penerima dukungan sekolah (11,28) lebih rendah daripada yang tidak menerima (11,98). Ini **bukan** bukti bahwa dukungan tersebut menurunkan prestasi. Kemungkinan dukungan diberikan kepada siswa yang sejak awal membutuhkan bantuan lebih besar, dan dataset ini tidak cukup untuk membuktikan mekanismenya.
- Semua temuan menunjukkan **hubungan**, bukan **sebab-akibat**.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🤖 Pemodelan

### Tujuan

Memperkirakan `G3` dari tujuh fitur dan membandingkan dua algoritma regresi dengan pendekatan berbeda: **Multiple Linear Regression** (model dasar, hubungan linear) dan **Random Forest Regressor** (gabungan banyak pohon keputusan, mampu menangkap pola non-linear).

### Alur pelatihan

```mermaid
flowchart LR
    A["student-por.csv<br/>649 baris"] --> B["Pilih 7 fitur<br/>dan target G3"]
    B --> C["train_test_split<br/>80:20, random_state=42"]
    C --> D["Data training<br/>519 baris"]
    C --> E["Data testing<br/>130 baris"]
    D --> F["Preprocessing"]
    F --> G["Multiple Linear<br/>Regression"]
    F --> H["Random Forest<br/>Regressor"]
    G --> I["Prediksi pada<br/>data testing"]
    H --> I
    E --> I
    I --> J["Evaluasi:<br/>MAE, RMSE, R²<br/>dan 5-Fold CV"]
    J --> K{"Model terbaik?"}
    K -- "MLR" --> L["Simpan sebagai<br/>.joblib"]
    K -- "Random Forest" --> M["Tidak dipakai<br/>di aplikasi"]
    L --> N(["Aplikasi Streamlit"])

    classDef start fill:#14213d,stroke:#ffd23f,color:#ffffff
    classDef decide fill:#ffd23f,stroke:#14213d,color:#14213d
    class A,N start
    class K decide
```

### Struktur pipeline scikit-learn

Nama transformer `numerik` dan `kategorikal` sesuai label pada grafik _feature importance_ (misalnya `numerik__failures` dan `kategorikal__famsup_yes`).

```mermaid
flowchart LR
    X["Input DataFrame<br/>7 kolom"] --> CT["ColumnTransformer"]
    CT -->|"numerik"| N["studytime, absences,<br/>failures, Medu, Fedu"]
    CT -->|"kategorikal"| K["famsup, schoolsup"]
    N --> S["StandardScaler<br/>khusus MLR"]
    K --> O["OneHotEncoder<br/>famsup_yes, schoolsup_yes"]
    S --> M["Gabungkan fitur"]
    O --> M
    M --> R{"Estimator"}
    R --> MLR["Multiple Linear<br/>Regression"]
    R --> RF["Random Forest<br/>Regressor"]
    MLR --> Y(["Prediksi G3"])
    RF --> Y

    classDef s fill:#14213d,stroke:#ffd23f,color:#ffffff
    class X,Y s
```

### Konfigurasi

| Komponen       | Multiple Linear Regression                               | Random Forest Regressor                                     |
| -------------- | -------------------------------------------------------- | ----------------------------------------------------------- |
| Peran          | Model dasar (hubungan linear)                            | Pembanding (pola non-linear, ensemble pohon)                |
| Encoding       | One-Hot Encoding (`famsup`, `schoolsup`)                 | One-Hot Encoding (`famsup`, `schoolsup`)                    |
| Scaling        | `StandardScaler` pada variabel numerik                   | Tidak diperlukan                                            |
| Parameter      | Bawaan                                                   | `n_estimators=300`, `min_samples_leaf=2`, `random_state=42` |
| Pembagian data | 80% training (519), 20% testing (130), `random_state=42` | sama                                                        |
| Validasi       | 5-Fold Cross Validation                                  | 5-Fold Cross Validation                                     |

| Pembagian data | Persentase | Jumlah |
| -------------- | ---------: | -----: |
| Data training  |        80% |    519 |
| Data testing   |        20% |    130 |
| **Total**      |   **100%** |**649** |

<details>
<summary><b>🧪 Contoh kode pelatihan (ilustrasi sesuai metodologi)</b></summary>

<br>

Kode berikut **ilustrasi** yang mengikuti metodologi pada proposal. Sesuaikan dengan notebook asli kelompok.

```python
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# 1. Muat data (pemisah titik koma)
df = pd.read_csv("student-por.csv", sep=";")

# 2. Pilih fitur dan target (urutan kolom = urutan di aplikasi)
fitur_num = ["studytime", "absences", "failures", "Medu", "Fedu"]
fitur_kat = ["famsup", "schoolsup"]
X = df[fitur_num + fitur_kat]
y = df["G3"]

# 3. Bagi data 80:20
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Definisikan model
pre_mlr = ColumnTransformer([
    ("numerik", StandardScaler(), fitur_num),
    ("kategorikal", OneHotEncoder(drop="first"), fitur_kat),
])
pre_rf = ColumnTransformer([
    ("numerik", "passthrough", fitur_num),
    ("kategorikal", OneHotEncoder(drop="first"), fitur_kat),
])

mlr = Pipeline([("pre", pre_mlr), ("model", LinearRegression())])
rf = Pipeline([
    ("pre", pre_rf),
    ("model", RandomForestRegressor(n_estimators=300, min_samples_leaf=2, random_state=42)),
])

# 5. Latih dan evaluasi
for nama, model in [("Multiple Linear Regression", mlr), ("Random Forest Regressor", rf)]:
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, pred)
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    r2 = r2_score(y_test, pred)
    cv = -cross_val_score(model, X, y, cv=5, scoring="neg_root_mean_squared_error")
    print(f"{nama}: MAE={mae:.4f} RMSE={rmse:.4f} R2={r2:.4f} CV-RMSE={cv.mean():.4f}±{cv.std():.4f}")

# 6. Simpan model terbaik untuk aplikasi
joblib.dump(
    {
        "model": mlr,
        "nama_model": "Multiple Linear Regression",
        "metrik": {"mae": 2.1761, "rmse": 2.8484, "r2": 0.1680},
    },
    "model_prediksi_prestasi_siswa.joblib",
)
```

</details>

### Pentingnya fitur (Random Forest)

Urutan kepentingan fitur: **`failures`** (tertinggi) → `absences` → `Fedu` → `Medu` → `studytime` → `famsup` → `schoolsup`. Ini sejalan dengan hasil EDA bahwa riwayat kegagalan adalah faktor dengan hubungan paling kuat, sementara dua variabel dukungan pendidikan memiliki kepentingan relatif paling rendah.

### Contoh hasil prediksi pada data uji

| No  | Indeks data | Aktual G3 | Prediksi MLR | Selisih MLR | Prediksi RF | Selisih RF |
| --- | ----------: | --------: | -----------: | ----------: | ----------: | ---------: |
| 1   |         636 |        19 |       13,222 |       5,778 |      13,444 |      5,556 |
| 2   |         220 |        12 |       12,368 |       0,368 |      12,701 |      0,701 |
| 3   |         594 |        18 |       13,332 |       4,668 |      14,094 |      3,906 |
| 4   |         429 |        11 |       13,305 |       2,305 |      13,734 |      2,734 |
| 5   |          72 |        11 |       10,600 |       0,400 |      11,438 |      0,438 |

Kelima baris hanyalah **contoh**, bukan ringkasan kinerja. Perhatikan bahwa nilai aktual tinggi (18–19) diprediksi jauh lebih rendah, pola yang juga terlihat pada grafik aktual vs prediksi.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 📊 Evaluasi Model

Evaluasi memakai **130 data uji** dan **5-Fold Cross Validation**.

| Model                             |      MAE ↓ |     RMSE ↓ |       R² ↑ | Rata-rata CV RMSE ↓ | Std CV RMSE ↓ |
| --------------------------------- | ---------: | ---------: | ---------: | ------------------: | ------------: |
| **Multiple Linear Regression** 🏆 | **2,1761** | **2,8484** | **0,1680** |          **2,8901** |    **0,3341** |
| Random Forest Regressor           |     2,2371 |     3,0447 |     0,0494 |              2,9306 |        0,3413 |

### Metrik evaluasi

$$\text{MAE}=\frac{1}{n}\sum_{i=1}^{n}\left|y_i-\hat{y}_i\right| \qquad \text{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}\left(y_i-\hat{y}_i\right)^2} \qquad R^2=1-\frac{\sum_{i}(y_i-\hat{y}_i)^2}{\sum_{i}(y_i-\bar{y})^2}$$

| Metrik   | Arti                                                                                         | Arah terbaik          |
| -------- | -------------------------------------------------------------------------------------------- | --------------------- |
| **MAE**  | Rata-rata selisih absolut antara nilai aktual dan prediksi                                   | Semakin kecil         |
| **RMSE** | Seperti MAE, tetapi memberi penalti lebih besar pada kesalahan besar                         | Semakin kecil         |
| **R²**   | Proporsi variasi nilai akhir yang dapat dijelaskan model                                     | Semakin mendekati 1   |

### Cara membaca hasil

```mermaid
flowchart LR
    A["MAE 2,1761"] --> A2["Rata-rata meleset<br/>sekitar 2,18 poin<br/>pada skala 0 sampai 20"]
    B["RMSE 2,8484"] --> B2["Ada beberapa kesalahan besar<br/>karena RMSE lebih tinggi dari MAE"]
    C["R² 0,1680"] --> C2["Model menjelaskan sekitar 16,80%<br/>variasi nilai akhir"]
    A2 --> D(["Gunakan sebagai estimasi awal,<br/>bukan keputusan akhir"])
    B2 --> D
    C2 --> D

    classDef s fill:#14213d,stroke:#ffd23f,color:#ffffff
    class D s
```

### Perbandingan

| Aspek                       | Multiple Linear Regression | Random Forest Regressor | Lebih baik |
| --------------------------- | -------------------------: | ----------------------: | :--------: |
| MAE                         |                     2,1761 |                  2,2371 |    MLR     |
| RMSE                        |                     2,8484 |                  3,0447 |    MLR     |
| R²                          |                     0,1680 |                  0,0494 |    MLR     |
| Rata-rata CV RMSE           |                     2,8901 |                  2,9306 |    MLR     |
| Std CV RMSE (kestabilan)    |                     0,3341 |                  0,3413 |    MLR     |

### Kesimpulan evaluasi

- **Multiple Linear Regression unggul tipis di semua metrik** dan dipilih sebagai model terbaik.
- MLR menjelaskan sekitar **16,80%** variasi nilai akhir; Random Forest sekitar **4,94%**.
- Selisih antara dua model kecil, tetapi MLR juga **lebih stabil antarlipatan** pada validasi silang.
- **R² masih rendah.** Prediksi kedua model cenderung terkonsentrasi di sekitar nilai 10–14: nilai aktual yang tinggi cenderung diprediksi terlalu rendah, dan beberapa nilai aktual yang rendah diprediksi terlalu tinggi.
- Karena itu hasil lebih tepat dipakai sebagai **estimasi awal**, bukan penentu tunggal.

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🧩 Arsitektur dan Cara Kerja Aplikasi

### Arsitektur sistem

```mermaid
flowchart LR
    subgraph L["Lokal: tahap penelitian"]
        D1[("student-por.csv")] --> N1["Notebook Python<br/>EDA, training, evaluasi"]
        N1 --> M1["model_prediksi_prestasi_siswa.joblib"]
    end
    subgraph G["GitHub repository"]
        R1["app.py"]
        R2["model .joblib"]
        R3["requirements.txt"]
        R4[".streamlit/config.toml"]
    end
    subgraph C["Streamlit Community Cloud"]
        S1["Server Streamlit"] --> W1["Aplikasi web publik"]
    end
    M1 --> R2
    G --> S1
    U(["Pengguna"]) --> W1

    classDef s fill:#14213d,stroke:#ffd23f,color:#ffffff
    class U s
```

### Alur data di dalam aplikasi

```mermaid
flowchart LR
    A["Pengguna mengisi<br/>7 variabel"] --> B["DataFrame 1 baris<br/>kolom sesuai fitur training"]
    B --> C["model.predict"]
    C --> D["Estimasi G3"]
    D --> E["Gauge dan kategori<br/>deskriptif"]
    D --> F["Ringkasan input<br/>dalam bentuk pill"]
    B --> G["Variasikan satu fitur<br/>4, 33, atau 4 baris"]
    G --> H["Grafik simulasi<br/>bagaimana jika"]
    D --> I["Unduh CSV"]

    classDef s fill:#14213d,stroke:#ffd23f,color:#ffffff
    class A,D s
```

### Urutan interaksi

```mermaid
sequenceDiagram
    autonumber
    actor U as Pengguna
    participant B as Browser
    participant S as Server Streamlit
    participant M as Model joblib

    U->>B: Buka aplikasi
    B->>S: Permintaan halaman
    S->>M: load_artifact (di-cache sekali)
    M-->>S: pipeline dan nama_model
    S-->>B: Halaman dengan nilai awal

    loop Setiap input berubah
        U->>B: Ubah input atau klik skenario contoh
        B->>S: Kirim nilai widget
        S->>S: Susun DataFrame 1 baris
        S->>M: predict(input)
        M-->>S: Estimasi G3
        S->>M: predict(baris simulasi)
        M-->>S: Kurva simulasi
        S-->>B: Gauge, grafik, dan ringkasan
    end

    U->>B: Klik Unduh hasil
    B->>S: Minta CSV
    S-->>B: hasil_prediksi_g3.csv
```

### Siklus status aplikasi

```mermaid
stateDiagram-v2
    [*] --> MemuatModel
    MemuatModel --> ModelTidakAda: berkas tidak ditemukan
    MemuatModel --> GagalMemuat: joblib error
    MemuatModel --> MenungguInput: model siap
    ModelTidakAda --> [*]
    GagalMemuat --> [*]
    MenungguInput --> Menghitung: input berubah
    Menghitung --> MenampilkanHasil: predict berhasil
    Menghitung --> PrediksiGagal: predict error
    MenampilkanHasil --> MenungguInput: pengguna mengubah input
    PrediksiGagal --> MenungguInput: input diperbaiki
```

### Detail teknis

| Aspek                     | Implementasi                                                                                            |
| ------------------------- | ------------------------------------------------------------------------------------------------------- |
| **Pemuatan model**        | `joblib.load` dibungkus `st.cache_resource` sehingga model dimuat sekali, bukan setiap interaksi        |
| **Path berkas**           | Relatif terhadap lokasi `app.py` (`Path(__file__).resolve().parent`), jadi aman dijalankan dari folder lain |
| **State form**            | `st.session_state` + `on_click` untuk tombol skenario contoh, sehingga form terisi tanpa konflik widget |
| **Prediksi real-time**    | Tanpa `st.form`; setiap perubahan widget menjalankan ulang skrip dan menghitung prediksi                |
| **Urutan fitur**          | `FEATURES = [studytime, absences, failures, Medu, Fedu, famsup, schoolsup]` harus sama dengan training |
| **Simulasi**              | Satu fitur divariasikan lalu `model.predict` dijalankan sekaligus pada beberapa baris; digambar dengan Altair |
| **Gauge**                 | SVG inline dengan animasi CSS; warna mengikuti kategori deskriptif                                      |
| **Panel hasil menempel**  | CSS `position: sticky` pada kolom hasil                                                                 |
| **Ekspor**                | `st.download_button` menghasilkan CSV berisi input dan `G3_prediksi`                                    |
| **Penanganan galat**      | Berkas tidak ada, gagal dimuat, dan prediksi gagal masing-masing menampilkan pesan khusus               |
| **Tema**                  | CSS kustom aman untuk mode terang dan gelap; `config.toml` dapat memaksa tema terang                    |

### Format berkas model

Aplikasi memuat `model_prediksi_prestasi_siswa.joblib` berupa _dictionary_:

```python
{
    "model": pipeline_terlatih,                                # wajib, harus punya .predict()
    "nama_model": "Multiple Linear Regression",                # opsional
    "metrik": {"mae": 2.1761, "rmse": 2.8484, "r2": 0.1680},   # opsional
}
```

Urutan kolom input harus sama dengan saat pelatihan:

```
studytime, absences, failures, Medu, Fedu, famsup, schoolsup
```

> ℹ️ `famsup` dan `schoolsup` dikirim sebagai teks `"yes"` / `"no"`, sehingga _pipeline_ terlatih harus menyertakan tahap One-Hot Encoding.

### Memakai model tanpa aplikasi

```python
import joblib
import pandas as pd

artifact = joblib.load("model_prediksi_prestasi_siswa.joblib")
model = artifact["model"]

siswa = pd.DataFrame(
    [{
        "studytime": 2, "absences": 2, "failures": 0,
        "Medu": 2, "Fedu": 2, "famsup": "yes", "schoolsup": "no",
    }],
    columns=["studytime", "absences", "failures", "Medu", "Fedu", "famsup", "schoolsup"],
)
print(f"Estimasi G3: {model.predict(siswa)[0]:.2f} / 20")
```

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 📁 Struktur Repository

```
PrediksiG3/
├── app.py                                  # Aplikasi Streamlit
├── model_prediksi_prestasi_siswa.joblib    # Model terlatih (Multiple Linear Regression)
├── requirements.txt                        # Daftar dependensi
├── .streamlit/
│   └── config.toml                         # Tema aplikasi
├── docs/                                   # (opsional) tangkapan layar untuk README
└── README.md
```

| Berkas                                 | Fungsi                                                                 |
| -------------------------------------- | ---------------------------------------------------------------------- |
| `app.py`                               | Seluruh antarmuka web, pemuatan model, prediksi, simulasi, dan ekspor  |
| `model_prediksi_prestasi_siswa.joblib` | Pipeline terlatih beserta nama model dan (opsional) metrik             |
| `requirements.txt`                     | Dependensi Python yang dipasang saat menjalankan atau deploy           |
| `.streamlit/config.toml`               | Pengaturan tema Streamlit                                              |
| `docs/`                                | Tempat gambar tangkapan layar yang dipanggil README                    |

---

## 💻 Cara Menjalankan

### Prasyarat

- **Python 3.9+**
- **Git**
- Koneksi internet saat pemasangan dependensi (dan agar font tampil)

### 1. Ambil kode

```bash
git clone https://github.com/<username>/PrediksiG3.git
cd PrediksiG3
```

### 2. Buat virtual environment (disarankan)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Pasang dependensi

```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi

```bash
streamlit run app.py
```

Aplikasi terbuka otomatis di `http://localhost:8501`.

> ⚠️ **Kecocokan versi scikit-learn.** Berkas `.joblib` dibuat dengan versi scikit-learn tertentu. Jika muncul error atau peringatan saat memuat model, pasang versi yang sama dengan saat pelatihan (cek dengan `pip show scikit-learn` di lingkungan pelatihan, lalu tulis versinya di `requirements.txt`).

### Pemecahan masalah

| Masalah                              | Penyebab umum                                      | Solusi                                                                      |
| ------------------------------------ | -------------------------------------------------- | --------------------------------------------------------------------------- |
| `File model tidak ditemukan`         | Berkas `.joblib` tidak satu folder dengan `app.py` | Pindahkan berkas model ke folder yang sama dengan `app.py`                  |
| `Model gagal dimuat`                 | Versi scikit-learn atau joblib berbeda             | Samakan versi dengan lingkungan pelatihan                                   |
| `Prediksi gagal dilakukan`           | Kolom atau urutan fitur tidak cocok                | Pastikan model dilatih dengan tujuh fitur dan urutan yang sama              |
| `ModuleNotFoundError`                | Dependensi belum terpasang                         | Jalankan `pip install -r requirements.txt` di virtual environment aktif     |
| Font tidak berubah                   | Font dimuat dari Google Fonts                      | Pastikan ada koneksi internet; tanpa itu tampil font bawaan sistem          |
| Warna tampak aneh di mode gelap      | Tema bawaan mengikuti sistem                       | Pastikan `.streamlit/config.toml` ada, atau pakai tema terang               |
| Menu atas membuka tab baru           | Perilaku tautan anchor pada versi Streamlit tertentu | Perbarui Streamlit: `pip install -U streamlit`                            |

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🌐 Deploy ke Streamlit Community Cloud

```mermaid
flowchart LR
    A["Unggah berkas<br/>ke GitHub publik"] --> B["Buka share.streamlit.io<br/>dan masuk dengan GitHub"]
    B --> C["Create app"]
    C --> D["Isi repository,<br/>branch main,<br/>main file app.py"]
    D --> E["Deploy"]
    E --> F(["Aplikasi online<br/>dengan tautan publik"])

    classDef s fill:#14213d,stroke:#ffd23f,color:#ffffff
    class A,F s
```

1. Unggah semua berkas (termasuk `.joblib` dan `requirements.txt`) ke repository GitHub **publik**.
2. Buka [share.streamlit.io](https://share.streamlit.io) dan masuk dengan akun GitHub.
3. Pilih **Create app**, lalu isi repository, _branch_ `main`, dan _main file path_ `app.py`.
4. Klik **Deploy** dan tunggu proses instalasi selesai.
5. Setelah online, tempel tautan aplikasi di bagian atas README ini.

> 💡 Pastikan versi scikit-learn di `requirements.txt` sama dengan yang dipakai saat melatih model, atau berkas `.joblib` bisa gagal dimuat di server.

---

## 💡 Rekomendasi Berbasis Data

Berdasarkan hasil analisis, penelitian ini merekomendasikan:

| #   | Rekomendasi                                                                         | Dasar temuan                                              |
| --- | ----------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 1   | 🧑‍🏫 **Memberi pendampingan akademik** kepada siswa dengan riwayat kegagalan          | `failures`: ρ = −0,448, hubungan negatif terkuat          |
| 2   | 📖 **Mendorong kebiasaan belajar yang teratur** dan sesuai kebutuhan siswa           | `studytime`: ρ = 0,275, hubungan positif                  |
| 3   | 📅 **Memantau kehadiran** untuk mengidentifikasi kemungkinan kendala belajar         | `absences`: ρ = −0,159; rata-rata G3 terendah pada > 10 kali tidak hadir (10,65) |
| 4   | 🤝 **Meningkatkan komunikasi sekolah dan keluarga** dalam mendukung kegiatan belajar | `Medu` dan `Fedu` berhubungan positif dengan nilai akhir  |
| 5   | 🧭 **Menggunakan hasil prediksi sebagai informasi pendukung**, bukan penentu tunggal | R² = 0,1680; kemampuan menjelaskan variasi masih terbatas |

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🔒 Batasan dan Catatan Etis

- **Bukan sebab-akibat.** Analisis menunjukkan hubungan antarvariabel, bukan pengaruh langsung.
- **Daya jelaskan terbatas.** R² 0,1680 berarti sebagian besar variasi nilai belum dijelaskan oleh tujuh variabel ini.
- **Data dari Portugal.** Dataset berasal dari dua sekolah menengah di Portugal, sehingga **belum dapat digeneralisasikan langsung** ke siswa di Indonesia.
- **Fokus satu mata pelajaran.** Hanya data Bahasa Portugis yang dipakai.
- **Variabel terbatas.** Faktor penting lain (motivasi, ekonomi keluarga, lingkungan belajar, faktor psikologis) tidak ada dalam model.
- **Kecenderungan ke tengah.** Model cenderung menarik prediksi ke kisaran 10–14, sehingga siswa dengan nilai sangat tinggi atau sangat rendah kurang terwakili.
- **Bukan alat pengambil keputusan.** Jangan dipakai sebagai satu-satunya dasar penilaian kemampuan, penempatan, atau sanksi terhadap siswa.
- **Risiko label.** Hasil estimasi rendah tidak boleh dijadikan label permanen bagi siswa; pakai sebagai pemicu percakapan dan pendampingan.
- **Privasi.** Aplikasi tidak menyimpan input ke basis data. Data hanya diproses selama sesi berjalan. Hindari memasukkan identitas siswa pada berkas CSV yang diunduh.

---

## 🔭 Saran Pengembangan dan Roadmap

### Saran dari penelitian

1. Menambah variabel lain, seperti motivasi belajar, kondisi ekonomi keluarga, lingkungan belajar, dan faktor psikologis.
2. Memakai data yang lebih besar dan beragam, terutama dari sekolah di Indonesia.
3. Mencoba algoritma regresi lain dan melakukan optimasi hiperparameter, serta menguji pada data sekolah yang berbeda untuk menilai generalisasi.
4. Menambah fitur visualisasi dan penyimpanan hasil prediksi pada aplikasi.

### Roadmap

- [x] Business understanding, data understanding, dan data preparation
- [x] EDA dan uji statistik (Spearman, Mann-Whitney U, koreksi Holm)
- [x] Pemodelan Multiple Linear Regression dan Random Forest Regressor
- [x] Evaluasi dengan data uji dan 5-Fold Cross Validation
- [x] Aplikasi Streamlit dengan prediksi real-time, simulasi, dan unduh CSV
- [ ] Menambahkan tangkapan layar ke README
- [ ] Menautkan aplikasi yang sudah ter-deploy
- [ ] Menambah variabel prediktor baru
- [ ] Menguji pada data sekolah di Indonesia
- [ ] Optimasi hiperparameter dan algoritma tambahan
- [ ] Riwayat prediksi yang bisa disimpan pengguna

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 🙋 FAQ

<details>
<summary><b>Apa itu G3?</b></summary>

<br>

G3 adalah nilai akhir siswa pada dataset Student Performance, dengan skala 0 sampai 20. Aplikasi ini memperkirakan nilai tersebut dari tujuh variabel input.

</details>

<details>
<summary><b>Kenapa G1 dan G2 tidak dipakai sebagai fitur?</b></summary>

<br>

Nilai periode pertama dan kedua berkorelasi sangat kuat dengan nilai akhir. Penelitian ini ingin melihat peran faktor sosial, keluarga, dan kebiasaan belajar, bukan memprediksi dari nilai sebelumnya.

</details>

<details>
<summary><b>Kenapa R² hanya 0,1680? Apakah modelnya gagal?</b></summary>

<br>

Tidak gagal, tetapi terbatas. Tujuh variabel yang dipakai hanya menjelaskan sekitar 16,80% variasi nilai akhir. Banyak faktor lain yang memengaruhi nilai dan tidak ada dalam model. Karena itu hasilnya dipakai sebagai estimasi awal.

</details>

<details>
<summary><b>Kenapa Multiple Linear Regression yang dipilih, bukan Random Forest?</b></summary>

<br>

Pada data ini, Multiple Linear Regression memiliki MAE, RMSE, dan R² yang lebih baik, serta variasi antarlipatan validasi silang yang sedikit lebih kecil. Model yang lebih sederhana ini juga lebih mudah dijelaskan.

</details>

<details>
<summary><b>Kenapa memilih "yes" pada dukungan tidak otomatis menaikkan prediksi?</b></summary>

<br>

Model mempelajari pola dari data, bukan menilai baik atau buruknya suatu dukungan. Pada data ini dukungan keluarga tidak berbeda signifikan terhadap nilai, dan penerima dukungan sekolah justru memiliki rata-rata lebih rendah, kemungkinan karena dukungan diberikan kepada siswa yang sejak awal membutuhkan bantuan.

</details>

<details>
<summary><b>Apakah bisa dipakai untuk siswa di Indonesia?</b></summary>

<br>

Belum bisa digeneralisasikan langsung. Dataset berasal dari dua sekolah menengah di Portugal. Untuk konteks Indonesia, model sebaiknya dilatih ulang dengan data lokal.

</details>

<details>
<summary><b>Apakah data yang saya masukkan disimpan?</b></summary>

<br>

Tidak. Aplikasi tidak menyimpan input ke basis data; data hanya diproses selama sesi berjalan untuk menghitung estimasi.

</details>

<details>
<summary><b>Apa arti grafik pada simulasi "bagaimana jika"?</b></summary>

<br>

Grafik menunjukkan estimasi G3 ketika satu variabel diubah dan variabel lain dibiarkan sama. Titik kuning menandai kondisi siswa saat ini. Ini menggambarkan perilaku model, bukan bukti bahwa mengubah satu faktor pasti mengubah nilai siswa.

</details>

<details>
<summary><b>Garis pada simulasi terlihat lurus. Apakah itu normal?</b></summary>

<br>

Ya. Multiple Linear Regression bersifat linear, sehingga perubahan satu fitur menghasilkan perubahan estimasi yang proporsional.

</details>

---

## 📖 Glosarium

| Istilah                    | Arti                                                                                              |
| -------------------------- | ------------------------------------------------------------------------------------------------- |
| **G3**                     | Nilai akhir siswa, target prediksi (0–20)                                                         |
| **Fitur**                  | Variabel input yang dipakai model untuk memprediksi                                               |
| **Target**                 | Variabel yang diprediksi (`G3`)                                                                   |
| **Korelasi Spearman (ρ)**  | Ukuran hubungan monotonik antara dua variabel numerik/ordinal, rentang −1 sampai 1               |
| **Uji Mann-Whitney U**     | Uji nonparametrik untuk membandingkan distribusi dua kelompok independen                          |
| **Koreksi Holm**           | Penyesuaian nilai p pada banyak pengujian agar risiko kesimpulan keliru tetap terkendali          |
| **One-Hot Encoding**       | Mengubah kategori (misalnya yes/no) menjadi kolom numerik                                         |
| **StandardScaler**         | Menyamakan skala variabel numerik (rata-rata 0, standar deviasi 1)                                |
| **Multiple Linear Regression** | Regresi yang memodelkan target sebagai kombinasi linear dari beberapa fitur                   |
| **Random Forest Regressor**| Gabungan banyak pohon keputusan; prediksi akhir adalah rata-rata prediksi tiap pohon              |
| **Feature importance**     | Ukuran seberapa besar kontribusi suatu fitur pada prediksi model berbasis pohon                   |
| **MAE**                    | Rata-rata selisih absolut prediksi terhadap nilai aktual                                          |
| **RMSE**                   | Akar rata-rata kuadrat selisih; lebih sensitif terhadap kesalahan besar                           |
| **R²**                     | Proporsi variasi target yang dijelaskan model                                                     |
| **5-Fold Cross Validation**| Data dibagi 5 bagian; model dilatih dan diuji bergiliran untuk menilai kestabilan                 |
| **Pipeline**               | Rangkaian preprocessing dan model yang dijalankan sebagai satu kesatuan                           |
| **CRISP-DM**               | Kerangka proses data mining: dari pemahaman bisnis hingga deployment                              |

<p align="right"><a href="#-prediksig3">⬆ kembali ke atas</a></p>

---

## 👥 Tim Penyusun

**Kelompok 1 · Program Studi Informatika · Fakultas Ilmu Komputer · Universitas Jember · 2026**

|  No | Nama                      |
| --: | ------------------------- |
|   1 | Daffa Gastia Prabaswara   |
|   2 | Raditya Fahrizal Diandra  |
|   3 | Rio Rhespaty A            |
|   4 | Ahmad Nuhan T             |
|   5 | Prayudha Afrizal Erlangga |

Proyek ini dikembangkan untuk memenuhi tugas **Ujian Akhir Semester (UAS)** mata kuliah **Data Science**.

---

## 📚 Referensi

1. Cortez, P. (2008). _Student Performance_ [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T
2. Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance. _Proceedings of the 5th Future Business Technology Conference (FUBUTEC 2008)_, 5–12. EUROSIS. https://www3.dsi.uminho.pt/pcortez/student.pdf
3. Chapman, P., Clinton, J., Kerber, R., Khabaza, T., Reinartz, T., Shearer, C., & Wirth, R. (2000). _CRISP-DM 1.0: Step-by-step data mining guide_. SPSS Inc.
4. Mahyudi, M., Endaryono, & Ristiawan, R. (2026). Predicting student final grades using Random Forest algorithms and Linear Regression. _Jurnal Sistem Cerdas, 8_(3), 441–448. https://doi.org/10.37396/jsc.v8i3.618
5. Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. _Nature Methods, 17_, 261–272. https://doi.org/10.1038/s41592-019-0686-2
6. Streamlit. (n.d.). _Streamlit documentation_. https://docs.streamlit.io/

Daftar pustaka lengkap tersedia pada proposal penelitian.

---

## 📄 Lisensi dan Penggunaan

- Proyek ini dibuat untuk **keperluan akademik** (tugas UAS Data Science).
- Belum ada berkas `LICENSE`. Tambahkan lisensi pilihan kelompok jika kode ingin diizinkan untuk dipakai ulang oleh pihak lain.
- Dataset **Student Performance** tunduk pada ketentuan yang tertera di [halaman dataset UCI](https://archive.ics.uci.edu/dataset/320/student+performance). Mohon sitasi Cortez & Silva (2008) bila memakainya.

---

<div align="center">

**📘 PrediksiG3**: dari data ke keputusan yang lebih terarah.

Dibuat oleh Kelompok 1 · Informatika Universitas Jember

<a href="#-prediksig3">⬆ kembali ke atas</a>

</div>