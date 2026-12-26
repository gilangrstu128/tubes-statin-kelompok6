# BAB II — LANDASAN TEORI (2.1, 2.2, DAN 2.3)

**Penyusun:** Ikhsan Fadli Nugraha (102022580019), Anggota 2.

---

## 2.1 Uji Normalitas

Uji normalitas digunakan untuk memeriksa apakah distribusi suatu variabel numerik mengikuti distribusi normal (Gaussian). Pemeriksaan ini penting sebelum menentukan penggunaan metode inferensial parametrik maupun uji pembanding nonparametrik. Hipotesis yang diuji pada taraf signifikansi $\alpha = 0{,}05$ adalah:

- $H_0$: Data berasal dari populasi yang berdistribusi normal.
- $H_1$: Data tidak berasal dari populasi yang berdistribusi normal.

Jika $p\text{-value} < \alpha$, maka $H_0$ ditolak dan data dinyatakan tidak berdistribusi normal. Pada penelitian ini, pemeriksaan normalitas dilakukan secara formal dan visual menggunakan tiga uji statistik serta Q-Q plot:

1. **Uji Shapiro–Wilk ($W$)**  
   Mengukur kesesuaian antara nilai data terurut dengan nilai harapan kuantil distribusi normal baku (Shapiro & Wilk, 1965). Nilai statistik $W$ berada pada rentang $0$ hingga $1$; nilai yang semakin mendekati $1$ menunjukkan kesesuaian yang makin baik dengan distribusi normal.
2. **Uji Lilliefors ($D$)**  
   Merupakan modifikasi dari uji Kolmogorov–Smirnov untuk kondisi ketika rata-rata ($\mu$) dan simpangan baku ($\sigma$) populasi tidak diketahui melainkan diestimasi dari sampel (Lilliefors, 1967). Statistik $D$ menyatakan selisih absolut maksimum antara fungsi distribusi empiris data dan fungsi distribusi kumulatif normal.
3. **Uji D’Agostino–Pearson ($K^2$)**  
   Menggabungkan ukuran kemencengan (*skewness*) dan keruncingan (*kurtosis*) untuk mendeteksi penyimpangan dari distribusi normal secara simultan. Nilai $K^2$ yang besar dengan $p\text{-value} < 0{,}05$ menunjukkan distribusi menyimpang dari normal.
4. **Quantile–Quantile (Q-Q) Plot**  
   Merupakan metode visual yang memplotkan kuantil data empiris terhadap kuantil teoretis distribusi normal. Apabila titik-titik data mengikuti garis lurus diagonal, data cenderung normal; penyimpangan berbentuk huruf S atau melengkung pada kedua ujung menunjukkan *skewness* atau *kurtosis* yang tidak normal.

Pada ukuran sampel besar (misalnya $N = 1.000$), uji normalitas formal sangat sensitif terhadap penyimpangan kecil sekalipun. Meskipun data tidak berdistribusi normal sempurna, menurut **Teorema Limit Pusat (*Central Limit Theorem*)**, distribusi rata-rata sampel cenderung mendekati normal apabila ukuran sampel per kelompok cukup besar ($n \ge 30$). Oleh karena itu, uji parametrik seperti uji-$t$ dan ANOVA tetap dapat dilaporkan secara sah, dengan tetap menyertakan uji pembanding nonparametrik (Mann–Whitney U dan Kruskal–Wallis) untuk memverifikasi kekonsistenan kesimpulan.

---

## 2.2 Rumus Slovin dan Teknik Sampling

Dalam analisis statistika, pengambilan sampel bertujuan memperoleh sebagian data dari populasi yang tetap representatif sehingga estimasi parameter dan pengujian hipotesis dapat dilakukan secara efisien (Cochran, 1977).

### 2.2.1 Penentuan Ukuran Sampel dengan Rumus Slovin

Rumus Slovin digunakan untuk menentukan ukuran sampel minimum dari populasi berhingga berukuran $N$ dengan batas toleransi kesalahan (*margin of error*) sebesar $e$:

$$n = \frac{N}{1 + N \cdot e^2}$$

Keterangan:
- $n$ = ukuran sampel minimum,
- $N$ = ukuran populasi,
- $e$ = *margin of error* (pada penelitian ini digunakan $e = 5\% = 0{,}05$).

Hasil perhitungan dibulatkan ke atas (*ceiling*) agar ukuran sampel memenuhi batas minimum ketelitian yang ditetapkan.

Perlu dicatat bahwa rumus Slovin memiliki keterbatasan metodologis: rumus ini secara implisit mengasumsikan *simple random sampling* untuk mengestimasi proporsi populasi pada kasus terburuk ($p = 0{,}5$) dengan tingkat kepercayaan sekitar 95%, serta tidak memperhitungkan variansi variabel numerik maupun daya uji (*statistical power*) untuk pengujian hipotesis seperti uji-$t$, ANOVA, atau Chi-Square (Tejada & Punzalan, 2012). Oleh karena itu, dalam penelitian ini rumus Slovin dipakai sebagai pendekatan praktis batas minimum ukuran sampel dan keterbatasannya dicatat pada Bab V (Subbab 5.2).

