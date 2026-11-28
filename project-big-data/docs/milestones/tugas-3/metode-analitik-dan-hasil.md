# \# Metode Analitik dan Hasil

#

# \## 1. Metode Analitik

#

# \### 1.1 Pendekatan Analisis

#

# Penelitian ini menggunakan pendekatan regresi untuk memprediksi pertumbuhan ekonomi negara berdasarkan indikator ekonomi dari World Development Indicators (WDI) yang diterbitkan oleh World Bank.

#

# Metode regresi dipilih karena variabel target, yaitu GDP Growth, merupakan variabel numerik yang menunjukkan tingkat pertumbuhan ekonomi suatu negara dalam bentuk persentase.

#

# Eksperimen membandingkan tiga pendekatan, yaitu Baseline, Linear Regression, dan Random Forest Regression.

#

# \### 1.2 Dataset dan Variabel

#

# Dataset yang digunakan merupakan hasil pengolahan Tugas 2 dengan jumlah 2.170 observasi dari 217 entitas individual pada periode 2015–2024. Penyaringan entitas dilakukan menggunakan metadata resmi World Bank untuk mengeluarkan entitas agregat dan kode ISO3 yang tidak valid.

#

# Setelah pembentukan fitur tahun sebelumnya dan penghapusan observasi yang tidak memenuhi persyaratan pemodelan, diperoleh 1.874 observasi dari 211 entitas individual.

#

# Variabel target:

# \- GDP Growth (GDP\_Growth).

#

# Variabel prediktor:

# \- GDP per Capita.

# \- Unemployment.

# \- Internet Users.

# \- Population.

# \- Foreign Direct Investment (FDI).

#

# Seluruh variabel prediktor menggunakan nilai dari tahun sebelumnya untuk memprediksi GDP Growth pada tahun berikutnya.

#

# \### 1.3 Feature Engineering

#

# Feature engineering dilakukan dengan membentuk fitur lag satu tahun (lag-1). Artinya, indikator ekonomi pada tahun sebelumnya digunakan untuk memprediksi pertumbuhan ekonomi pada tahun berikutnya.

#

# Contohnya, indikator ekonomi tahun 2015 digunakan untuk memprediksi GDP Growth tahun 2016.

#

# Pembentukan fitur dilakukan berdasarkan kode ISO3 entitas dan urutan tahun. Hanya pasangan data dengan tahun berurutan yang digunakan agar tidak terjadi kesalahan pemetaan periode.

#

# Fitur yang memiliki nilai kosong ditangani menggunakan imputasi median melalui pipeline. Nilai median dipelajari dari data training sehingga tidak menggunakan informasi dari data validation maupun testing.

#

# \### 1.4 Pembagian Dataset

#

# Pembagian dataset dilakukan berdasarkan urutan waktu untuk menghindari penggunaan informasi dari masa depan dalam proses pelatihan.

#

# Pembagian data adalah sebagai berikut:

#

# | Dataset | Periode Target | Jumlah Observasi |

# |---|---|---:|

# | Training | 2016–2020 | 1.051 |

# | Validation | 2021–2022 | 419 |

# | Testing | 2023–2024 | 404 |

# | Total | 2016–2024 | 1.874 |

#

# Data training digunakan untuk melatih model. Data validation digunakan untuk membandingkan dan memilih model, sedangkan data testing digunakan untuk mengevaluasi performa akhir.

#

# \### 1.5 Baseline dan Parameter Model

#

# Baseline menggunakan nilai median GDP Growth pada data training sebagai prediksi konstan.

#

# Model Linear Regression menggunakan imputasi median, standardisasi fitur, dan algoritma Linear Regression.

#

# Model Random Forest menggunakan parameter:

# \- Jumlah estimator: 300.

# \- Maximum depth: 6.

# \- Minimum samples leaf: 5.

# \- Random seed: 42.

#

# Model Random Forest tidak menggunakan standardisasi fitur karena algoritma berbasis pohon tidak memerlukannya.

#

# \### 1.6 Metrik Evaluasi

#

# Evaluasi model menggunakan tiga metrik:

#

# 1\. Mean Absolute Error (MAE), untuk mengukur rata-rata kesalahan absolut prediksi.

# 2\. Root Mean Squared Error (RMSE), untuk mengukur kesalahan prediksi dengan memberikan penalti lebih besar terhadap kesalahan ekstrem.

