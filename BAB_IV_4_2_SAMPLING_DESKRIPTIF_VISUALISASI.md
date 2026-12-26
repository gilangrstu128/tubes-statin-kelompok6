# BAB IV — SUBBAB 4.2.2 SAMPAI 4.2.7 (SLOVIN, SAMPLING, DESKRIPTIF, DAN VISUALISASI)

**Penyusun:** Ikhsan Fadli Nugraha (102022580019), Anggota 2.  
**Sumber data dan skrip:** `data/clean/supermarket_clean.csv`, `data/sample/supermarket_sample_286.csv`, dan `scripts/03_sampling_deskriptif.py`.

---

## 4.2.2 Penentuan Ukuran Sampel (Rumus Slovin)

Dari dataset bersih yang memuat populasi $N = 1.000$ transaksi, ukuran sampel minimum dihitung menggunakan rumus Slovin dengan taraf batas kesalahan (*margin of error*) $e = 5\%$ ($0{,}05$):

$$n = \frac{N}{1 + N \cdot e^2} = \frac{1.000}{1 + 1.000 \times (0{,}05)^2} = \frac{1.000}{1 + 2{,}5} = \frac{1.000}{3{,}5} = 285{,}7143 \approx 286$$

Pembulatan dilakukan ke atas (*ceiling*) sehingga ukuran sampel yang digunakan pada seluruh tahap analisis statistik deskriptif, visualisasi, dan pengujian inferensial RM1–RM5 adalah tepat **$n = 286$ transaksi** (28,6% dari total populasi).

---

## 4.2.3 Pengambilan Sampel (*Stratified Random Sampling*) dan Uji Keterwakilan

Agar komposisi transaksi tiap cabang tetap proporsional terhadap populasi, pengambilan sampel dilakukan menggunakan teknik ***stratified random sampling* proporsional** berdasarkan variabel `Branch` dengan *random seed* tetap (`random_state = 42`) dan pembulatan sisa terbesar (*largest remainder method*). Hasil pengacakan tersimpan pada `data/sample/supermarket_sample_286.csv` dengan 286 baris unik tanpa duplikasi `Invoice ID`.

| Branch | Ukuran Strata ($N_h$) | Proporsi ($N_h/N$) | Perhitungan ($N_h/N \times n$) | Sampel ($n_h$) |
|---|---:|---:|---:|---:|
| Alex | 340 | 0,3400 | 97,240 | 97 |
| Cairo | 332 | 0,3320 | 94,952 | 95 |
| Giza | 328 | 0,3280 | 93,808 | 94 |
| **Total** | **1.000** | **1,0000** | **286,000** | **286** |

*Sumber: `output/tabel_alokasi_sampel.csv`.*

Untuk menguji apakah sampel $n = 286$ benar-benar mewakili populasi $N = 1.000$, rata-rata (*mean*) dan simpangan baku (*std*) empat variabel numerik dibandingkan pada tabel berikut.

| Variabel | Mean Populasi ($N=1.000$) | Mean Sampel ($n=286$) | Std Populasi | Std Sampel | Selisih Mean (%) |
|---|---:|---:|---:|---:|---:|
| Unit price | 55,6721 | 56,4084 | 26,4946 | 26,1802 | +1,3226 |
| Quantity | 5,5100 | 5,3357 | 2,9234 | 2,9018 | −3,1640 |
| Sales | 322,9667 | 312,9409 | 245,8853 | 238,1191 | −3,1043 |
| Rating | 6,9727 | 6,9892 | 1,7186 | 1,7536 | +0,2361 |

*Sumber: `output/tabel_sampel_vs_populasi.csv`.*

Selisih rata-rata sampel terhadap populasi berada pada rentang **$-3{,}16\%$ hingga $+1{,}32\%$** (masih di dalam batas toleransi $\pm 5\%$), dengan nilai simpangan baku yang sangat berdekatan. Proporsi kategori `Branch`, `Customer type`, `Gender`, `Product line`, dan `Payment` pada sampel juga mengikuti pola populasi. Dengan demikian, sampel $n = 286$ dinyatakan representatif dan layak dipakai pada analisis lanjutan.

