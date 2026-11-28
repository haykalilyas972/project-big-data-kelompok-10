# Analisis Faktor-Faktor yang Berhubungan dengan Pertumbuhan Ekonomi Negara

Proyek akhir mata kuliah **Pengantar Big Data** yang menganalisis hubungan antara indikator ekonomi dan pembangunan dengan pertumbuhan ekonomi negara menggunakan dataset **World Development Indicators (WDI)** dari World Bank.

## 1. Deskripsi Proyek

Penelitian ini menggunakan data tahunan dari berbagai negara untuk menganalisis perkembangan pertumbuhan ekonomi dan hubungan statistiknya dengan sejumlah indikator pembangunan.

Analisis mencakup proses akuisisi data, data profiling, data cleaning, Exploratory Data Analysis (EDA), visualisasi, pemodelan regresi, serta evaluasi performa model.

Pemodelan menggunakan data indikator tahun sebelumnya (*lag-1*) untuk memprediksi pertumbuhan GDP pada tahun berikutnya.

## 2. Tujuan Penelitian

1. Menganalisis perkembangan pertumbuhan ekonomi negara selama periode 2015â€“2024.
2. Mengidentifikasi negara dengan pertumbuhan ekonomi relatif tinggi dan rendah.
3. Menganalisis hubungan GDP per capita, pengangguran, penggunaan internet, populasi, dan investasi asing dengan pertumbuhan ekonomi.
4. Membangun model regresi untuk memprediksi pertumbuhan ekonomi.
5. Mengevaluasi performa model menggunakan MAE, RMSE, dan RÂ².
6. Menginterpretasikan hasil analisis beserta keterbatasannya.

## 3. Dataset

**Nama dataset:** World Development Indicators (WDI)
**Penerbit:** World Bank
**Periode penelitian:** 2015â€“2024
**Frekuensi:** Tahunan
**Cakupan:** Negara-negara dan wilayah yang tersedia pada sumber WDI
**Tanggal akuisisi:** 28 November 2026

Sumber dataset:

