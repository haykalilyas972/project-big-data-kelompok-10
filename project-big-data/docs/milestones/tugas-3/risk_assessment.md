# Penilaian Risiko dan Keterbatasan Model

## 1. Gambaran Umum

Penelitian ini menggunakan data World Development Indicators (WDI) dari World Bank untuk menganalisis faktor-faktor yang berhubungan dengan pertumbuhan ekonomi dan menguji kemampuan model regresi dalam memprediksi pertumbuhan ekonomi berdasarkan indikator tahun sebelumnya.

Metode analitik yang digunakan adalah regresi dengan membandingkan Baseline, Linear Regression, dan Random Forest. Model menggunakan lima fitur lag, yaitu GDP per Capita, Unemployment, Internet Users, Population, dan FDI.

Dataset hasil cleaning terdiri dari 2.170 observasi dari 217 entitas individual pada periode 2015–2024. Dataset pemodelan terdiri dari 1.874 observasi dari 211 entitas dengan periode target 2016–2024.

Penilaian risiko dilakukan untuk mengidentifikasi potensi masalah terkait privasi, keamanan, bias, fairness, penyalahgunaan hasil, serta dampaknya terhadap pihak terkait.

## 2. Identifikasi Risiko

### 2.1 Privasi Data

Data yang digunakan berasal dari World Development Indicators (World Bank) dan berisi indikator ekonomi pada tingkat negara atau entitas dan tahun. Data tersebut bukan data pribadi individu.

Risiko privasi dalam penelitian ini tergolong rendah karena tidak menggunakan nama, alamat, identitas, atau informasi pribadi penduduk.

Meskipun demikian, penggunaan data tetap harus memperhatikan sumber, atribusi, dan ketentuan lisensi yang berlaku.

### 2.2 Keamanan Data

Data penelitian disimpan dalam bentuk file JSON dan CSV, sedangkan hasil analisis disimpan dalam repository project.

Risiko keamanan dapat muncul apabila file project dibagikan tanpa pemeriksaan, terutama jika terdapat informasi rahasia seperti password, API key, atau kredensial lainnya.

Langkah mitigasi:
- Tidak menyimpan password atau kredensial pribadi di dalam repository.
- Menggunakan file `.gitignore` untuk mengecualikan file konfigurasi yang bersifat rahasia.
- Memastikan file yang dibagikan hanya berisi data dan kode yang diperlukan untuk penelitian.
- Memeriksa isi repository sebelum melakukan publikasi.

### 2.3 Bias Data

Dataset memiliki kemungkinan bias karena tidak semua entitas memiliki kelengkapan data yang sama pada setiap indikator.

Dari 2.170 observasi hasil cleaning, sebanyak 1.687 observasi atau sekitar 77,74% memiliki nilai lengkap pada seluruh enam indikator. Nilai kosong paling banyak terdapat pada indikator Unemployment dan Internet_Users.

Selain itu, karakteristik ekonomi setiap entitas berbeda, misalnya dalam hal jumlah penduduk, tingkat pengangguran, pendapatan, dan kondisi investasi.

Risiko ini dapat menyebabkan model lebih sesuai untuk pola entitas tertentu dibandingkan entitas lainnya.

Langkah mitigasi:
- Melakukan pemeriksaan nilai kosong sebelum pemodelan.
- Menggunakan imputasi median yang dipelajari dari data training.
- Memisahkan data berdasarkan periode waktu.
- Menjelaskan keterbatasan dataset dan proses imputasi dalam laporan.

### 2.4 Fairness atau Keadilan

Model dapat menghasilkan tingkat kesalahan yang berbeda antarnegara atau entitas karena kondisi ekonomi setiap entitas tidak sama.

Entitas dengan kondisi ekonomi ekstrem atau karakteristik yang berbeda dari mayoritas observasi berpotensi memiliki kesalahan prediksi lebih tinggi.

Oleh karena itu, hasil prediksi tidak boleh digunakan untuk memberikan penilaian bahwa suatu negara atau entitas lebih baik atau lebih buruk hanya berdasarkan hasil model.

Langkah mitigasi:
- Mengevaluasi kesalahan prediksi berdasarkan periode dan kelompok data jika informasi yang tersedia memadai.
- Tidak menjadikan hasil prediksi sebagai satu-satunya dasar pengambilan keputusan.
- Menyampaikan keterbatasan model kepada pengguna hasil penelitian.

### 2.5 Potensi Penyalahgunaan

Hasil prediksi memiliki potensi disalahgunakan apabila dianggap sebagai gambaran pasti mengenai kondisi ekonomi suatu negara.