---

## 4.2.4 Statistik Deskriptif Variabel Numerik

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
*\*Catatan: Pada variabel kontinu `Sales` (bimodal: 87,234 dan 263,970, masing-masing muncul 2 kali) serta `Rating` (bimodal: 5,1 dan 6,5, masing-masing muncul 9 kali), tabel CSV mencatat nilai modus pertama.*

Interpretasi statistik deskriptif numerik:
- **Unit price** memiliki rata-rata 56,41 dan median 56,53 dengan *skewness* mendekati nol ($0{,}0097$) serta *kurtosis* negatif ($-1{,}2393$), menandakan distribusi simetris dan datar (*platykurtic*) pada rentang 10,18–99,96.
- **Quantity** berkisar antara 1 sampai 10 unit per transaksi, dengan rata-rata 5,34 unit serta median dan modus sebesar 5 unit.
- **Sales** memiliki tingkat keragaman relatif tertinggi (koefisien variasi $76{,}09\%$) dan menceng kuat ke kanan (*skewness* $= 1{,}0054$), tercermin dari rata-rata (312,94) yang jauh lebih besar daripada median (235,78). Hal ini wajar karena `Sales` merupakan hasil perkalian `Unit price`, `Quantity`, dan pajak 5%.
- **Rating** merupakan variabel yang paling stabil (koefisien variasi $25{,}09\%$) dengan rata-rata 6,99, median 6,90, dan rentang 4,0–9,9.

---

## 4.2.5 Statistik Deskriptif Variabel Kategorik

Distribusi frekuensi lima variabel kategorik pada sampel $n = 286$ dibandingkan dengan proporsi populasinya disajikan pada tabel berikut.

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

Berdasarkan tabel frekuensi di atas:
- **Branch** terbagi merata (`Alex` 33,92%, `Cairo` 33,22%, `Giza` 32,87%), selaras dengan rancangan alokasi proporsional.
- **Customer type** didominasi oleh pelanggan `Member` sebesar 55,94% (160 transaksi) dibandingkan `Normal` sebesar 44,06% (126 transaksi).
- **Gender** didominasi oleh pelanggan `Female` sebesar 57,34% (164 transaksi) dibandingkan `Male` sebesar 42,66% (122 transaksi).
- **Product line** terbanyak pada sampel adalah `Food and beverages` (21,33%) dan `Health and beauty` (17,48%), sedangkan yang paling sedikit adalah `Electronic accessories` dan `Sports and travel` (masing-masing 14,34%).
- **Payment** tersebar cukup berimbang dengan `Ewallet` sedikit unggul (37,06%), diikuti `Cash` (32,87%) dan `Credit card` (30,07%).

---

## 4.2.6 Visualisasi Histogram dan Boxplot

Seluruh grafik pada subbab 4.2.6 dan 4.2.7 dibuat menggunakan `scripts/03_sampling_deskriptif.py` berbasis sampel $n = 286$ dan tersimpan di folder `figures/`.

### Histogram Variabel Numerik
![Histogram Variabel Numerik](figures/histogram_numerik.png)

Histogram menunjukkan bahwa `Unit price`, `Quantity`, dan `Rating` tersebar relatif merata tanpa satu puncak sentral yang menonjol (mendekati distribusi seragam), sehingga garis *mean* dan *median* hampir berimpit. Sebaliknya, histogram `Sales` memperlihatkan distribusi menceng kanan (*right-skewed*) dengan konsentrasi tinggi pada nilai transaksi rendah–menengah dan ekor memanjang hingga 1.042,65.

### Boxplot Variabel Numerik
![Boxplot Variabel Numerik](figures/boxplot_numerik.png)

