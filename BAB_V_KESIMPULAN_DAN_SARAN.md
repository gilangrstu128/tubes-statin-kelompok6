# BAB V KESIMPULAN DAN SARAN

## 5.1 Kesimpulan

Analisis ini memakai 286 transaksi yang dipilih secara acak berstrata proporsional menurut cabang dari 1.000 transaksi supermarket periode Januari–Maret 2019. Seluruh keputusan uji memakai taraf signifikansi 5%. Kesimpulan di bawah menjawab lima rumusan masalah sesuai sampel dan variabel yang ditetapkan tim.

1. **RM1 – Sales Member dan Normal.** Rata-rata Sales Member sebesar 326,7642 dan Normal sebesar 295,3874. Selisih rata-rata 31,3768 tidak signifikan menurut uji-t dua sampel (t(284) = 1,1067; p = 0,2693). Interval kepercayaan 95% selisih rata-rata adalah -24,4270 hingga 87,1805 dan mencakup nol. Uji Mann–Whitney sebagai pembanding juga tidak signifikan (p = 0,5100). Dengan demikian, sampel belum memberikan bukti yang cukup bahwa rata-rata Sales kedua jenis pelanggan berbeda.
2. **RM2 – Pembayaran Ewallet menurut jenis pelanggan.** Sebanyak 54 dari 160 transaksi Member (33,75%) dan 52 dari 126 transaksi Normal (41,27%) memakai Ewallet. Selisih proporsi Member dikurangi Normal adalah -7,52 poin persentase. Uji-Z dua proporsi menghasilkan z = -1,3072 dan p = 0,1911. Interval kepercayaan 95% untuk selisih proporsi dengan metode Newcombe sekitar -18,63 hingga 3,69 poin persentase. Sampel belum memberikan bukti yang cukup bahwa proporsi penggunaan Ewallet berbeda antara Member dan Normal.
3. **RM3 – Sales antarcabang.** Rata-rata Sales sampel adalah 318,0253 di Alex, 284,5342 di Cairo, dan 336,4030 di Giza. ANOVA satu arah menghasilkan F(2,283) = 1,1557 dan p = 0,3163. Uji Kruskal–Wallis sebagai pembanding menghasilkan p = 0,3199, sedangkan seluruh perbandingan Tukey tidak signifikan. Perbedaan rata-rata yang terlihat pada sampel belum cukup kuat untuk menyatakan bahwa rata-rata Sales ketiga cabang berbeda.
4. **RM4 – Product line dan Branch.** Uji independensi Chi-Square pada tabel 6 × 3 menghasilkan χ²(10) = 10,7446 dan p = 0,3778. Tidak ada frekuensi harapan di bawah lima; nilai minimum sekitar 13,48. Nilai Cramér's V sebesar 0,1371 menunjukkan asosiasi yang kecil pada sampel. Belum ada bukti yang cukup bahwa distribusi Product line berkaitan dengan cabang.
5. **RM5 – Sales dan Rating.** Korelasi Pearson antara Rating dan Sales sebesar r = -0,0952 dengan p = 0,1080. Persamaan regresi sederhana dengan Rating sebagai X dan Sales sebagai Y adalah Y = 403,3223 - 12,9317X, dengan R² = 0,0091. Artinya, garis tersebut hanya menjelaskan sekitar 0,91% variasi Sales pada sampel. Hubungan linear yang teramati sangat lemah dan belum signifikan pada taraf 5%; perubahan Rating tidak dapat dinyatakan sebagai penyebab perubahan Sales.

Secara keseluruhan, lima pengujian tidak menunjukkan bukti statistik yang cukup untuk menolak hipotesis nol masing-masing pada taraf 5%. Pernyataan ini **bukan** bukti bahwa semua kelompok pasti sama atau bahwa tidak ada hubungan sama sekali. Nilai yang diamati tetap perlu dibaca bersama ukuran efek, interval kepercayaan, dan batas cakupan dataset.

## 5.2 Keterbatasan

Data merupakan transaksi dari satu dataset sekunder selama tiga bulan pada 2019. Kesimpulan terutama berlaku untuk data dan rancangan sampel ini; generalisasi ke supermarket lain, periode lain, atau perilaku pelanggan sekarang membutuhkan data tambahan. Setiap baris diperlakukan sebagai transaksi yang independen, sementara dataset tidak menyediakan identitas pelanggan yang dapat memastikan apakah satu orang muncul berulang kali. Sales pada beberapa kelompok juga tidak berdistribusi normal menurut Shapiro–Wilk. Karena itu, uji nonparametrik dipakai sebagai pembanding untuk RM1 dan RM3. Hasil RM5 menunjukkan hubungan statistik, bukan hubungan sebab akibat.

## 5.3 Saran

1. Jika analisis ditujukan untuk keputusan operasional, gunakan data periode lebih panjang dan beberapa lokasi tambahan. Sertakan informasi pelanggan yang terlindungi agar kemungkinan transaksi berulang dapat diperiksa tanpa membuka identitas pribadi.
2. Teliti faktor yang lebih langsung berkaitan dengan Sales, misalnya harga, kuantitas, jenis produk, promosi, dan waktu transaksi. Model multivariabel dapat memberi konteks yang tidak tersedia pada korelasi sederhana Sales–Rating.
3. Untuk perbandingan kategori, laporkan ukuran efek dan interval kepercayaan bersama nilai p. Pada RM2, selisih sampel -7,52 poin persentase masih memiliki interval kepercayaan yang mencakup nol sehingga keputusan bisnis sebaiknya tidak bertumpu pada persentase sampel saja.
4. Periksa asumsi sesuai unit analisis dan metode yang digunakan. Bila data berikutnya memiliki pengelompokan transaksi menurut pelanggan atau periode, pertimbangkan metode yang dapat menangani struktur tersebut.

_Sumber angka RM1 dan RM3: output/rm1_ringkasan_uji_t.csv, output/rm1_hasil_uji.csv, output/rm3_tabel_anova.csv, output/rm3_uji_asumsi.csv, dan output/rm3_tukey_hsd.csv pada commit c5bd27b branch main (10 Desember 2026). Angka RM2, RM4, RM5 dihitung dari data/sample/supermarket_sample_286.csv dengan prosedur dalam scripts/05_rm2_rm4_rm5.py; CSV keluaran script menjadi sumber angka final ketika dijalankan di lingkungan dengan dependensi lengkap._
