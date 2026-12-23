# BAB IV — SUBBAB 4.2 SAMPLING, STATISTIK DESKRIPTIF, DAN VISUALISASI

**Penyusun:** Ikhsan Fadli Nugraha (102022580019), Anggota 2.  
**Sumber data dan skrip:** `data/clean/supermarket_clean.csv`, `data/sample/supermarket_sample_286.csv`, dan `scripts/03_sampling_deskriptif.py`.

---

## 4.2.1 Penentuan Ukuran Sampel dan Alokasi Berstrata

Dari dataset bersih yang memuat populasi $N = 1.000$ transaksi, ukuran sampel minimum dihitung menggunakan rumus Slovin dengan margin of error $e = 5\%$ ($0{,}05$):

$$n = \frac{N}{1 + N \cdot e^2} = \frac{1.000}{1 + 1.000 \times (0{,}05)^2} = \frac{1.000}{3{,}5} = 285{,}7143 \approx 286$$

Agar komposisi cabang tetap proporsional terhadap populasi, pengambilan sampel dilakukan dengan metode *stratified random sampling* proporsional berdasarkan variabel `Branch` menggunakan *seed* acak tetap (`random_state = 42`) serta pembulatan sisa terbesar (*largest remainder*) sehingga total sampel tepat $n = 286$ transaksi unik tanpa duplikasi `Invoice ID`.

| Branch | Ukuran Strata ($N_h$) | Proporsi ($N_h/N$) | Perhitungan ($N_h/N \times n$) | Sampel ($n_h$) |
|---|---:|---:|---:|---:|
| Alex | 340 | 0,3400 | 97,240 | 97 |
| Cairo | 332 | 0,3320 | 94,952 | 95 |
| Giza | 328 | 0,3280 | 93,808 | 94 |
| **Total** | **1.000** | **1,0000** | **286,000** | **286** |

*Sumber: `output/tabel_alokasi_sampel.csv`.*

### Pemeriksaan Keterwakilan Sampel terhadap Populasi

Untuk memastikan sampel $n = 286$ mewakili populasi $N = 1.000$, rata-rata dan simpangan baku empat variabel numerik dibandingkan pada tabel berikut.

| Variabel | Mean Populasi ($N=1.000$) | Mean Sampel ($n=286$) | Std Populasi | Std Sampel | Selisih Mean (%) |
|---|---:|---:|---:|---:|---:|
| Unit price | 55,6721 | 56,4084 | 26,4946 | 26,1802 | +1,3226 |
| Quantity | 5,5100 | 5,3357 | 2,9234 | 2,9018 | −3,1640 |
| Sales | 322,9667 | 312,9409 | 245,8853 | 238,1191 | −3,1043 |
| Rating | 6,9727 | 6,9892 | 1,7186 | 1,7536 | +0,2361 |

*Sumber: `output/tabel_sampel_vs_populasi.csv`.*

Selisih rata-rata sampel terhadap populasi berada pada rentang $-3{,}16\%$ hingga $+1{,}32\%$ (di bawah batas toleransi $\pm 5\%$), dengan simpangan baku yang sangat berdekatan. Proporsi variabel kategorik `Branch`, `Customer type`, `Gender`, `Product line`, dan `Payment` pada sampel juga mengikuti pola populasi, sehingga sampel dinyatakan representatif untuk digunakan pada tahap analisis inferensial RM1–RM5.

---

## 4.2.2 Statistik Deskriptif Variabel Numerik

Ringkasan ukuran pemusatan, penyebaran, dan bentuk distribusi empat variabel numerik pada sampel $n = 286$ disajikan pada tabel berikut.

| Ukuran | Unit price | Quantity | Sales | Rating |
|---|---:|---:|---:|---:|
| n | 286 | 286 | 286 | 286 |
| Mean | 56,4084 | 5,3357 | 312,9409 | 6,9892 |
| Median | 56,5300 | 5,0000 | 235,7775 | 6,9000 |
| Modus* | 99,6900 | 5,0000 | 87,2340 | 5,1000 |
| Std. Deviasi | 26,1802 | 2,9018 | 238,1191 | 1,7536 |
| Varians | 685,4045 | 8,4203 | 56.700,6948 | 3,0753 |
| Minimum | 10,1800 | 1,0000 | 14,6790 | 4,0000 |
| Q1 | 33,3425 | 3,0000 | 122,5718 | 5,5000 |
| Q3 | 77,5200 | 8,0000 | 457,1070 | 8,6000 |
| Maksimum | 99,9600 | 10,0000 | 1.042,6500 | 9,9000 |
| Range | 89,7800 | 9,0000 | 1.027,9710 | 5,9000 |
| IQR | 44,1775 | 5,0000 | 334,5352 | 3,1000 |
| Koef. Variasi (%) | 46,4119 | 54,3844 | 76,0908 | 25,0910 |
| Skewness | 0,0097 | 0,1279 | 1,0054 | 0,0124 |
| Kurtosis | −1,2393 | −1,2086 | 0,2522 | −1,2014 |