Boxplot empat variabel numerik menunjukkan bahwa `Unit price`, `Quantity`, dan `Rating` **tidak memiliki pencilan (*outlier*)** berdasarkan aturan $1{,}5 \times \text{IQR}$. Pada variabel `Sales`, terdapat **3 titik pencilan atas** di dalam sampel (nilai 1.020,70; 1.023,75; dan 1.042,65). Ketiganya merupakan transaksi valid dengan harga satuan tinggi dan kuantitas maksimum (10 unit), sehingga dipertahankan dalam analisis.

### Boxplot Sales per Branch
![Boxplot Sales per Branch](figures/boxplot_sales_branch.png)

Perbandingan boxplot `Sales` antarcabang memperlihatkan `Giza` memiliki nilai median (271,54) dan rata-rata (336,40) tertinggi sekaligus rentang sebaran terlebar (hingga 1.042,65), diikuti `Alex` (median 263,13; rata-rata 318,03) dan `Cairo` (median 203,93; rata-rata 284,53). Namun kotak antar-kuartil ketiga cabang banyak tumpang tindih, yang secara visual mengindikasikan belum adanya perbedaan besar antarcabang (diuji secara formal pada RM3).

---

## 4.2.7 Visualisasi Grafik Tambahan

### Diagram Batang Variabel Kategorik
![Frekuensi Variabel Kategorik](figures/bar_kategorik.png)

Diagram batang empat variabel kategorik memperjelas keseimbangan transaksi per `Branch`, keunggulan jumlah pelanggan `Member` dan `Female`, serta dominasi tipis pembayaran `Ewallet` (106 transaksi) atas `Cash` (94) dan `Credit card` (86).

### Diagram Lingkaran Proporsi dan Diagram Batang Total Sales per Product Line
![Proporsi Transaksi per Product Line](figures/pie_product_line.png)
![Total Sales per Product Line](figures/bar_sales_product_line.png)

Baik dari sisi jumlah transaksi maupun total nilai penjualan, `Food and beverages` menempati peringkat teratas (61 transaksi; total `Sales` 20.318,83), diikuti `Health and beauty` (50 transaksi; 16.182,00) dan `Fashion accessories` (47 transaksi; 15.076,66). Sementara itu, `Sports and travel` mencatat total penjualan terendah pada sampel sebesar 11.766,99 dari 41 transaksi.

### Grafik Garis Total Sales Mingguan
![Total Sales Mingguan](figures/line_sales_mingguan.png)

Grafik garis agregasi mingguan sepanjang Januari–Maret 2019 (13 pekan) memperlihatkan fluktuasi total `Sales` tanpa tren naik atau turun yang konsisten. Penjualan mingguan tertinggi pada sampel terjadi pada pekan berakhir **17 Maret 2019** sebesar 9.148,19 (31 transaksi), sedangkan yang terendah terjadi pada pekan berakhir **24 Februari 2019** sebesar 3.993,59 (13 transaksi).

### Diagram Pencar (Scatter Plot) Sales terhadap Rating
![Scatter Plot Sales terhadap Rating](figures/scatter_sales_rating_sampel.png)

Titik-titik transaksi sampel ($n = 286$) tersebar acak di seluruh rentang `Rating` (4,0–9,9) tanpa pola menanjak maupun menurun yang jelas ($r = -0{,}0952$), mengindikasikan hubungan linear yang sangat lemah sebelum diuji secara formal pada Subbab 4.5.1 (RM5).

### Heatmap Korelasi Variabel Numerik
![Heatmap Korelasi Variabel Numerik](figures/heatmap_korelasi.png)

Berdasarkan matriks korelasi Pearson (`output/tabel_korelasi_numerik.csv`), `Sales` berkorelasi positif kuat dengan `Quantity` ($r = 0{,}7025$) dan `Unit price` ($r = 0{,}5974$), sejalan dengan hubungan struktural $\text{Sales} = 1{,}05 \times \text{Unit price} \times \text{Quantity}$. Sebaliknya, `Unit price` dan `Quantity` tidak saling berkorelasi ($r = -0{,}0388$), dan `Rating` hanya menunjukkan korelasi sangat lemah mendekati nol terhadap semua variabel numerik, termasuk terhadap `Sales` ($r = -0{,}0952$).
