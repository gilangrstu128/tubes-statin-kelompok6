# BAB II — LANDASAN TEORI RM2, RM4, DAN RM5

## 2.1 Uji Dua Proporsi

Uji dua proporsi digunakan untuk membandingkan proporsi suatu kejadian pada dua kelompok independen. Pada RM2, kejadian yang dibandingkan adalah penggunaan Ewallet pada pelanggan Member dan Normal. Misalkan p1 adalah proporsi Ewallet pada Member dan p2 adalah proporsi Ewallet pada Normal.

Hipotesis yang digunakan adalah H0: p1 = p2 dan H1: p1 ≠ p2. Proporsi sampel dihitung dengan p̂ = x/n. Untuk uji H0, proporsi gabungan dihitung dengan p̂ = (x1+x2)/(n1+n2), sedangkan standard error dihitung dengan SE = √[p̂(1−p̂)(1/n1+1/n2)]. Statistik uji adalah z = (p̂1−p̂2)/SE. Untuk uji dua sisi, keputusan dibuat berdasarkan p-value atau perbandingan |z| dengan z kritis. Pada α = 0,05, H0 ditolak jika p-value < 0,05.

Confidence interval 95% untuk selisih proporsi menunjukkan rentang nilai selisih yang masih masuk akal berdasarkan sampel. Jika interval memuat nol, perbedaan proporsi belum didukung bukti yang cukup pada taraf 5%.

## 2.2 Uji Chi-Square Independensi

Uji Chi-Square independensi digunakan untuk mengetahui apakah dua variabel kategorik saling berkaitan. RM4 menguji keterkaitan Product line dan Branch. H0 menyatakan kedua variabel independen, sedangkan H1 menyatakan terdapat keterkaitan.

Frekuensi expected pada sel ke-i,j dihitung dengan Eij = (total baris i × total kolom j)/total keseluruhan. Statistik uji dihitung dengan χ² = Σ(Oij−Eij)²/Eij, dengan Oij sebagai frekuensi observed dan Eij sebagai frekuensi expected. Derajat bebasnya adalah (r−1)(c−1). H0 ditolak jika p-value < 0,05. Frekuensi expected perlu diperiksa agar penggunaan pendekatan Chi-Square layak.

Cramér’s V digunakan untuk mengukur kekuatan asosiasi setelah uji signifikansi, dengan rumus V = √[χ²/(n min(r−1,c−1))]. Nilainya berada antara 0 dan 1. Nilai yang mendekati 0 menunjukkan asosiasi lemah, sedangkan nilai yang lebih besar menunjukkan asosiasi lebih kuat. Ukuran efek ini tidak menunjukkan hubungan sebab-akibat.

## 2.3 Korelasi Pearson

Korelasi Pearson mengukur arah dan kekuatan hubungan linear antara dua variabel numerik. Pada RM5, Rating digunakan untuk dibandingkan dengan Sales. Koefisien korelasi r berada pada rentang −1 sampai 1. Tanda positif menunjukkan kecenderungan kedua variabel meningkat bersama, sedangkan tanda negatif menunjukkan kecenderungan berlawanan. Nilai absolut yang mendekati 0 menunjukkan hubungan linear yang lemah.

Hipotesisnya adalah H0: ρ = 0 dan H1: ρ ≠ 0. Keputusan didasarkan pada p-value dengan α = 0,05. Korelasi yang signifikan menunjukkan adanya hubungan linear dalam data, tetapi tidak membuktikan bahwa satu variabel menyebabkan perubahan pada variabel lainnya.

## 2.4 Regresi Linear Sederhana

Regresi linear sederhana digunakan untuk memodelkan hubungan antara satu variabel prediktor X dan variabel respons Y. Modelnya ditulis sebagai Y = a + bX, dengan a sebagai intercept dan b sebagai slope (kemiringan garis regresi). Pada RM5, X adalah Rating dan Y adalah Sales. Koefisien b menunjukkan perubahan rata-rata Sales yang diperkirakan untuk setiap kenaikan satu unit Rating.

Nilai R² menunjukkan proporsi variasi Y yang dapat dijelaskan oleh X dalam model. Misalnya R² = 0,0091 berarti sekitar 0,91% variasi Sales dijelaskan oleh Rating dalam sampel. Model sederhana perlu dibaca bersama p-value, pola residual, ukuran sampel, dan batasan data. Regresi juga tidak otomatis membuktikan hubungan sebab-akibat.