- [World Bank Data Catalog â€“ WDI](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators)
- [World Bank Indicators API](https://api.worldbank.org/v2/country/all/indicator/)

### Variabel penelitian

| Variabel | Kode indikator World Bank |
|---|---|
| GDP Growth | NY.GDP.MKTP.KD.ZG |
| GDP per Capita | NY.GDP.PCAP.CD |
| Unemployment | SL.UEM.TOTL.ZS |
| Internet Users | IT.NET.USER.ZS |
| Population | SP.POP.TOTL |
| Foreign Direct Investment (FDI) | BX.KLT.DINV.WD.GD.ZS |

**Variabel target:** GDP Growth (Annual %).

## 4. Ringkasan Data

Hasil akuisisi dan preprocessing menghasilkan ringkasan berikut:

| Keterangan | Jumlah |
|---|---:|
| Indikator yang dikumpulkan | 6 |
| Periode data | 2015â€“2024 |
| Data mentah per indikator | 2.660 |
| Data negara per indikator setelah filtering | 2.610 |
| Negara/wilayah individual | 261 |
| Agregat yang dikeluarkan per indikator | 50 |
| Observasi pada dataset hasil cleaning | 2.610 |
| Observasi pada dataset lengkap (*complete cases*) | 1.967 |
| Observasi untuk pemodelan regresi | 2.270 |
| Negara pada dataset pemodelan | 255 |

Dataset hasil cleaning tetap mempertahankan observasi yang memiliki nilai kosong. Sementara itu, dataset *complete cases* hanya berisi observasi yang lengkap pada seluruh indikator.

Pada pemodelan regresi, missing value pada fitur ditangani menggunakan median imputation di dalam pipeline model. Nilai median dipelajari dari data training untuk menghindari kebocoran informasi.

## 5. Metodologi

Tahapan penelitian meliputi:

1. **Data Acquisition** â€” mengambil enam indikator WDI melalui World Bank API.
2. **Data Profiling** â€” memeriksa struktur, tipe data, missing value, dan duplikasi.
3. **Data Cleaning** â€” membersihkan data, mengeluarkan agregat, serta menggabungkan indikator berdasarkan negara dan tahun.
4. **Exploratory Data Analysis** â€” melakukan statistik deskriptif, analisis korelasi, dan eksplorasi tren.
5. **Data Preprocessing** â€” membuat fitur lag-1 untuk kebutuhan prediksi.
6. **Regression Modeling** â€” membangun dan membandingkan Baseline, Linear Regression, dan Random Forest.
7. **Model Evaluation** â€” mengevaluasi model menggunakan MAE, RMSE, dan RÂ².
8. **Interpretation and Documentation** â€” menginterpretasikan hasil serta mendokumentasikan proses penelitian.

### Pemodelan regresi

Target prediksi adalah GDP Growth pada tahun berikutnya menggunakan lima fitur dari tahun sebelumnya:

- GDP per Capita
- Unemployment
- Internet Users
- Population
- FDI

Fitur lag-1 dibentuk berdasarkan negara dan urutan tahun. Hanya pasangan tahun berurutan yang digunakan agar data tahun sebelumnya benar-benar sesuai dengan tahun target.

Pembagian dataset berdasarkan tahun target:

| Dataset | Periode | Observasi |
|---|---|---:|
| Training | 2016â€“2020 | 1.271 |
| Validation | 2021â€“2022 | 507 |
| Testing | 2023â€“2024 | 492 |

Model yang dievaluasi:

- **Baseline:** menggunakan median GDP Growth sebagai prediksi.
- **Linear Regression:** menggunakan median imputation, StandardScaler, dan LinearRegression.
- **Random Forest:** menggunakan 300 estimators, max_depth 6, min_samples_leaf 5, dan random_state 42.

Pemilihan model machine learning dilakukan berdasarkan MAE terendah pada validation set. Linear Regression terpilih sebagai model machine learning terbaik berdasarkan kriteria tersebut.

Setelah pemilihan model, Linear Regression dilatih kembali menggunakan gabungan data training dan validation sebelum dievaluasi pada testing set.

Untuk evaluasi baseline, median target training digunakan pada validation, sedangkan median gabungan training dan validation digunakan pada testing.

## 6. Hasil Analisis

### Exploratory Data Analysis

Beberapa hasil utama EDA:

- Rata-rata GDP Growth sebesar 2,70%.
- Median GDP Growth sebesar 3,13%.
- Pertumbuhan GDP rata-rata mengalami penurunan pada 2020 menjadi -4,95%.
- Pada 2021 terjadi pemulihan dengan rata-rata pertumbuhan sebesar 5,74%.
- Korelasi Pearson antara GDP Growth dan masing-masing indikator relatif lemah pada analisis tahun yang sama.

Korelasi tersebut bersifat deskriptif dan tidak menunjukkan hubungan sebab-akibat. Analisis korelasi EDA menggunakan indikator pada tahun yang sama, berbeda dengan pemodelan regresi yang menggunakan fitur lag-1.

### Hasil evaluasi model

**Validation set**

| Model | MAE | RMSE | RÂ² |
|---|---:|---:|---:|
| Baseline | 4,1238 | 6,4599 | -0,1906 |
| Linear Regression | 5,2135 | 7,4037 | -0,5640 |
| Random Forest | 5,4505 | 7,7445 | -0,7112 |

**Testing set**

| Model | MAE | RMSE | RÂ² |
|---|---:|---:|---:|
| Baseline | 2,4557 | 5,3537 | -0,0018 |
| Linear Regression | 2,5090 | 5,4191 | -0,0264 |

### Interpretasi hasil

Hasil validation menunjukkan bahwa Linear Regression memiliki MAE lebih rendah dibandingkan Random Forest di antara model machine learning yang diuji. Namun, keduanya belum mampu mengungguli Baseline.

Pada testing set, Baseline juga memiliki performa sedikit lebih baik dibandingkan Linear Regression.

Nilai RÂ² yang negatif menunjukkan bahwa model memiliki performa lebih buruk dibandingkan pendekatan prediksi menggunakan rata-rata nilai aktual pada testing set sebagai pembanding RÂ².

Hal ini menunjukkan bahwa lima indikator yang digunakan belum cukup untuk menghasilkan prediksi pertumbuhan ekonomi yang akurat.

Pertumbuhan ekonomi dapat dipengaruhi oleh berbagai faktor lain, seperti inflasi, kebijakan pemerintah, perdagangan internasional, kondisi politik, dan krisis ekonomi.

Hasil penelitian ini merupakan analisis statistik dan prediktif, bukan pembuktian hubungan kausal.

## 7. Keterbatasan Penelitian

1. Ketersediaan data berbeda antarnegara dan tahun.
2. Beberapa indikator memiliki missing value.
3. Karakteristik ekonomi setiap negara berbeda.
4. Variabel yang digunakan belum mencakup seluruh faktor yang memengaruhi pertumbuhan ekonomi.
5. Performa model regresi belum mengungguli Baseline pada testing set.
6. Hasil korelasi tidak dapat digunakan untuk menyimpulkan hubungan sebab-akibat.

## 8. Struktur Repository

Repository GitHub menggunakan folder `project-big-data/` sebagai lokasi penyimpanan kode, data, dokumentasi, dan hasil analisis.

```text
project-big-data-kelompok-10/
â”‚
â”œâ”€â”€ .gitignore
â”œâ”€â”€ README.md
â”œâ”€â”€ LICENSE
â”‚
â””â”€â”€ project-big-data/
    â”œâ”€â”€ requirements.txt
    â”‚
    â”œâ”€â”€ data/
    â”‚   â”œâ”€â”€ raw/
    â”‚   â”‚   â””â”€â”€ world_bank_wdi/
    â”‚   â””â”€â”€ processed/
    â”‚
    â”œâ”€â”€ docs/
    â”‚   â”œâ”€â”€ milestone/
    â”‚   â”‚   â”œâ”€â”€ tugas-1/
    â”‚   â”‚   â””â”€â”€ tugas-2/
    â”‚   â”œâ”€â”€ milestones/
    â”‚   â”‚   â””â”€â”€ tugas-3/
    â”‚   â”‚       â””â”€â”€ laporan/
    â”‚   â””â”€â”€ reproducibility-test.md
    â”‚
    â”œâ”€â”€ notebooks/
    â”‚
    â”œâ”€â”€ results/
    â”‚   â”œâ”€â”€ figures/
    â”‚   â””â”€â”€ tables/
    â”‚
    â””â”€â”€ src/
        â”œâ”€â”€ data_collection/
        â”‚   â””â”€â”€ 01_acquisition.py
        â””â”€â”€ analysis/
            â”œâ”€â”€ 02_data_profiling.py
            â”œâ”€â”€ 03_data_cleaning.py
            â”œâ”€â”€ 04_eda.py
            â””â”€â”€ 05_regression_model.py
```

Keterangan:

- `.gitignore` mengatur file dan folder yang tidak perlu dimasukkan ke repository, termasuk virtual environment.
- `requirements.txt` berisi dependensi Python yang diperlukan proyek.
- `data/raw/` menyimpan data mentah hasil akuisisi.
- `data/processed/` menyimpan data hasil preprocessing.
- `docs/` menyimpan dokumentasi setiap tahapan tugas dan laporan pengujian reproduksibilitas.
- `notebooks/` disediakan untuk notebook eksperimen dan saat ini belum berisi file.
- `results/figures/` menyimpan grafik hasil analisis.
- `results/tables/` menyimpan tabel dan metrik hasil analisis.
- `src/data_collection/` menyimpan script akuisisi data.
- `src/analysis/` menyimpan script profiling, cleaning, EDA, dan pemodelan regresi.

Folder `src/preprosessing/` dan `src/visualization/` saat ini masih kosong. Proses preprocessing dan visualisasi utama dijalankan melalui script yang tersedia di folder `src/analysis/`.
## 9. Cara Menjalankan Program

### Persyaratan

- Python 3.14.0 atau versi yang kompatibel dengan dependensi proyek.
- pip.
- Koneksi internet untuk proses akuisisi data.

### Persiapan lingkungan

Buka terminal pada root repository, yaitu folder yang berisi `README.md` dan `.gitignore`.

Buat virtual environment:

```powershell
python -m venv .venv
```

Aktifkan virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika PowerShell memblokir aktivasi, jalankan:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Kemudian aktifkan kembali virtual environment.

Instal seluruh dependensi:

```powershell
pip install -r .\project-big-data\requirements.txt
```

### Menjalankan program

Jalankan script berikut dari root repository sesuai urutan tahapan penelitian:

```powershell
python .\project-big-data\src\data_collection\01_acquisition.py
python .\project-big-data\src\analysis\02_data_profiling.py
python .\project-big-data\src\analysis\03_data_cleaning.py
python .\project-big-data\src\analysis\04_eda.py
python .\project-big-data\src\analysis\05_regression_model.py
```

Catatan:

- Jalankan script sesuai urutan tahapan penelitian.
- Proses akuisisi membutuhkan koneksi internet.
- Script analisis menggunakan data yang tersedia pada folder proyek.
- Hasil preprocessing disimpan di `project-big-data/data/processed/`.
- Tabel dan visualisasi disimpan di `project-big-data/results/`.

## 10. Dokumentasi dan Artefak Penelitian

Dokumentasi setiap tahap penelitian disimpan di:

```text
project-big-data/docs/
```

Hasil analisis disimpan di:

```text
project-big-data/results/
```

Artefak utama meliputi:

- Dataset mentah dan hasil preprocessing.
- Data dictionary dan ringkasan cleaning.
- Tabel statistik deskriptif dan korelasi.
- Metrik evaluasi model.
- Data prediksi dan ringkasan residual.
- Visualisasi EDA dan evaluasi regresi.
- Dokumentasi metode dan eksperimen.
- Laporan pengujian reproduksibilitas.

## 11. Reproduksibilitas

Penelitian menggunakan data yang diambil dari World Bank API dengan parameter akuisisi yang dicatat dalam:

```text
project-big-data/data/raw/world_bank_wdi/acquisition_manifest.json
```

Informasi checksum data tersedia pada:

```text
project-big-data/data/raw/world_bank_wdi/checksums.sha256
```

Pengujian reproduksibilitas mandiri telah dilakukan menggunakan virtual environment baru pada Windows dengan Python 3.14.0. Seluruh dependensi berhasil diinstal dan script profiling, cleaning, EDA, serta regresi berhasil dijalankan.

Hasil pengujian mandiri dicatat dalam:

```text
project-big-data/docs/reproducibility-test.md
```

Pengujian independen oleh anggota kelompok yang bukan penulis utama kode masih perlu dilakukan untuk memenuhi persyaratan reproduksibilitas Tugas 4.

## 12. Data dan Code Availability

Data penelitian bersumber dari World Development Indicators yang diterbitkan oleh World Bank.

Kode program, data yang digunakan, dokumentasi, tabel, dan visualisasi penelitian tersedia pada repository GitHub:

**Repository:**

https://github.com/haykalilyas972/project-big-data-kelompok-10

## 13. Anggota Kelompok dan Kontribusi

Daftar anggota dan kontribusi penelitian dicantumkan berdasarkan pembagian tugas serta kontribusi aktual masing-masing anggota kelompok.

## 14. Lisensi

Kode program dalam proyek ini menggunakan **MIT License**.

Dataset World Development Indicators merupakan data yang diterbitkan oleh World Bank. Penggunaan dan atribusinya mengikuti ketentuan yang berlaku pada sumber data.

## 15. Referensi

1. World Bank. *World Development Indicators*. https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators
2. Chu, J., & Qureshi, S. (2022). *Comparing out-of-sample performance of machine learning methods to forecast U.S. GDP growth*. Computational Economics. https://doi.org/10.1007/s10614-022-10312-z
3. International Monetary Fund. (2025). *GDP Nowcasting Performance of Traditional Econometric Models vs Machine-Learning Algorithms: Simulation and Case Studies*. IMF Working Paper 2025/252. https://www.elibrary.imf.org/view/journals/001/2025/252/article-A001-en.xml

---

**Status Proyek:** Integrasi dan finalisasi Tugas 1â€“3 untuk penyusunan proyek akhir Tugas 4.
