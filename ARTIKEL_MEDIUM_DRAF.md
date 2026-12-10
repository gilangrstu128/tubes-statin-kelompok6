# Apakah Pelanggan Member Lebih Banyak Belanja? Membaca 1.000 Transaksi Supermarket dengan Statistika

**Draf artikel Medium – Kelompok 6, Statistika Industri, S1 Sistem Informasi Universitas Telkom**

Sekilas, pelanggan Member tampak berbelanja lebih banyak daripada pelanggan Normal. Namun, apakah selisih yang terlihat dalam sampel cukup meyakinkan? Kami mencoba menjawabnya bersama empat pertanyaan lain menggunakan data transaksi supermarket.

## Data dan cara kami menganalisisnya

Kami menggunakan [Supermarket Sales Dataset di Kaggle](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales), berisi 1.000 transaksi dari Januari hingga Maret 2019. Setelah memeriksa nilai kosong, duplikat, tipe tanggal, serta kolom yang berulang atau merupakan hasil perhitungan, data bersih tetap memuat 1.000 transaksi dengan 11 kolom.

Untuk analisis deskriptif dan lima pertanyaan penelitian, kami mengambil 286 transaksi secara acak berstrata menurut cabang: Alex 97, Cairo 95, dan Giza 94. Jumlah sampel dihitung dengan rumus Slovin pada tingkat kesalahan 5%, kemudian pemilihan transaksi memakai seed 42 agar dapat diulang. Eksplorasi data penuh dan uji normalitas awal memakai 1.000 transaksi; pengujian lima pertanyaan memakai sampel yang sama, yaitu 286 transaksi. Seluruh pengujian menggunakan taraf signifikansi 5%.

## Lima pertanyaan, lima temuan

**1. Apakah pelanggan Member memiliki rata-rata belanja berbeda?** Dalam sampel, rata-rata Sales Member adalah 326,76, sementara Normal 295,39. Selisihnya 31,38, tetapi uji-t dua sampel memberikan p = 0,2693. Interval kepercayaan 95% untuk selisih itu membentang dari -24,43 hingga 87,18. Karena rentang ini melintasi nol, data belum memberi bukti yang cukup bahwa rata-rata keduanya berbeda. Uji Mann–Whitney sebagai pembanding juga tidak signifikan (p = 0,51).

**2. Apakah Member lebih sering membayar dengan Ewallet?** Justru dalam sampel, 54 dari 160 transaksi Member (33,75%) menggunakan Ewallet, dibandingkan 52 dari 126 transaksi Normal (41,27%). Selisih Member minus Normal sebesar -7,52 poin persentase. Uji-Z dua proporsi menghasilkan p = 0,1911; interval kepercayaan 95% selisihnya sekitar -18,63 hingga 3,69 poin persentase. Perbedaan yang terlihat belum cukup meyakinkan untuk menyimpulkan bahwa proporsi kedua kelompok berbeda.

**3. Cabang mana yang nilai belanjanya lebih tinggi?** Rata-rata Sales dalam sampel adalah 318,03 di Alex, 284,53 di Cairo, dan 336,40 di Giza. Walaupun Giza paling tinggi secara angka, ANOVA menghasilkan p = 0,3163. Uji Kruskal–Wallis sebagai pembanding dan seluruh pasangan dalam uji Tukey juga tidak menunjukkan perbedaan signifikan. Peringkat rata-rata sampel tidak otomatis berarti ada perbedaan rata-rata yang dapat dibuktikan secara statistik.

**4. Apakah pilihan lini produk bergantung pada cabang?** Kami menyusun tabel enam Product line dan tiga Branch. Uji Chi-Square menghasilkan χ²(10) = 10,7446 dengan p = 0,3778, sehingga belum ada bukti keterkaitan dalam sampel ini. Semua frekuensi harapan memenuhi ambang minimal lima. Ukuran asosiasi Cramér's V = 0,1371 menunjukkan hubungan yang kecil pada tabel sampel.

**5. Apakah Rating berkaitan dengan nilai belanja?** Korelasi Pearson antara Rating dan Sales adalah -0,0952 (p = 0,1080): arahnya negatif, tetapi sangat lemah dan tidak signifikan pada taraf 5%. Garis regresi sederhana Y = 403,32 - 12,93 × Rating memiliki R² sekitar 0,0091. Dengan kata lain, model satu variabel ini menjelaskan kurang dari 1% variasi Sales pada sampel. Rating tidak layak dipakai sendirian untuk memperkirakan nilai transaksi, dan korelasi tidak membuktikan sebab akibat.

## Apa arti hasil yang "tidak signifikan"?

Kelima uji di atas belum memberikan bukti yang cukup untuk menyatakan adanya perbedaan atau hubungan sesuai pertanyaan masing-masing pada taraf 5%. Itu tidak berarti seluruh kelompok pasti identik. Interval kepercayaan RM1 dan RM2, misalnya, masih memuat beberapa kemungkinan besaran selisih. Kami juga menemukan distribusi Sales tidak normal pada beberapa kelompok; karena itu, hasil RM1 dan RM3 dibaca bersama uji nonparametrik sebagai pembanding.

Dataset ini mencakup transaksi pada tiga bulan di 2019. Ia tidak mewakili semua supermarket dan tidak menyediakan identitas pelanggan untuk memeriksa transaksi berulang per orang. Jika temuan akan dipakai untuk keputusan bisnis saat ini, data dari periode lebih panjang dan variabel seperti promosi, harga, jumlah barang, serta pola pelanggan perlu dianalisis lebih lanjut.

## Penutup

Analisis statistik membantu kami memisahkan **perbedaan yang tampak pada angka sampel** dari **bukti yang cukup untuk membuat kesimpulan**. Dalam data ini, besarnya belanja Member, metode pembayaran, cabang, lini produk, dan Rating menghadirkan pola yang menarik, tetapi kelima pengujian belum menghasilkan bukti signifikan pada taraf 5%. Data tambahan dan pertanyaan yang lebih terarah merupakan langkah berikutnya.

**Sumber dan reproduksi:** [dataset Kaggle](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales) dan [repo analisis Kelompok 6](https://github.com/gilangrstu128/tubes-statin-kelompok6). Lihat scripts/01_cleansing.py hingga scripts/05_rm2_rm4_rm5.py, tabel pada output/, dan grafik pada figures/ untuk detail perhitungan. Angka dibulatkan untuk keterbacaan. Artikel ini adalah draf siap sunting dan belum dipublikasikan ke Medium.
