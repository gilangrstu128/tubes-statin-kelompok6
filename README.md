# Tugas Besar Statistika Industri – Kelompok 6

Analisis statistik data transaksi supermarket (dataset Supermarket Sales, Januari–Maret 2019).
Mata kuliah Statistika Industri (BBK2GAB3), S1 Sistem Informasi, Universitas Telkom.

## Anggota

| No | Nama | NIM | Bagian |
|---|---|---|---|
| 1 | Gilang Restu Ananda | 102022580055 | Cleansing, uji normalitas, Bab I, Bab III, 4.1, repo Git |
| 2 | [Nama] | [NIM] | Sampling, deskriptif, visualisasi, 4.2, format, daftar pustaka |
| 3 | [Nama] | [NIM] | EDA, RM1, RM3, abstrak, deklarasi AI |
| 4 | Muhammad Fachri Fathurrahman | 102022580012 | RM2, RM4, RM5, Bab V, artikel Medium |

## Dataset

- Sumber: [Supermarket Sales Dataset – Kaggle](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales)
- Jenis: data sekunder (open data), lisensi Apache 2.0
- Periode: 1 Januari – 30 Maret 2019
- Ukuran: 1.000 transaksi, 17 kolom (mentah)
- Tanggal akses: [isi]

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
| `figures/` | Grafik (.png) |
| `output/` | Tabel hasil (.csv) |
| `CATATAN_PENYESUAIAN.md` | Kesepakatan kolom, sampel, dan aturan tim |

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

- [Bab V Kesimpulan dan Saran](BAB_V_KESIMPULAN_DAN_SARAN.md)
- [Draf artikel Medium](ARTIKEL_MEDIUM_DRAF.md)
- Hasil RM2, RM4, RM5 tersedia di `output/`; grafik dibuat di `figures/` setelah script 05 dijalankan.

## Artikel Medium

Draf siap sunting tersedia pada tautan di atas. Tautan publikasi ditambahkan setelah artikel diterbitkan.
