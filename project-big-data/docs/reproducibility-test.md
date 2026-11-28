# Laporan Pengujian Reproduksibilitas Proyek

## 1. Informasi Pengujian

- Nama proyek: Analisis Faktor-Faktor yang Berhubungan dengan Pertumbuhan Ekonomi Negara
- Dataset: World Development Indicators (World Bank)
- Tanggal pengujian: 28 November 2026
- Jenis pengujian: Pengujian mandiri oleh pengembang utama
- Sistem operasi: Windows
- Versi Python: 3.14.0
- Versi pip: 26.3

## 2. Persiapan Environment

Pengujian dilakukan menggunakan virtual environment Python untuk memeriksa instalasi dependensi dan eksekusi pipeline analisis.

Tahapan persiapan:
1. Membuat virtual environment menggunakan `python -m venv .venv`.
2. Mengaktifkan virtual environment.
3. Memperbarui pip.
4. Menginstal dependensi menggunakan `pip install -r .\project-big-data\requirements.txt`.
5. Menguji import library pandas, numpy, matplotlib, scikit-learn, dan requests.

Hasil: Seluruh dependensi berhasil diinstal dan seluruh library berhasil diimpor pada environment pengujian.

## 3. Hasil Pengujian Script

| Script | Hasil |
|---|---|
| 01_acquisition.py | Berhasil; enam indikator berhasil diakuisisi ulang |
| 01b_country_metadata.py | Berhasil; 296 entitas berhasil diambil dan diklasifikasikan |
| 02_data_profiling.py | Berhasil |
| 03_data_cleaning.py | Berhasil |
| 04_eda.py | Berhasil |
| 05_regression_model.py | Berhasil |

Keenam script pipeline berhasil dijalankan ulang tanpa error sesuai urutan pada README, mulai dari akuisisi data, pengambilan metadata entitas, profiling, cleaning, EDA, hingga pemodelan regresi. Akuisisi enam indikator masing-masing menghasilkan 2.660 record dengan status berhasil dan tanpa indikator gagal. Metadata World Bank mencatat 296 entitas, terdiri dari 79 entitas agregat dan 217 entitas individual. Status akuisisi dan parameter pengambilan data didokumentasikan dalam `data/raw/world_bank_wdi/acquisition_manifest.json`, sedangkan metadata dicatat dalam `data/raw/world_bank_wdi/country_metadata_manifest.json`.

## 4. Hasil Pengujian Data

Berdasarkan hasil pipeline terbaru:

- Periode data: 2015–2024.
- Indikator: 6 variabel ekonomi dan sosial.
- Record mentah: 2.660 record untuk setiap indikator.
- Entitas individual setelah klasifikasi: 217 entitas.
- Dataset hasil cleaning: 2.170 observasi.
- Dataset lengkap seluruh indikator: 1.687 observasi.
- Persentase observasi lengkap: 77,74%.
- Dataset pemodelan: 1.874 observasi dari 211 entitas.
- Periode target pemodelan: 2016–2024.

Dataset utama mempertahankan missing values. Penanganan missing values untuk pemodelan dilakukan menggunakan imputasi median yang dipelajari dari data training.

## 5. Hasil Pengujian Model

Pembagian data berdasarkan waktu:

| Data | Periode Target | Jumlah Observasi |
|---|---|---:|
| Training | 2016–2020 | 1.051 |
| Validation | 2021–2022 | 419 |
| Testing | 2023–2024 | 404 |

Hasil evaluasi validation:

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Baseline | 4,415339 | 6,933717 | -0,163321 |
| Linear Regression | 5,545199 | 7,897283 | -0,509117 |
| Random Forest | 5,852521 | 8,337053 | -0,681870 |

Hasil evaluasi testing:

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Baseline | 2,696885 | 5,838660 | -0,001337 |
| Linear Regression | 2,754033 | 5,898552 | -0,021985 |

Baseline menghasilkan MAE lebih rendah daripada Linear Regression pada data testing. Hasil ini menunjukkan bahwa model regresi yang diuji belum memberikan peningkatan prediksi dibandingkan baseline.

Random Forest tercatat pada evaluasi validation, sedangkan tabel testing yang tersedia melaporkan Baseline dan Linear Regression.

## 6. Status Reproduksibilitas

Pengujian mandiri menunjukkan bahwa dependensi dapat diinstal dan keenam script pipeline dapat dijalankan tanpa error pada environment pengujian. Pengujian ulang dilakukan pada 28 November 2026 menggunakan data World Bank yang berhasil diakuisisi pada tanggal yang sama.

Manifest akuisisi dan file checksum disediakan untuk membantu pemeriksaan integritas data. Hasil analisis dan metrik juga disimpan dalam repository.

Pengujian independen oleh anggota kelompok lain menggunakan environment bersih dan mengikuti instruksi README masih perlu dilakukan. Karena itu, reproduksibilitas independen belum dinyatakan selesai.

## 7. Kesimpulan

Pengujian mandiri menunjukkan bahwa pipeline analisis dapat dijalankan pada environment Python yang digunakan. Dataset hasil cleaning, hasil EDA, serta evaluasi model telah diperbarui menggunakan hasil eksperimen terbaru.

Hasil pengujian juga menunjukkan bahwa model Linear Regression belum mampu mengungguli baseline berdasarkan MAE pada data testing. Pengujian oleh anggota kelompok lain tetap diperlukan untuk memastikan bahwa instruksi instalasi dan reproduksi proyek dapat diikuti secara independen.
