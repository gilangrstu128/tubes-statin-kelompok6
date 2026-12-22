# BAB IV — PEMBAHASAN RM2, RM4, DAN RM5

## 4.3.2 RM2 — Uji Dua Proporsi Pembayaran Ewallet

Tujuan RM2 adalah menguji apakah proporsi penggunaan Ewallet berbeda antara pelanggan Member dan Normal pada α = 0,05. H0: proporsi Ewallet kedua kelompok sama. H1: proporsinya berbeda. Data berasal dari 286 transaksi sampel, terdiri atas 160 Member dan 126 Normal.

Pada kelompok Member, 54 dari 160 transaksi menggunakan Ewallet sehingga proporsinya 0,3375 atau 33,75%. Pada kelompok Normal, 52 dari 126 transaksi menggunakan Ewallet sehingga proporsinya 0,412698 atau sekitar 41,27%. Selisih proporsi Member−Normal adalah −0,075198 atau −7,52 poin persentase.

Uji-Z dua proporsi menghasilkan z = −1,307217 dan p-value = 0,191139. Confidence interval 95% dengan metode Newcombe untuk selisih proporsi adalah −0,186288 sampai 0,036920. Karena p-value lebih besar dari 0,05 dan interval memuat nol, H0 gagal ditolak. Sampel belum memberikan bukti yang cukup bahwa proporsi penggunaan Ewallet berbeda antara Member dan Normal.

## 4.4.2 RM4 — Uji Chi-Square Product Line dan Branch

RM4 menguji apakah distribusi Product line berkaitan dengan Branch pada α = 0,05. H0 menyatakan Product line dan Branch independen. H1 menyatakan keduanya berkaitan. Analisis menggunakan tabel kontingensi enam Product line dan tiga Branch.

Uji Chi-Square tanpa koreksi kontinuitas menghasilkan χ²(10) = 10,744568 dengan p-value = 0,377762. Frekuensi expected minimum adalah 13,475524 dan tidak ada frekuensi expected di bawah 5, sehingga syarat minimum frekuensi terpenuhi. Cramér’s V = 0,137055 menunjukkan asosiasi yang lemah.

Karena p-value lebih besar dari 0,05, H0 gagal ditolak. Belum ada bukti statistik yang cukup bahwa pilihan Product line berkaitan dengan Branch pada sampel ini. Nilai residual Pearson membantu menunjukkan sel yang lebih tinggi atau lebih rendah dari harapan, tetapi tidak mengubah kesimpulan uji keseluruhan.

## 4.5.1 RM5 — Korelasi Pearson dan Regresi Linear

RM5 menganalisis 286 transaksi sampel untuk menguji hubungan linear antara Rating sebagai X dan Sales sebagai Y pada α = 0,05. H0 menyatakan korelasi populasi sama dengan nol. H1 menyatakan terdapat korelasi linear. Metode yang digunakan adalah korelasi Pearson dan regresi linear sederhana.

Korelasi Pearson menghasilkan r = −0,095236 dengan p-value = 0,108012. Hubungan yang terlihat berarah negatif dan sangat lemah. Karena p-value lebih besar dari 0,05, H0 gagal ditolak. Dengan demikian, sampel belum memberikan bukti yang cukup tentang hubungan linear antara Rating dan Sales.

Persamaan regresinya adalah Y = 403,322273 − 12,931654X. Standard error slope adalah 8,020728, dengan confidence interval 95% untuk slope dari −28,719272 sampai 2,855963; interval ini memuat nol. Intercept menunjukkan nilai Sales prediksi ketika Rating bernilai nol, meskipun kondisi tersebut berada di luar rentang interpretasi praktis data. Koefisien −12,931654 menunjukkan model memperkirakan Sales turun sekitar 12,93 unit untuk kenaikan satu unit Rating. R² = 0,009070, sehingga model hanya menjelaskan sekitar 0,91% variasi Sales. Rating tidak layak digunakan sebagai satu-satunya prediktor Sales, dan hasil ini tidak membuktikan hubungan sebab-akibat.