# 3\. R-squared (R²), untuk melihat kemampuan model dalam menjelaskan variasi nilai target.

#

# Nilai MAE dan RMSE yang lebih rendah menunjukkan kesalahan prediksi yang lebih kecil. Nilai R² yang lebih tinggi menunjukkan kemampuan penjelasan variasi target yang lebih baik.

#

# \## 2. Hasil Eksperimen

#

# \### 2.1 Hasil Evaluasi Validation

#

# Hasil evaluasi pada data validation adalah sebagai berikut:

#

# | Model | MAE | RMSE | R² |

# |---|---:|---:|---:|

# | Baseline | 4,4153 | 6,9337 | -0,1633 |

# | Linear Regression | 5,5452 | 7,8973 | -0,5091 |

# | Random Forest | 5,8525 | 8,3371 | -0,6819 |

#

# Berdasarkan hasil tersebut, Linear Regression menjadi model machine learning dengan MAE terendah dibandingkan Random Forest. Namun, kedua model machine learning belum mampu mengungguli baseline.

#

# Oleh karena itu, Linear Regression dipilih sebagai model machine learning untuk evaluasi lanjutan, dengan tetap menggunakan baseline sebagai pembanding utama.

#

# \### 2.2 Hasil Evaluasi Testing

#

# Evaluasi akhir dilakukan menggunakan data testing periode 2023–2024.

#

# | Model | MAE | RMSE | R² |

# |---|---:|---:|---:|

# | Baseline | 2,6969 | 5,8387 | -0,0013 |

# | Linear Regression | 2,7540 | 5,8986 | -0,0220 |

#

# Hasil pengujian menunjukkan bahwa baseline memperoleh MAE dan RMSE yang lebih rendah dibandingkan Linear Regression.

#

# Nilai R² kedua model bernilai negatif. Hal ini menunjukkan bahwa performa prediksi keduanya belum lebih baik daripada prediksi konstan berdasarkan rata-rata nilai aktual pada data testing sebagai pembanding perhitungan R².

#

# Dengan demikian, penggunaan Linear Regression dalam eksperimen ini belum memberikan peningkatan performa prediksi dibandingkan baseline.

#

# \### 2.3 Analisis Hasil Prediksi

#

# Visualisasi aktual dan prediksi menunjukkan bahwa sebagian besar nilai prediksi berkumpul di sekitar kisaran pertumbuhan ekonomi yang relatif rendah. Sementara itu, nilai aktual memiliki variasi yang lebih luas.

#

# Hal ini menunjukkan bahwa model cenderung menghasilkan prediksi mendekati nilai tengah dan mengalami kesulitan dalam menangkap perubahan pertumbuhan ekonomi yang ekstrem.

#

# \### 2.4 Analisis Residual

#

# Residual dihitung dari selisih antara nilai aktual dan nilai prediksi.

#

# Residual positif menunjukkan bahwa model menghasilkan prediksi lebih rendah daripada nilai aktual, sedangkan residual negatif menunjukkan bahwa model menghasilkan prediksi lebih tinggi daripada nilai aktual.

#

# Distribusi residual menunjukkan bahwa sebagian besar kesalahan berada di sekitar nol, tetapi masih terdapat beberapa kesalahan ekstrem. Kondisi ini menunjukkan bahwa model belum mampu memprediksi seluruh variasi pertumbuhan ekonomi secara konsisten.

#

# \### 2.5 Analisis Kesalahan Berdasarkan Tahun

#

# Evaluasi kesalahan berdasarkan tahun dilakukan menggunakan MAE pada masing-masing tahun pengujian.

#

# Hasil visualisasi menunjukkan bahwa kesalahan prediksi pada tahun 2023 lebih tinggi dibandingkan tahun 2024. Hal tersebut menunjukkan adanya perbedaan performa prediksi antarperiode pengujian.

#

# Namun, perbedaan tersebut belum cukup untuk menjelaskan penyebab perubahan kesalahan prediksi karena periode testing hanya mencakup dua tahun.

#

# \## 3. Pembahasan

#

# Hasil eksperimen menunjukkan bahwa indikator ekonomi tahun sebelumnya yang digunakan dalam penelitian ini belum cukup untuk menghasilkan prediksi GDP Growth yang lebih baik dibandingkan baseline.

#

