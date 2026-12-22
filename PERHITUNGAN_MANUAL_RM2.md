# PERHITUNGAN MANUAL RM2 — UJI DUA PROPORSI

## 1. Hipotesis dan taraf signifikansi

- H0: pMember = pNormal
- H1: pMember ≠ pNormal
α = 0,05

## 2. Data

- Member: n1 = 160 transaksi, x1 = 54 transaksi Ewallet.
- Normal: n2 = 126 transaksi, x2 = 52 transaksi Ewallet.

## 3. Proporsi sampel

p̂1 = x1/n1 = 54/160 = 0,337500

p̂2 = x2/n2 = 52/126 = 0,412698

Selisih proporsi:

p̂1 − p̂2 = 0,337500 − 0,412698 = −0,075198

## 4. Proporsi gabungan dan standard error

p̂ = (x1+x2)/(n1+n2) = (54+52)/(160+126) = 106/286 = 0,370629

SE = √[p̂(1−p̂)(1/n1+1/n2)]

SE = √[0,370629(1−0,370629)(1/160+1/126)]

SE ≈ 0,057526

## 5. Statistik uji

z = (p̂1−p̂2)/SE

z ≈ −0,075198/0,057526

z ≈ −1,307217

Untuk uji dua sisi, p-value yang diperoleh adalah 0,191139.

## 6. Confidence interval 95%

Hasil interval Newcombe dari Python adalah:

−0,186288 ≤ pMember − pNormal ≤ 0,036920

Interval tersebut memuat nol.

## 7. Keputusan dan kesimpulan

Karena p-value = 0,191139 > 0,05, H0 gagal ditolak. Belum terdapat bukti yang cukup bahwa proporsi penggunaan Ewallet berbeda antara pelanggan Member dan Normal.

Hasil manual konsisten dengan file `output/rm2_uji_dua_proporsi.csv`, yang juga mencatat z = −1,307217, p-value = 0,191139, dan keputusan “Gagal tolak H0”.