Prediksi merupakan estimasi berdasarkan pola data historis, bukan kepastian pertumbuhan ekonomi pada masa depan.

Hasil penelitian juga tidak dapat digunakan untuk menyimpulkan hubungan sebab-akibat antarindikator ekonomi.

Langkah mitigasi:
- Menjelaskan bahwa hasil model merupakan estimasi, bukan kepastian.
- Tidak menggunakan hasil prediksi sebagai satu-satunya dasar kebijakan ekonomi atau investasi.
- Menyertakan metrik evaluasi dan keterbatasan model.
- Tidak menyatakan hubungan kausal hanya berdasarkan korelasi atau hasil pemodelan.

## 3. Pihak yang Berpotensi Terdampak

Pihak yang berpotensi terdampak dari penggunaan hasil penelitian ini meliputi:

1. **Peneliti dan mahasiswa:** dapat menarik kesimpulan yang kurang tepat apabila tidak memahami keterbatasan model.
2. **Pembaca laporan:** dapat salah menginterpretasikan hasil prediksi sebagai nilai pertumbuhan ekonomi yang pasti.
3. **Pengambil kebijakan:** berpotensi menggunakan hasil prediksi secara berlebihan tanpa mempertimbangkan sumber informasi lainnya.
4. **Negara atau entitas yang dianalisis:** dapat memperoleh gambaran yang tidak akurat apabila hasil prediksi digunakan untuk membuat perbandingan tanpa mempertimbangkan kondisi masing-masing.

## 4. Evaluasi Risiko Residual

Risiko residual merupakan risiko yang masih tersisa setelah langkah mitigasi diterapkan.

| Risiko | Tingkat Risiko | Keterangan |
|---|---|---|
| Privasi data | Rendah | Data menggunakan indikator ekonomi tingkat negara atau entitas |
| Keamanan data | Rendah–Sedang | Bergantung pada pengelolaan file dan repository |
| Bias data | Sedang | Kelengkapan data dan karakteristik entitas berbeda |
| Fairness | Sedang | Kesalahan prediksi dapat berbeda antarentitas |
| Penyalahgunaan hasil | Sedang | Prediksi dapat dianggap sebagai kepastian |

Risiko bias, fairness, dan penyalahgunaan hasil masih perlu diperhatikan karena mitigasi tidak sepenuhnya menghilangkan kemungkinan kesalahan interpretasi.

## 5. Keterbatasan Penelitian dan Model

Penelitian ini memiliki beberapa keterbatasan:

1. Dataset hanya mencakup periode 2015–2024 sehingga jumlah periode pengamatan relatif terbatas.
2. Tidak semua indikator ekonomi memiliki data lengkap untuk setiap entitas dan tahun.
3. Model hanya menggunakan lima indikator ekonomi sebagai fitur prediksi.
4. Model belum mempertimbangkan faktor lain seperti kondisi politik, perdagangan internasional, inflasi, krisis global, dan kebijakan pemerintah.
5. Evaluasi menggunakan pembagian data berdasarkan tahun sehingga hasilnya lebih menggambarkan prediksi untuk entitas yang telah muncul dalam data sebelumnya, bukan entitas yang sepenuhnya baru.
6. Pembagian data terdiri dari training 1.051 observasi, validation 419 observasi, dan testing 404 observasi.
7. Model Linear Regression dan Random Forest belum mampu mengungguli baseline berdasarkan MAE pada data validation. Pada data testing, Linear Regression juga belum mampu mengungguli baseline.
8. Hasil prediksi tidak menunjukkan hubungan sebab-akibat antara indikator ekonomi dan pertumbuhan ekonomi.

## 6. Kesimpulan Penilaian Risiko

Berdasarkan hasil identifikasi, penggunaan data World Development Indicators dalam penelitian ini memiliki risiko privasi yang rendah karena data yang digunakan merupakan indikator ekonomi tingkat negara atau entitas, bukan informasi pribadi individu.

Namun, risiko bias data, perbedaan tingkat kesalahan antarentitas, dan penyalahgunaan hasil prediksi tetap perlu diperhatikan.

Hasil evaluasi menunjukkan bahwa model machine learning yang diuji belum mampu mengungguli baseline. Pada data testing, baseline menghasilkan MAE 2,696885, sedangkan Linear Regression menghasilkan MAE 2,754033. Oleh karena itu, model belum dapat direkomendasikan sebagai alat prediksi yang andal untuk pengambilan keputusan ekonomi.

Penelitian ini lebih tepat digunakan sebagai analisis akademik untuk memahami penerapan metode regresi, proses evaluasi model, serta keterbatasan penggunaan data ekonomi dalam analisis Big Data.