*Sumber: `output/tabel_deskriptif_numerik.csv`.*  
*\*Catatan: Pada variabel kontinu `Sales` (bimodal: 87,234 dan 263,970, masing-masing 2 kali) serta `Rating` (bimodal: 5,1 dan 6,5, masing-masing 9 kali), tabel CSV menampilkan nilai modus terkecil pertama.*

Temuan utama dari statistik deskriptif numerik:
- **Unit price** dan **Rating** hampir simetris (*skewness* mendekati 0) namun sangat datar/platykurtic (*kurtosis* sekitar $-1{,}2$), menandakan sebaran mendekati seragam (*uniform*) pada rentang nilainya.
- **Quantity** berkisar antara 1 hingga 10 unit per transaksi dengan median dan modus sebesar 5 unit.
- **Sales** memiliki variasi relatif tertinggi (koefisien variasi $76{,}09\%$) serta menceng ke kanan (*skewness* $= 1{,}0054$), terlihat dari nilai rata-rata (312,94) yang jauh lebih tinggi daripada median (235,78). Hal ini wajar karena `Sales` merupakan hasil perkalian `Unit price`, `Quantity`, dan pajak 5%.
- **Rating** paling stabil (koefisien variasi $25{,}09\%$) dengan rata-rata 6,99 dan rentang 4,0–9,9.

---

## 4.2.3 Statistik Deskriptif Variabel Kategorik

Distribusi frekuensi lima variabel kategorik pada sampel $n = 286$ dibandingkan dengan proporsi populasinya disajikan berikut.

| Variabel | Kategori | Frekuensi ($f$) | Persentase Sampel (%) | Proporsi Populasi (%) |
|---|---|---:|---:|---:|
| Branch | Alex | 97 | 33,92 | 34,00 |
| Branch | Cairo | 95 | 33,22 | 33,20 |
| Branch | Giza | 94 | 32,87 | 32,80 |
| Customer type | Member | 160 | 55,94 | 56,50 |
| Customer type | Normal | 126 | 44,06 | 43,50 |
| Gender | Female | 164 | 57,34 | 57,10 |
| Gender | Male | 122 | 42,66 | 42,90 |
| Product line | Food and beverages | 61 | 21,33 | 17,40 |
| Product line | Health and beauty | 50 | 17,48 | 15,20 |
| Product line | Fashion accessories | 47 | 16,43 | 17,80 |
| Product line | Home and lifestyle | 46 | 16,08 | 16,00 |
| Product line | Electronic accessories | 41 | 14,34 | 17,00 |
| Product line | Sports and travel | 41 | 14,34 | 16,60 |
| Payment | Ewallet | 106 | 37,06 | 34,50 |
| Payment | Cash | 94 | 32,87 | 34,40 |
| Payment | Credit card | 86 | 30,07 | 31,10 |

*Sumber: `output/tabel_deskriptif_kategorik.csv`.*

Secara ringkas, transaksi sampel tersebar merata pada ketiga cabang (`Alex` 33,92%, `Cairo` 33,22%, `Giza` 32,87%). Pelanggan didominasi oleh tipe `Member` (55,94%) dan gender `Female` (57,34%). Metode pembayaran terbanyak adalah `Ewallet` (37,06%), diikuti `Cash` (32,87%) dan `Credit card` (30,07%). Pada kategori `Product line`, transaksi terbanyak terdapat pada `Food and beverages` (21,33%) dan paling sedikit pada `Electronic accessories` serta `Sports and travel` (masing-masing 14,34%).

---

## 4.2.4 Visualisasi Data dan Interpretasi

Seluruh grafik dihasilkan oleh `scripts/03_sampling_deskriptif.py` menggunakan sampel $n = 286$ dan disimpan di folder `figures/`.

