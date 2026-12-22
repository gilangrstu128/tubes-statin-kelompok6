# Apakah Pelanggan Member Lebih Banyak Belanja?

**Draf artikel Medium — Kelompok 6, Statistika Industri, S1 Sistem Informasi Universitas Telkom**
Penulis: Muhammad Fachri Fathurrahman (102022580012), Anggota 4.

## Data dan cara analisis

Analisis menggunakan Supermarket Sales Dataset dari Kaggle yang berisi 1.000 transaksi pada Januari–Maret 2019. Setelah pemeriksaan data, lima pertanyaan statistik dianalisis menggunakan 286 transaksi yang dipilih secara acak berstrata menurut cabang. Seluruh pengujian menggunakan taraf signifikansi 5%.

## Lima temuan

### RM1 — Member dan Normal

Rata-rata Sales Member adalah 326,76, sedangkan Normal 295,39. Uji-t menghasilkan p = 0,2693 sehingga selisih tersebut belum signifikan.

### RM2 — Pembayaran Ewallet

Sebanyak 54 dari 160 transaksi Member (33,75%) menggunakan Ewallet. Pada pelanggan Normal, 52 dari 126 transaksi (41,27%) menggunakan Ewallet. Uji-Z dua proporsi menghasilkan z = −1,3072 dan p = 0,1911. Belum ada bukti yang cukup bahwa proporsi kedua kelompok berbeda.

### RM3 — Perbedaan antarcabang

Rata-rata Sales adalah 318,03 di Alex, 284,53 di Cairo, dan 336,40 di Giza. ANOVA menghasilkan p = 0,3163 sehingga perbedaan tersebut belum signifikan.

### RM4 — Product line dan Branch

Uji Chi-Square menghasilkan χ²(10) = 10,7446 dan p = 0,3778. Semua frekuensi expected memenuhi ambang minimum. Cramér’s V = 0,1371 menunjukkan asosiasi yang lemah. Belum ada bukti bahwa Product line berkaitan dengan Branch.

### RM5 — Rating dan Sales

Korelasi Pearson menghasilkan r = −0,0952 dan p = 0,1080. Persamaan regresi adalah Y = 403,32 − 12,93X dengan R² = 0,0091. Rating hanya menjelaskan sekitar 0,91% variasi Sales sehingga tidak layak digunakan sebagai satu-satunya prediktor.

## Visualisasi

![RM2 - Pembayaran Ewallet](figures/rm2_ewallet_customer_type.png)

![RM4 - Product line dan Branch](figures/rm4_productline_branch.png)

![RM5 - Sales dan Rating](figures/rm5_sales_rating_regresi.png)

## Makna hasil

Kelima pengujian belum memberikan bukti yang cukup untuk menolak hipotesis nol pada taraf 5%. Hasil tidak signifikan bukan berarti semua kelompok pasti identik. Hasil tersebut berarti sampel yang digunakan belum cukup kuat untuk membuktikan perbedaan atau hubungan yang diuji.

## Keterbatasan dan rekomendasi

Dataset hanya mencakup tiga bulan pada 2019 dan tidak menyediakan identitas pelanggan. Analisis lanjutan dapat menggunakan periode lebih panjang, lokasi tambahan, serta variabel promosi, harga, kuantitas, dan waktu transaksi.

**Sumber:** [Supermarket Sales Dataset](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales) dan [repository Kelompok 6](https://github.com/gilangrstu128/tubes-statin-kelompok6). Artikel ini masih berupa draf dan belum dipublikasikan ke Medium.

TODO: tambahkan tautan Medium setelah artikel dipublikasikan.
