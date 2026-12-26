# Tugas Besar Statistika Industri – Kelompok 6

Analisis statistik data transaksi supermarket (dataset Supermarket Sales, Januari–Maret 2019).
Mata kuliah Statistika Industri (BBK2GAB3), S1 Sistem Informasi, Universitas Telkom.

## Anggota

| No | Nama | NIM | Bagian |
|---|---|---|---|
| 1 | Gilang Restu Ananda | 102022580055 | Cleansing, uji normalitas, Bab I, Bab III, 4.1, repo Git |
| 2 | Ikhsan Fadli Nugraha | 102022580019 | Sampling, deskriptif, visualisasi, 4.2, format, daftar pustaka |
| 3 | Marcelinus Berthu Windu Primadian | 102022680007 | EDA, RM1, RM3, abstrak, deklarasi AI |
| 4 | Muhammad Fachri Fathurrahman | 102022580012 | RM2, RM4, RM5, Bab II, Bab IV, Bab V, artikel Medium |

## Dataset

- Sumber: [Supermarket Sales Dataset – Kaggle](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales)
- Jenis: data sekunder (open data), lisensi Apache 2.0
- Periode: 1 Januari – 30 Maret 2019
- Ukuran: 1.000 transaksi, 17 kolom (mentah)
- Tanggal akses: 9 November 2026

## Rumusan masalah

| No | Rumusan masalah | Metode |
|---|---|---|
| RM1 | Apakah rata-rata Sales berbeda antara Member dan Normal? | Uji-t dua sampel + CI 95% |
| RM2 | Apakah proporsi pembayaran Ewallet berbeda antara Member dan Normal? | Uji-Z dua proporsi + CI 95% |
| RM3 | Apakah rata-rata Sales berbeda antar cabang (Branch)? | One-Way ANOVA |
| RM4 | Apakah Product line berkaitan dengan Branch? | Chi-Square independensi |
| RM5 | Seberapa kuat keterkaitan Sales dengan Rating? | Korelasi Pearson + regresi linier sederhana |

## Struktur folder

| Folder / file | Isi |
|---|---|
| `data/raw/` | Dataset mentah dari Kaggle (jangan diubah) |
| `data/clean/` | Dataset hasil cleansing (Anggota 1) |
| `data/sample/` | Sampel n = 286 (Anggota 2) |
| `scripts/` | Script Python tiap tahap |
| `figures/` | Grafik (.png), termasuk `rm2_ewallet_customer_type.png`, `rm4_productline_branch.png`, dan `rm5_sales_rating_regresi.png` |
| `output/` | Tabel hasil (.csv), termasuk `rm2_customer_payment.csv`, `rm2_uji_dua_proporsi.csv`, `rm4_observed.csv`, `rm4_expected.csv`, `rm4_residual_pearson.csv`, `rm4_uji_chi_square.csv`, dan `rm5_korelasi_regresi.csv` |
| `BAB_II_TEORI_2_1_2_3.md` | Landasan teori 2.1 Uji Normalitas, 2.2 Slovin dan Sampling, 2.3 Statistika Deskriptif |
| `BAB_II_TEORI_RM2_RM4_RM5.md` | Landasan teori metode RM2, RM4, dan RM5 |
| `BAB_IV_4_2_SAMPLING_DESKRIPTIF_VISUALISASI.md` | Pembahasan Subbab 4.2.2–4.2.7 (Slovin, sampling, deskriptif, histogram, boxplot, grafik tambahan) |
| `BAB_IV_PEMBAHASAN_RM2_RM4_RM5.md` | Pembahasan hasil RM2, RM4, dan RM5 |
| `BAB_V_KESIMPULAN_DAN_SARAN.md` | Kesimpulan dan saran |
| `DAFTAR_PUSTAKA.md` | Daftar pustaka (APA 7th Edition) |
| `PERHITUNGAN_MANUAL_RM2.md` | Perhitungan manual uji dua proporsi RM2 |
| `CATATAN_PENYESUAIAN.md` | Catatan internal kesepakatan kolom dan sampel |
| `ARTIKEL_MEDIUM_DRAF.md` | Draf artikel Medium |

## Urutan script

1. `scripts/01_cleansing.py` – cek awal dan cleansing
2. `scripts/02_normalitas.py` – uji normalitas dan Q-Q plot
3. `scripts/03_sampling_deskriptif.py` – Slovin, sampling, deskriptif, visualisasi
4. `scripts/04_eda_rm1_rm3.py` – EDA, RM1, RM3
5. `scripts/05_rm2_rm4_rm5.py` – RM2, RM4, RM5

## Cara menjalankan

```bash
pip install -r requirements.txt
python scripts/01_cleansing.py
python scripts/02_normalitas.py
python scripts/03_sampling_deskriptif.py
python scripts/04_eda_rm1_rm3.py
python scripts/05_rm2_rm4_rm5.py
```

## Hasil analisis dan laporan

- [Bab II Teori 2.1–2.3 (Normalitas, Slovin/Sampling, Deskriptif)](BAB_II_TEORI_2_1_2_3.md)
- [Bab II Teori RM2, RM4, dan RM5](BAB_II_TEORI_RM2_RM4_RM5.md)
- [Bab IV Subbab 4.2.2–4.2.7 (Slovin, Sampling, Deskriptif, dan Visualisasi)](BAB_IV_4_2_SAMPLING_DESKRIPTIF_VISUALISASI.md)
- [Bab IV Pembahasan RM2, RM4, dan RM5](BAB_IV_PEMBAHASAN_RM2_RM4_RM5.md)
- [Bab V Kesimpulan dan Saran](BAB_V_KESIMPULAN_DAN_SARAN.md)
- [Daftar Pustaka](DAFTAR_PUSTAKA.md)
- [Perhitungan Manual RM2](PERHITUNGAN_MANUAL_RM2.md)
- [Draf artikel Medium](ARTIKEL_MEDIUM_DRAF.md)
- Hasil RM2, RM4, dan RM5 tersedia di `output/`; grafik dibuat oleh script 05 dan disimpan di `figures/`.

## Artikel Medium

Draf siap sunting tersedia pada tautan di atas. Tautan publikasi ditambahkan setelah artikel diterbitkan.