# Salah satu kemungkinan penyebabnya adalah pertumbuhan ekonomi dipengaruhi oleh banyak faktor yang tidak seluruhnya tercakup dalam lima indikator penelitian. Faktor seperti inflasi, kebijakan pemerintah, perdagangan internasional, kondisi politik, dan krisis global juga dapat memengaruhi pertumbuhan ekonomi.

#

# Selain itu, karakteristik ekonomi antarentitas memiliki perbedaan yang cukup besar sehingga hubungan antara indikator ekonomi dan pertumbuhan ekonomi tidak selalu sama.

#

# Hasil ini menunjukkan bahwa penggunaan metode machine learning tidak secara otomatis menghasilkan prediksi yang lebih baik daripada pendekatan sederhana.

#

# Penelitian ini juga tidak dapat digunakan untuk menyimpulkan hubungan sebab-akibat antara indikator ekonomi dan pertumbuhan ekonomi. Hasil yang diperoleh hanya menggambarkan kemampuan prediksi berdasarkan pola data historis yang tersedia.

#

# \## 4. Perbandingan dengan Penelitian Terdahulu

#

# Hasil eksperimen ini memiliki kesesuaian dengan penelitian Chu dan Qureshi (2022) yang membahas perbandingan performa metode machine learning untuk memprediksi pertumbuhan GDP Amerika Serikat. Penelitian tersebut menjelaskan bahwa kemampuan prediksi model dipengaruhi oleh jumlah dan kualitas fitur yang digunakan. Model machine learning yang lebih kompleks tidak selalu menghasilkan prediksi yang lebih baik, terutama ketika informasi prediktor yang tersedia terbatas.

#

# Temuan tersebut juga sejalan dengan IMF Working Paper (2025) berjudul \*GDP Nowcasting Performance of Traditional Econometric Models vs Machine-Learning Algorithms\*. Penelitian tersebut menemukan bahwa model ekonometrika tradisional dan metode machine learning yang lebih sederhana dapat mengungguli algoritma yang lebih kompleks dalam sejumlah pengujian. Salah satu faktor yang diperhatikan adalah keterbatasan panjang data historis yang dapat meningkatkan risiko overfitting.

#

# Pada penelitian ini, Linear Regression dan Random Forest belum mampu mengungguli baseline berdasarkan MAE pada data validation maupun testing. Hasil tersebut menunjukkan bahwa penggunaan algoritma machine learning tidak secara otomatis meningkatkan kemampuan prediksi pertumbuhan ekonomi.

#

# Meskipun demikian, hasil penelitian ini tidak sepenuhnya dapat disamakan dengan penelitian terdahulu karena terdapat perbedaan cakupan entitas, periode pengamatan, jumlah fitur, dan metode evaluasi. Penelitian ini menggunakan data tahunan dari 217 entitas individual setelah proses cleaning, dengan 211 entitas yang memenuhi persyaratan pemodelan, serta lima indikator ekonomi sebagai fitur prediksi.

#

# Dengan demikian, hasil eksperimen mendukung pemahaman bahwa pemilihan model perlu mempertimbangkan karakteristik data, kualitas fitur, dan kemampuan generalisasi pada data yang belum pernah digunakan dalam pelatihan.

#

# \## 5. Kesimpulan

#

# Berdasarkan eksperimen yang telah dilakukan, Linear Regression merupakan model machine learning dengan performa validation terbaik dibandingkan Random Forest. Namun, model tersebut belum mampu mengungguli baseline pada data validation maupun testing.

#

# Pada data testing, baseline menghasilkan MAE sebesar 2,6969, sedangkan Linear Regression menghasilkan MAE sebesar 2,7540.

#

# Dengan demikian, model machine learning yang diuji belum menunjukkan peningkatan akurasi prediksi dibandingkan baseline. Hasil penelitian ini menegaskan pentingnya penggunaan baseline, pembagian data berdasarkan waktu, serta evaluasi menyeluruh sebelum suatu model digunakan untuk kebutuhan prediksi.

#

# \## 6. Referensi

#

# Chu, B., \& Qureshi, S. (2022). Comparing out-of-sample performance of machine learning methods to forecast U.S. GDP growth. \*Computational Economics\*. https://doi.org/10.1007/s10614-022-10312-z

#

# International Monetary Fund. (2025). \*GDP Nowcasting Performance of Traditional Econometric Models vs Machine-Learning Algorithms: Simulation and Case Studies\* (IMF Working Paper No. 2025/252). https://www.elibrary.imf.org/view/journals/001/2025/252/article-A001-en.xml
