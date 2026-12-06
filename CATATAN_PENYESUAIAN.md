# Catatan Penyesuaian Tubes Statin – Kelompok 6

Dataset: Supermarket Sales (Kaggle), 1.000 baris, 17 kolom
Tautan: https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales

## 1. Lima rumusan masalah (final)

| No | Rumusan masalah | Metode |
|---|---|---|
| RM1 | Apakah rata-rata Sales berbeda antara Member dan Normal? | Uji-t dua sampel + CI 95% |
| RM2 | Apakah proporsi pembayaran Ewallet berbeda antara Member dan Normal? | Uji-Z dua proporsi + CI 95% |
| RM3 | Apakah rata-rata Sales berbeda antar cabang (Branch)? | One-Way ANOVA |
| RM4 | Apakah Product line berkaitan dengan Branch? | Chi-Square independensi |
| RM5 | Seberapa kuat keterkaitan Sales dengan Rating? | Korelasi Pearson + regresi linier sederhana |

## 2. Kolom yang di-drop (6 kolom)

| Kolom | Alasan |
|---|---|
| gross margin percentage | Nilainya sama di semua baris (4,7619) |
| City | Mengulang Branch (Alex = Yangon, Cairo = Mandalay, Giza = Naypyitaw) |
| Tax 5% | Selalu 5% dari cogs; korelasi dengan Sales = 1 |
| cogs | Selalu Unit price × Quantity (Sales sebelum pajak); korelasi dengan Sales = 1 |
| gross income | Identik dengan Tax 5% |
| Time | Tidak dipakai di rumusan masalah atau grafik mana pun |

## 3. Kolom yang dipakai (11 kolom)

| Kolom | Dipakai untuk | Penyesuaian |
|---|---|---|
| Invoice ID | Pengenal transaksi, cek duplikat | Tidak ada |
| Branch | RM3, RM4, dasar sampling | Tidak ada |
| Customer type | RM1, RM2 | Tidak ada |
| Gender | Deskriptif kategorik | Tidak ada |
| Product line | RM4, pie/bar chart | Tidak ada |
| Payment | RM2 | Tidak ada |
| Unit price | Deskriptif, heatmap | Tidak ada |
| Quantity | Deskriptif, heatmap | Tidak ada |
| Sales | RM1, RM3, RM5 | Tidak ada |
| Rating | RM5 | Tidak ada |
| Date | Line graph | Diubah dari teks ke tipe tanggal (format bulan/hari/tahun) |

## 4. Hasil pengecekan data

- Nilai kosong: 0
- Baris duplikat: 0; Invoice ID ganda: 0
- Angka nol atau negatif: 0
- Label kategori konsisten (tidak ada salah ketik atau spasi berlebih)
- Periode: 1 Januari – 30 Maret 2019
- Jumlah record setelah cleansing: N = 1.000
- Sales punya 9 pencilan menurut aturan IQR. Nilainya sah, **jangan dihapus**, cukup dibahas di boxplot.

## 5. Yang harus diikuti semua anggota

- Pakai file dataset bersih dari Anggota 1 (1.000 baris, 11 kolom), bukan file mentah.
- Variabel numerik hanya 4: Unit price, Quantity, Sales, Rating. Uji normalitas, deskriptif numerik, histogram, boxplot, dan heatmap memakai 4 variabel ini.
- Variabel kategorik: Branch, Customer type, Gender, Product line, Payment.
- Ukuran sampel Slovin (e = 5%): n = 286, stratified proporsional per Branch (Alex 97, Cairo 95, Giza 94), pakai seed tetap dan simpan sebagai file terpisah.
- Semua analisis setelah sampling (deskriptif, grafik, RM1–RM5) memakai file sampel 286 yang sama dari Anggota 2.
- Uji normalitas dan EDA memakai data bersih N = 1.000.
- Taraf signifikansi semua uji: α = 0,05.
- Sampel lama dan angka di laporan lama tidak dipakai lagi.

## 6. Urutan kerja

1. Anggota 1: data bersih (N = 1.000, 11 kolom)
2. Anggota 2: file sampel 286
3. Anggota 3 dan 4: uji RM1–RM5

## 7. Catatan RM5

Korelasi Sales dengan Rating di data penuh hanya −0,036, jadi hasilnya kemungkinan besar "hubungan sangat lemah dan tidak signifikan". Itu tetap jawaban yang sah.

## 8. Masih usulan, perlu disepakati tim

- Drop kolom Time (boleh dipertahankan bila ingin grafik per jam).
- Sampling stratified per Branch dengan alokasi 97/95/94.
