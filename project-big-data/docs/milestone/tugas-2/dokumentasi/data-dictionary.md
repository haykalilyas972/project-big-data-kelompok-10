# DATA DICTIONARY
## World Development Indicators (WDI)

### 1. Informasi Dataset

| Keterangan | Informasi |
|---|---|
| Nama Dataset | World Development Indicators (WDI) |
| Sumber | World Bank |
| URL | https://api.worldbank.org/v2/ |
| Lisensi | Creative Commons Attribution 4.0 (CC BY 4.0) |
| Periode Data | 2015–2024 |
| Frekuensi | Tahunan |
| Cakupan | Entitas individual dalam metadata World Bank |
| Jumlah Indikator | 6 indikator |
| Data setelah cleaning | 2.170 observasi dari 217 entitas |
| Data lengkap seluruh indikator | 1.687 observasi |
| Data mentah | 2.660 record untuk setiap indikator |
| Format Data | JSON dan CSV |
| Tanggal Akuisisi | 28 November 2026 |
| Tujuan | Analisis faktor-faktor yang berhubungan dengan pertumbuhan ekonomi |

### 2. Daftar Variabel

| No. | Nama Variabel | Kode World Bank | Tipe Data | Satuan |
|---|---|---|---|---|
| 1 | GDP_Growth | NY.GDP.MKTP.KD.ZG | Float | Persen (%) |
| 2 | GDP_per_Capita | NY.GDP.PCAP.CD | Float | US Dollar (US$) |
| 3 | Unemployment | SL.UEM.TOTL.ZS | Float | Persen (%) |
| 4 | Internet_Users | IT.NET.USER.ZS | Float | Persen (%) |
| 5 | Population | SP.POP.TOTL | Numeric | Jiwa |
| 6 | FDI | BX.KLT.DINV.WD.GD.ZS | Float | Persen terhadap GDP (%) |

### 3. Penjelasan Variabel

1. **GDP_Growth**
   Menunjukkan tingkat pertumbuhan GDP tahunan dan digunakan sebagai variabel target penelitian.

2. **GDP_per_Capita**
   Menunjukkan nilai GDP per kapita dalam US Dollar.

3. **Unemployment**
   Menunjukkan persentase pengangguran terhadap total angkatan kerja.

4. **Internet_Users**
   Menunjukkan persentase penduduk yang menggunakan internet.

5. **Population**
   Menunjukkan jumlah penduduk.

6. **FDI**
   Menunjukkan investasi asing langsung bersih sebagai persentase terhadap GDP.

### 4. Kategori dan Target

- **Kategori:** Data ekonomi dan sosial.
- **Variabel target:** GDP_Growth.
- **Variabel prediktor:** GDP_per_Capita, Unemployment, Internet_Users, Population, dan FDI.

### 5. Kunci dan Grain Data

- **Kunci identifikasi:** Kombinasi `countryiso3code` dan tahun.
- **countryiso3code:** Kode ISO tiga huruf yang digunakan untuk mengidentifikasi entitas.
- **Grain:** Satu baris merepresentasikan satu entitas pada satu tahun tertentu.
- **Frekuensi pencatatan:** Tahunan.

### 6. Hasil Klasifikasi dan Cleaning

Akuisisi menghasilkan 2.660 record untuk masing-masing dari enam indikator. Data kemudian diperiksa menggunakan metadata negara/entitas World Bank.

Hasil klasifikasi entitas:
- 217 entitas individual.
- 44 entitas agregat.
- 5 record entitas dengan kode ISO3 kosong atau tidak valid.

Dataset utama mempertahankan entitas individual dan mengeluarkan data agregat serta record dengan kode ISO3 tidak valid.

Hasil akhir:
- Dataset `wdi_cleaned.csv`: 2.170 observasi dari 217 entitas.
- Dataset `wdi_complete.csv`: 1.687 observasi dengan seluruh enam indikator terisi.
- Periode pengamatan: 2015–2024.
- Tidak ditemukan kode ISO3 kosong atau duplikasi kombinasi entitas dan tahun pada dataset hasil cleaning.

### 7. Missing Values

Jumlah missing values pada dataset hasil cleaning:

| Variabel | Missing Values | Persentase |
|---|---:|---:|
| GDP_Growth | 85 | 3,92% |
| GDP_per_Capita | 81 | 3,73% |
| Unemployment | 309 | 14,24% |
| Internet_Users | 286 | 13,18% |
| Population | 0 | 0,00% |
| FDI | 217 | 10,00% |

Missing values dipertahankan pada dataset utama dan tidak diisi secara manual pada tahap cleaning. Untuk pemodelan, nilai kosong ditangani menggunakan imputasi median yang dipelajari dari data training.

Dataset `wdi_complete.csv` merupakan subset observasi yang memiliki nilai lengkap pada seluruh enam indikator, bukan dataset yang digunakan sebagai input utama pemodelan.

### 8. Sumber dan Reproduksibilitas Data

Data diperoleh melalui World Bank API dengan parameter:
- Negara/entitas: seluruh cakupan API (`country=all`).
- Periode: 2015–2024.
- Format respons: JSON.
- `per_page`: 20.000.
- Timeout: 180 detik.
- Maksimum percobaan ulang: 3 kali.

Informasi akuisisi dan checksum disimpan pada:
- `data/raw/world_bank_wdi/acquisition_manifest.json`
- `data/raw/world_bank_wdi/checksums.sha256`
- `data/raw/world_bank_wdi/country_metadata_manifest.json`
- `data/raw/world_bank_wdi/country_metadata.sha256`

Penggunaan data mengikuti ketentuan lisensi dan atribusi World Bank. Jumlah entitas individual tidak selalu berarti negara berdaulat karena metadata World Bank juga dapat mencakup wilayah atau ekonomi tertentu.
