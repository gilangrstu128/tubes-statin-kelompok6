# BAB V KESIMPULAN DAN SARAN

## 5.1 Kesimpulan

Analisis menggunakan 286 transaksi yang dipilih secara acak berstrata dari 1.000 transaksi supermarket periode Januari–Maret 2019. Seluruh keputusan menggunakan α = 0,05.

1. **RM1 — Sales Member dan Normal.** Rata-rata Sales Member sebesar 326,7642 dan Normal sebesar 295,3874. Selisih 31,3768 tidak signifikan menurut uji-t (t(284) = 1,1067; p = 0,2693). Sampel belum memberikan bukti yang cukup bahwa rata-rata kedua kelompok berbeda.
2. **RM2 — Pembayaran Ewallet.** Sebanyak 54 dari 160 Member (33,75%) dan 52 dari 126 Normal (41,27%) menggunakan Ewallet. Uji-Z dua proporsi menghasilkan z = −1,3072 dan p = 0,1911. Confidence interval 95% adalah −0,1863 sampai 0,0369. Sampel belum memberikan bukti yang cukup bahwa proporsi penggunaan Ewallet berbeda.
3. **RM3 — Sales antarcabang.** Rata-rata Sales adalah 318,0253 di Alex, 284,5342 di Cairo, dan 336,4030 di Giza. ANOVA menghasilkan F(2,283) = 1,1557 dan p = 0,3163. Belum ada bukti yang cukup bahwa rata-rata Sales ketiga cabang berbeda.
4. **RM4 — Product line dan Branch.** Uji Chi-Square pada tabel 6 × 3 menghasilkan χ²(10) = 10,7446 dan p = 0,3778. Tidak ada expected frequency di bawah lima. Cramér’s V = 0,1371 menunjukkan asosiasi yang lemah. Belum ada bukti yang cukup bahwa Product line berkaitan dengan Branch.
5. **RM5 — Sales dan Rating.** Korelasi Pearson menghasilkan r = −0,0952 dan p = 0,1080. Persamaan regresi adalah Y = 403,3223 − 12,9317X dengan R² = 0,0091. Hubungan linear sangat lemah dan model hanya menjelaskan sekitar 0,91% variasi Sales. Hasil ini tidak membuktikan hubungan sebab-akibat.

Secara keseluruhan, lima pengujian belum memberikan bukti yang cukup untuk menolak H0 pada taraf 5%. Hal ini bukan berarti semua kelompok pasti sama atau tidak ada hubungan sama sekali.

## 5.2 Keterbatasan

Data berasal dari satu dataset sekunder selama tiga bulan pada 2019. Kesimpulan terutama berlaku untuk rancangan sampel ini. Dataset tidak menyediakan identitas pelanggan untuk memeriksa transaksi berulang. Beberapa kelompok Sales juga tidak berdistribusi normal. Hasil korelasi dan regresi menunjukkan hubungan statistik, bukan sebab-akibat. Penggunaan rumus Slovin di luar penaksiran proporsi dengan tingkat kepercayaan 95% dinilai tidak tepat (Tejada & Punzalan, 2012). Karena penelitian ini juga menguji rataan dan korelasi, n = 286 diperlakukan sebagai ukuran sampel praktis, bukan jaminan ketelitian 5% untuk semua uji.

## 5.3 Saran

1. Gunakan data dari periode yang lebih panjang dan lokasi tambahan.
2. Tambahkan variabel harga, kuantitas, promosi, waktu transaksi, dan pola pelanggan.
3. Laporkan ukuran efek dan confidence interval bersama p-value.
4. Jika data memiliki pengelompokan pelanggan atau waktu, gunakan metode yang mempertimbangkan struktur tersebut.

_Sumber angka: file CSV pada folder `output/` branch `fachri`. Analisis RM2, RM4, dan RM5 dihitung dari `data/sample/supermarket_sample_286.csv` menggunakan `scripts/05_rm2_rm4_rm5.py`._
