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
![Model](https://img.shields.io/badge/Model%20terbaik-Multiple%20Linear%20Regression-2f6fd0?style=flat-square)
![Status](https://img.shields.io/badge/Tugas-UAS%20Data%20Science-ffd23f?style=flat-square&labelColor=14213d)

**[Ringkasan](#-ringkasan) · [Fitur](#-fitur-aplikasi) · [Alur](#-alur-penelitian-crisp-dm) · [Dataset](#-dataset) · [Temuan EDA](#-temuan-eda-dan-uji-statistik) · [Model](#-pemodelan) · [Evaluasi](#-evaluasi-model) · [Menjalankan](#-cara-menjalankan) · [Tim](#-tim-penyusun)**

</div>

---

## 📑 Daftar Isi

1. [Ringkasan](#-ringkasan)
2. [Latar Belakang dan Rumusan Masalah](#-latar-belakang-dan-rumusan-masalah)
3. [Fitur Aplikasi](#-fitur-aplikasi)
4. [Alur Penelitian (CRISP-DM)](#-alur-penelitian-crisp-dm)
5. [Dataset](#-dataset)
6. [Persiapan Data](#-persiapan-data)
7. [Temuan EDA dan Uji Statistik](#-temuan-eda-dan-uji-statistik)
8. [Pemodelan](#-pemodelan)
9. [Evaluasi Model](#-evaluasi-model)
10. [Cara Kerja Aplikasi Streamlit](#-cara-kerja-aplikasi-streamlit)
11. [Struktur Repository](#-struktur-repository)
12. [Cara Menjalankan](#-cara-menjalankan)
13. [Deploy ke Streamlit Community Cloud](#-deploy-ke-streamlit-community-cloud)
14. [Rekomendasi](#-rekomendasi-berbasis-data)
15. [Batasan dan Catatan Etis](#-batasan-dan-catatan-etis)
16. [Saran Pengembangan](#-saran-pengembangan)
17. [Tim Penyusun](#-tim-penyusun)
18. [Referensi](#-referensi)

---

## ✨ Ringkasan

**PrediksiG3** adalah aplikasi web berbasis machine learning yang memperkirakan **nilai akhir siswa (G3, skala 0–20)** dari tujuh variabel: kebiasaan belajar, kehadiran, riwayat kegagalan akademik, pendidikan orang tua, dan dukungan pendidikan.

Proyek ini merupakan tindak lanjut dari penelitian **Data Science end-to-end** pada _Student Performance Dataset_ (UCI Machine Learning Repository), mulai dari pemahaman bisnis, persiapan data, EDA dan uji statistik, pemodelan, evaluasi, sampai penerapan ke aplikasi **Streamlit**.

|                           |                                                           |
| ------------------------- | --------------------------------------------------------- |
| 🎯 **Target prediksi**    | `G3`, nilai akhir mata pelajaran Bahasa Portugis (0–20)   |
| 🧮 **Model terbaik**      | Multiple Linear Regression                                |
| 📏 **Kinerja (data uji)** | MAE **2,1761** · RMSE **2,8484** · R² **0,1680**          |
| 🗂️ **Data**               | `student-por.csv`, 649 siswa, 33 atribut                  |
| 🖥️ **Aplikasi**           | Streamlit, prediksi real-time + simulasi "bagaimana jika" |

> ⚠️ **Hasil prediksi adalah estimasi awal**, bukan nilai resmi dan bukan satu-satunya dasar keputusan akademik. Nilai R² yang masih rendah (0,1680) menunjukkan bahwa tujuh variabel ini hanya menjelaskan sebagian kecil variasi nilai siswa.

---

## 🎓 Latar Belakang dan Rumusan Masalah

Penilaian prestasi siswa sering hanya berfokus pada nilai, padahal ada informasi lain yang berkaitan dengan hasil belajar, seperti kebiasaan belajar, kehadiran, dukungan keluarga, dan riwayat kegagalan akademik. Keterkaitan faktor-faktor tersebut perlu dianalisis dengan data agar keputusan sekolah tidak hanya berdasarkan asumsi.

**Pemangku kepentingan yang dituju:** kepala sekolah (evaluasi program), guru (memahami perkembangan siswa), guru BK (menentukan kebutuhan pendampingan), dan orang tua (mendukung kegiatan belajar).

**Rumusan masalah penelitian:**

1. Bagaimana karakteristik umum siswa (demografi, kondisi keluarga, kebiasaan belajar)?
2. Bagaimana distribusi prestasi akademik berdasarkan nilai akhir (G3)?
3. Bagaimana hubungan waktu belajar (`studytime`) dan ketidakhadiran (`absences`) dengan nilai akhir?
4. Bagaimana hubungan riwayat kegagalan (`failures`) dengan prestasi akademik?
5. Bagaimana keterkaitan pendidikan orang tua (`Medu`, `Fedu`) dan dukungan keluarga (`famsup`) dengan nilai akhir?
6. Faktor apa yang menunjukkan hubungan paling kuat dengan prestasi akademik?
7. Bagaimana hasil analisis dimanfaatkan untuk rekomendasi peningkatan pembelajaran dan pendampingan akademik?

---

## 🚀 Fitur Aplikasi

| Fitur                            | Keterangan                                                                                                  |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| ⚡ **Prediksi real-time**        | Estimasi G3 langsung berubah setiap kali input diubah, tanpa tombol submit                                  |
| 🧾 **Tujuh variabel input**      | `studytime`, `absences`, `failures`, `Medu`, `Fedu`, `famsup`, `schoolsup`                                  |
| 🎛️ **Gauge nilai**               | Tampilan nilai estimasi dengan kategori deskriptif dan ringkasan input                                      |
| 🔮 **Simulasi "bagaimana jika"** | Grafik estimasi G3 saat satu faktor diubah dan faktor lain tetap (waktu belajar, ketidakhadiran, kegagalan) |
| 🧪 **Skenario contoh**           | Tombol cepat: _Rata-rata_, _Rajin & terdukung_, _Berisiko_ (bukan data siswa nyata)                         |
| ⬇️ **Unduh hasil**               | Ekspor input dan hasil prediksi ke berkas CSV                                                               |
| 📚 **Panduan terintegrasi**      | Penjelasan tiap variabel, tentang data dan model, serta FAQ                                                 |
| 🌗 **Tampilan responsif**        | Navbar, kartu, dan panel hasil yang menempel saat scroll, nyaman di mode terang maupun gelap                |

<!-- Tambahkan tangkapan layar setelah repository dibuat:
![Tampilan PrediksiG3](docs/screenshot.png)
-->

---

## 🔄 Alur Penelitian (CRISP-DM)

Penelitian mengikuti kerangka **CRISP-DM** (Chapman dkk., 2000):

```mermaid
flowchart LR
    A["1. Business<br/>Understanding"] --> B["2. Data Understanding<br/>& Preparation"]
    B --> C["3. EDA & Uji<br/>Statistik"]
    C --> D["4. Modeling<br/>MLR & Random Forest"]
    D --> E["5. Evaluation<br/>MAE, RMSE, R²"]
    E --> F["6. Deployment<br/>Aplikasi Streamlit"]
```

| Tahap                                        | Isi utama                                                                                  |
| -------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Bab I, Business Understanding**            | Latar belakang, rumusan masalah, tujuan, stakeholder, ruang lingkup                        |
| **Bab II, Data Understanding & Preparation** | Sumber data, data dictionary, pemeriksaan kualitas, pemilihan variabel                     |
| **Bab III, EDA & Statistical Analysis**      | Analisis univariat, bivariat, multivariat; korelasi Spearman, Mann-Whitney U, koreksi Holm |
| **Bab IV, Modeling**                         | Penentuan fitur, One-Hot Encoding, StandardScaler, split 80:20, MLR dan Random Forest      |
| **Bab V, Evaluation & Deployment**           | MAE, RMSE, R², 5-Fold CV, rekomendasi, aplikasi Streamlit                                  |
| **Bab VI, Kesimpulan & Saran**               | Model terbaik, keterbatasan, arah pengembangan                                             |

---

## 🗂️ Dataset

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

---

## 🧹 Persiapan Data

1. **Memuat data** dengan Pandas menggunakan `sep=";"`.
2. **Memeriksa struktur dan tipe data** (baris, kolom, nama atribut).
3. **Memeriksa _missing value_ dan duplikasi.** Hasilnya nol, sehingga tidak perlu imputasi.
4. **Memeriksa rentang dan konsistensi nilai** sesuai dokumentasi dataset. Nilai ketidakhadiran yang tinggi **tidak dihapus** karena bisa menggambarkan kondisi nyata.
5. **Memilih variabel** penelitian (tujuh input + target `G3`).
6. **Menyesuaikan data untuk pemodelan:** _One-Hot Encoding_ untuk `famsup` dan `schoolsup`; _StandardScaler_ untuk variabel numerik pada Multiple Linear Regression.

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

---

## 🔍 Temuan EDA dan Uji Statistik

### Gambaran umum

- **Sekolah:** GP 423 siswa (65,18%), MS 226 siswa (34,82%)
- **Jenis kelamin:** perempuan 383 (59,01%), laki-laki 266 (40,99%)
- **Tempat tinggal:** perkotaan 452 (69,65%), pedesaan 197 (30,35%)

### Distribusi nilai akhir (G3)

| Kelompok nilai | Jumlah siswa | Persentase |
| -------------- | -----------: | ---------: |
| 0–9            |          100 |     15,41% |
| 10–14          |          418 |     64,41% |
| 15–20          |          131 |     20,18% |

> Pengelompokan ini hanya untuk memudahkan visualisasi dan **bukan batas kelulusan resmi**.

### Hubungan tiap faktor dengan nilai akhir

| Faktor      | Uji            | Hasil                       | Interpretasi                                                           |
| ----------- | -------------- | --------------------------- | ---------------------------------------------------------------------- |
| `failures`  | Spearman       | ρ = **−0,448**, p < 0,001   | Hubungan negatif **terkuat** di antara faktor utama                    |
| `Medu`      | Spearman       | ρ = 0,284, p < 0,001        | Positif, lemah                                                         |
| `studytime` | Spearman       | ρ = 0,275, p < 0,001        | Positif, lemah                                                         |
| `Fedu`      | Spearman       | ρ = 0,235, p < 0,001        | Positif, lemah                                                         |
| `absences`  | Spearman       | ρ = −0,159, p < 0,001       | Negatif, lemah                                                         |
| `famsup`    | Mann-Whitney U | p = 0,455                   | Tidak ada perbedaan signifikan                                         |
| `schoolsup` | Mann-Whitney U | p = 0,026 (Holm: **0,052**) | Signifikan pada uji tunggal, **tidak signifikan** setelah koreksi Holm |

Taraf signifikansi α = 0,05, dengan koreksi **Holm** untuk pengujian berganda.

### Rata-rata G3 per kelompok

| Waktu belajar | Rata-rata G3 |     | Riwayat kegagalan | Rata-rata G3 |
| ------------- | -----------: | --- | ----------------- | -----------: |
| < 2 jam       |        10,84 |     | 0 kali            |        12,51 |
| 2–5 jam       |        12,09 |     | 1 kali            |         8,64 |
| 5–10 jam      |        13,23 |     | 2 kali            |         8,81 |
| > 10 jam      |        13,06 |     | 3 kali            |         8,07 |

| Ketidakhadiran | Rata-rata G3 |
| -------------- | -----------: |
| 0 kali         |        12,04 |
| 1–3 kali       |        12,12 |
| 4–10 kali      |        11,91 |
| > 10 kali      |        10,65 |

### Poin penting

- Pendidikan ibu dan ayah berkorelasi cukup kuat satu sama lain (ρ = **0,647**).
- Rata-rata G3 kelompok penerima dukungan sekolah (11,28) lebih rendah daripada yang tidak menerima (11,98). Ini **bukan** bukti bahwa dukungan tersebut menurunkan prestasi. Kemungkinan dukungan diberikan kepada siswa yang sejak awal membutuhkan bantuan lebih besar.
- Semua temuan menunjukkan **hubungan**, bukan **sebab-akibat**.

---

## 🤖 Pemodelan

### Tujuan

Memperkirakan `G3` dari tujuh fitur dan membandingkan dua algoritma regresi dengan pendekatan berbeda.

### Pipeline

```mermaid
flowchart LR
    A["student-por.csv<br/>649 baris"] --> B["Pilih 7 fitur<br/>+ target G3"]
    B --> C["train_test_split<br/>80:20, random_state=42"]
    C --> D["Training 519"]
    C --> E["Testing 130"]
    D --> F["Preprocessing<br/>One-Hot Encoding<br/>+ StandardScaler untuk MLR"]
    F --> G["Multiple Linear<br/>Regression"]
    F --> H["Random Forest<br/>Regressor"]
    G --> I["Evaluasi: MAE, RMSE, R²<br/>+ 5-Fold CV"]
    H --> I
    E --> I
    I --> J["Model terbaik: MLR<br/>disimpan .joblib"]
    J --> K["Aplikasi Streamlit"]
```

### Konfigurasi

| Komponen       | Multiple Linear Regression                               | Random Forest Regressor                                     |
| -------------- | -------------------------------------------------------- | ----------------------------------------------------------- |
| Peran          | Model dasar (hubungan linear)                            | Pembanding (pola non-linear, ensemble pohon)                |
| Encoding       | One-Hot Encoding (`famsup`, `schoolsup`)                 | One-Hot Encoding (`famsup`, `schoolsup`)                    |
| Scaling        | `StandardScaler` pada variabel numerik                   | Tidak diperlukan                                            |
| Parameter      | Bawaan                                                   | `n_estimators=300`, `min_samples_leaf=2`, `random_state=42` |
| Pembagian data | 80% training (519), 20% testing (130), `random_state=42` | sama                                                        |

### Pentingnya fitur (Random Forest)

Urutan kepentingan fitur: **`failures`** (tertinggi) → `absences` → `Fedu` → `Medu` → `studytime` → `famsup` → `schoolsup`. Ini sejalan dengan hasil EDA bahwa riwayat kegagalan adalah faktor dengan hubungan paling kuat.

---

## 📊 Evaluasi Model

Evaluasi memakai **130 data uji** dan **5-Fold Cross Validation**.

| Model                             |      MAE ↓ |     RMSE ↓ |       R² ↑ | Rata-rata CV RMSE ↓ | Std CV RMSE ↓ |
| --------------------------------- | ---------: | ---------: | ---------: | ------------------: | ------------: |
| **Multiple Linear Regression** 🏆 | **2,1761** | **2,8484** | **0,1680** |          **2,8901** |    **0,3341** |
| Random Forest Regressor           |     2,2371 |     3,0447 |     0,0494 |              2,9306 |        0,3413 |

**Cara membaca:**

- **MAE:** rata-rata selisih absolut antara nilai aktual dan prediksi. Pada MLR, rata-rata meleset sekitar **±2,18 poin** pada skala 0–20.
- **RMSE:** seperti MAE, tetapi memberi penalti lebih besar pada kesalahan besar.
- **R²:** proporsi variasi nilai yang dijelaskan model. MLR menjelaskan sekitar **16,80%**, Random Forest sekitar **4,94%**.

**Kesimpulan:** Multiple Linear Regression unggul tipis di semua metrik dan dipilih sebagai model terbaik. Meski begitu, **R² masih rendah**: prediksi kedua model cenderung terkonsentrasi di sekitar nilai 10–14. Nilai aktual yang tinggi cenderung diprediksi terlalu rendah, dan beberapa nilai aktual yang rendah diprediksi terlalu tinggi.

---

## 🖥️ Cara Kerja Aplikasi Streamlit

```mermaid
flowchart LR
    A["Pengguna mengisi<br/>7 variabel"] --> B["DataFrame 1 baris<br/>kolom sesuai fitur training"]
    B --> C["model.predict()"]
    C --> D["Estimasi G3"]
    D --> E["Gauge + kategori<br/>deskriptif"]
    D --> F["Simulasi<br/>bagaimana jika"]
    D --> G["Unduh CSV"]
```

### Bagian-bagian halaman

| Bagian         | Isi                                                                     |
| -------------- | ----------------------------------------------------------------------- |
| **Beranda**    | Hero, ringkasan, statistik singkat                                      |
| **Cara kerja** | Tiga langkah penggunaan                                                 |
| **Prediksi**   | Form input, skenario contoh, panel hasil, simulasi "bagaimana jika"     |
| **Faktor**     | Penjelasan tujuh variabel dan rentang nilainya                          |
| **Tentang**    | Dataset, model (beserta metrik jika tersimpan di berkas model), batasan |
| **FAQ**        | Pertanyaan yang sering muncul                                           |

### Format berkas model

Aplikasi memuat `model_prediksi_prestasi_siswa.joblib` berupa _dictionary_:

```python
{
    "model": pipeline_terlatih,            # wajib, harus punya .predict()
    "nama_model": "Multiple Linear Regression",   # opsional
    "metrik": {"mae": 2.1761, "rmse": 2.8484, "r2": 0.1680},  # opsional
}
```

Urutan kolom input harus sama dengan saat pelatihan:

```
studytime, absences, failures, Medu, Fedu, famsup, schoolsup
```

> ℹ️ `famsup` dan `schoolsup` dikirim sebagai teks `"yes"` / `"no"`, sehingga _pipeline_ terlatih harus menyertakan tahap One-Hot Encoding.

---

## 📁 Struktur Repository

```
PrediksiG3/
├── app.py                                  # Aplikasi Streamlit
├── model_prediksi_prestasi_siswa.joblib    # Model terlatih (Multiple Linear Regression)
├── requirements.txt                        # Daftar dependensi
├── .streamlit/
│   └── config.toml                         # Tema aplikasi
└── README.md
```

---

## 💻 Cara Menjalankan

### 1. Persiapan

Pastikan **Python 3.9+** dan **Git** sudah terpasang.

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

| Masalah                      | Solusi                                                                      |
| ---------------------------- | --------------------------------------------------------------------------- |
| `File model tidak ditemukan` | Pastikan `model_prediksi_prestasi_siswa.joblib` satu folder dengan `app.py` |
| `Model gagal dimuat`         | Samakan versi scikit-learn dan joblib dengan lingkungan pelatihan           |
| Prediksi gagal               | Pastikan kolom dan urutan fitur model sama dengan daftar di atas            |
| Font tidak berubah           | Font dimuat dari Google Fonts, perlu koneksi internet                       |

---

## ☁️ Deploy ke Streamlit Community Cloud

1. Unggah semua berkas (termasuk `.joblib` dan `requirements.txt`) ke repository GitHub **publik**.
2. Buka [share.streamlit.io](https://share.streamlit.io) dan masuk dengan akun GitHub.
3. Pilih **Create app**, lalu isi repository, _branch_ `main`, dan _main file path_ `app.py`.
4. Klik **Deploy** dan tunggu proses instalasi selesai.

---

## 💡 Rekomendasi Berbasis Data

Berdasarkan hasil analisis, penelitian ini merekomendasikan:

1. 🧑‍🏫 **Memberi pendampingan akademik** kepada siswa dengan riwayat kegagalan sebelumnya (faktor dengan hubungan terkuat).
2. 📖 **Mendorong kebiasaan belajar yang teratur** dan sesuai kebutuhan siswa.
3. 📅 **Memantau kehadiran** untuk mengidentifikasi kemungkinan kendala belajar.
4. 🤝 **Meningkatkan komunikasi sekolah dan keluarga** dalam mendukung kegiatan belajar.
5. 🧭 **Menggunakan hasil prediksi sebagai informasi pendukung** evaluasi perkembangan siswa, bukan sebagai penentu tunggal.

---

## ⚖️ Batasan dan Catatan Etis

- **Bukan sebab-akibat.** Analisis menunjukkan hubungan antarvariabel, bukan pengaruh langsung.
- **Daya jelaskan terbatas.** R² 0,1680 berarti sebagian besar variasi nilai belum dijelaskan oleh tujuh variabel ini.
- **Data dari Portugal.** Dataset berasal dari dua sekolah menengah di Portugal, sehingga **belum dapat digeneralisasikan langsung** ke siswa di Indonesia.
- **Fokus satu mata pelajaran.** Hanya data Bahasa Portugis yang dipakai.
- **Bukan alat pengambil keputusan.** Jangan dipakai sebagai satu-satunya dasar penilaian kemampuan, penempatan, atau sanksi terhadap siswa.
- **Privasi.** Aplikasi tidak menyimpan input ke basis data. Data hanya diproses selama sesi berjalan.

---

## 🔭 Saran Pengembangan

1. Menambah variabel lain, seperti motivasi belajar, kondisi ekonomi keluarga, lingkungan belajar, dan faktor psikologis.
2. Memakai data yang lebih besar dan beragam, terutama dari sekolah di Indonesia.
3. Mencoba algoritma regresi lain dan melakukan optimasi hiperparameter, serta menguji pada data sekolah yang berbeda untuk menilai generalisasi.
4. Menambah fitur visualisasi dan penyimpanan hasil prediksi pada aplikasi.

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

<div align="center">

**📘 PrediksiG3**: dari data ke keputusan yang lebih terarah.

Dibuat oleh Kelompok 1 · Informatika Universitas Jember

</div>