### 1. Histogram Variabel Numerik
![Histogram Variabel Numerik](figures/histogram_numerik.png)

Histogram memperlihatkan bahwa `Unit price`, `Quantity`, dan `Rating` tersebar relatif merata tanpa puncak tunggal yang tajam, sehingga garis mean dan mediannya hampir berimpit. Sebaliknya, `Sales` menunjukkan ekor panjang ke kanan (*right-skewed*) dengan frekuensi tinggi pada transaksi bernilai rendah–menengah dan sedikit transaksi bernilai besar hingga 1.042,65.

### 2. Boxplot Variabel Numerik dan Boxplot Sales per Branch
![Boxplot Variabel Numerik](figures/boxplot_numerik.png)
![Boxplot Sales per Branch](figures/boxplot_sales_branch.png)

Pada boxplot gabungan, `Unit price`, `Quantity`, dan `Rating` tidak memiliki pencilan (*outlier*) berdasarkan aturan $1{,}5 \times \text{IQR}$. Pada variabel `Sales`, terdapat **3 titik pencilan atas** di dalam sampel (nilai 1.020,70; 1.023,75; dan 1.042,65), seluruhnya berasal dari transaksi sah dengan harga satuan tinggi dan kuantitas 10 sehingga tidak dihapus.

Perbandingan `Sales` per cabang menunjukkan `Giza` memiliki rata-rata (336,40) dan median (271,54) tertinggi sekaligus rentang sebaran terlebar, diikuti `Alex` (rata-rata 318,03; median 263,13) dan `Cairo` (rata-rata 284,53; median 203,93). Namun kotak antar-kuartil ketiga cabang banyak tumpang tindih, yang mengindikasikan perbedaan antarcabang kemungkinan belum signifikan secara statistik (diuji formal pada RM3).

### 3. Diagram Batang Variabel Kategorik
![Frekuensi Variabel Kategorik](figures/bar_kategorik.png)

Diagram batang menegaskan keseimbangan jumlah transaksi di ketiga cabang sebagai hasil *stratified sampling*, dominasi pelanggan `Member` (160 vs 126) dan `Female` (164 vs 122), serta distribusi metode pembayaran yang relatif berimbang dengan `Ewallet` sedikit unggul (106 transaksi).

### 4. Diagram Lingkaran dan Total Sales per Product Line
![Proporsi Transaksi per Product Line](figures/pie_product_line.png)
![Total Sales per Product Line](figures/bar_sales_product_line.png)

Dari sisi frekuensi maupun nilai penjualan, `Food and beverages` menempati peringkat pertama (61 transaksi; total `Sales` 20.318,83), diikuti `Health and beauty` (50 transaksi; 16.182,00) dan `Fashion accessories` (47 transaksi; 15.076,66). Sebaliknya, `Sports and travel` mencatat total `Sales` terendah pada sampel (11.766,99 dari 41 transaksi).

### 5. Tren Total Sales Mingguan (Januari–Maret 2019)
![Total Sales Mingguan](figures/line_sales_mingguan.png)

Grafik garis mingguan memperlihatkan fluktuasi total `Sales` sepanjang 13 minggu periode pengamatan tanpa tren naik atau turun yang konsisten. Penjualan sampel tertinggi terjadi pada pekan berakhir **17 Maret 2019** (9.148,19 dari 31 transaksi), sedangkan terendah terjadi pada pekan berakhir **24 Februari 2019** (3.993,59 dari 13 transaksi).

### 6. Heatmap Korelasi Variabel Numerik
![Heatmap Korelasi Variabel Numerik](figures/heatmap_korelasi.png)

Matriks korelasi Pearson (`output/tabel_korelasi_numerik.csv`) menunjukkan:
- `Sales` berkorelasi positif kuat dengan `Quantity` ($r = 0{,}7025$) dan `Unit price` ($r = 0{,}5974$), sesuai hubungan deterministik $\text{Sales} = 1{,}05 \times \text{Unit price} \times \text{Quantity}$.
- `Unit price` dan `Quantity` hampir tidak berkorelasi ($r = -0{,}0388$).
- `Rating` memiliki korelasi sangat lemah mendekati nol terhadap semua variabel lain, termasuk terhadap `Sales` ($r = -0{,}0952$), yang menjadi dasar eksploratif untuk pengujian formal RM5.