### 2.2.2 Stratified Random Sampling Proporsional

*Stratified random sampling* (pengambilan sampel acak berstrata) membagi populasi ke dalam beberapa subkelompok (strata) yang saling lepas dan homogen berdasarkan karakteristik tertentu, kemudian mengambil sampel secara acak sederhana dari setiap strata (Cochran, 1977). Pada penelitian ini, stratifikasi dilakukan berdasarkan variabel `Branch` (Alex, Cairo, dan Giza) agar representasi ketiga cabang tetap terjaga.

Pada **alokasi proporsional**, jumlah sampel pada strata ke-$h$ ($n_h$) ditentukan sebanding dengan proporsi strata tersebut di populasi ($N_h / N$):

$$n_h = \frac{N_h}{N} \times n$$

Agar jumlah seluruh $n_h$ tepat sama dengan $n$ setelah pembulatan bilangan bulat, digunakan metode pembulatan sisa terbesar (*largest remainder method*). Pengambilan unit transaksi di dalam tiap strata dilakukan secara acak tanpa pengembalian (*simple random sampling without replacement*) menggunakan *random seed* tetap agar hasil sampel dapat direproduksi (*reproducible*).

---

## 2.3 Statistika Deskriptif

Statistika deskriptif digunakan untuk merangkum, mengorganisasi, dan memvisualisasikan karakteristik utama data sampel sebelum masuk ke tahap inferensi (Walpole dkk., 2012; Montgomery & Runger, 2014).

### 2.3.1 Ukuran Pemusatan, Penyebaran, dan Bentuk Distribusi (Variabel Numerik)

- **Ukuran Pemusatan:**
  - *Mean* ($\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$): rata-rata hitung seluruh observasi; sensitif terhadap nilai ekstrem.
  - *Median* ($Q_2$): nilai tengah data terurut; lebih tahan (*robust*) terhadap pencilan dan distribusi menceng.
  - *Modus*: nilai yang paling sering muncul dalam data (dapat bersifat unimodal maupun multimodal).
- **Ukuran Penyebaran:**
  - *Varians sampel* ($s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2$) dan *simpangan baku* ($s = \sqrt{s^2}$): mengukur rata-rata jarak penyimpangan data terhadap *mean*.
  - *Rentang* ($\text{Range} = x_{\max} - x_{\min}$) dan *Interquartile Range* ($\text{IQR} = Q_3 - Q_1$): mengukur sebaran keseluruhan dan sebaran 50% data bagian tengah.
  - *Koefisien Variasi* ($\text{CV} = \frac{s}{\bar{x}} \times 100\%$): ukuran dispersi relatif yang memudahkan perbandingan variasi antarvariabel bersatuan berbeda.
- **Ukuran Bentuk Distribusi:**
  - *Skewness* (kemencengan): nilai mendekati $0$ menandakan distribusi simetris; nilai positif menandakan menceng ke kanan (*right-skewed*), sedangkan nilai negatif menandakan menceng ke kiri (*left-skewed*).
  - *Excess Kurtosis* (keruncingan): nilai mendekati $0$ menyerupai distribusi normal (*mesokurtic*), nilai positif lebih runcing (*leptokurtic*), dan nilai negatif lebih datar (*platykurtic*).

### 2.3.2 Distribusi Frekuensi (Variabel Kategorik)

Untuk variabel kategorik (`Branch`, `Customer type`, `Gender`, `Product line`, dan `Payment`), ringkasan deskriptif disajikan melalui tabel frekuensi absolut ($f$) dan frekuensi relatif atau persentase ($\frac{f}{n} \times 100\%$), yang juga dibandingkan dengan proporsi populasi untuk menilai kesesuaian komposisi sampel.

### 2.3.3 Visualisasi Data Deskriptif

Visualisasi digunakan untuk melengkapi tabel angka agar pola distribusi, pencilan, perbandingan kategori, tren waktu, dan hubungan antarvariabel terlihat secara intuitif:
- **Histogram:** menggambarkan bentuk distribusi frekuensi variabel numerik pada interval kelas tertentu.
- **Boxplot:** menampilkan ringkasan lima angka (*min*, $Q_1$, median, $Q_3$, *max*) serta mendeteksi pencilan (*outlier*) menggunakan aturan batas bawah $Q_1 - 1{,}5 \times \text{IQR}$ dan batas atas $Q_3 + 1{,}5 \times \text{IQR}$.
- **Diagram Batang (*Bar Chart*) dan Diagram Lingkaran (*Pie Chart*):** membandingkan frekuensi dan proporsi antar kategori maupun total nilai penjualan per lini produk.
- **Grafik Garis (*Line Graph*):** memperlihatkan dinamika dan fluktuasi total penjualan dari waktu ke waktu (agregasi mingguan).
- **Heatmap Korelasi:** memvisualisasikan matriks koefisien korelasi Pearson antarvariabel numerik menggunakan gradasi warna pada rentang $-1$ hingga $+1$.
