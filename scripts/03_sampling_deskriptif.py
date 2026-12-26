import math
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CLEAN_GITHUB_URL = (
    "https://raw.githubusercontent.com/gilangrstu128/"
    "tubes-statin-kelompok6/main/data/clean/supermarket_clean.csv"
)

KOL_NUM = ["Unit price", "Quantity", "Sales", "Rating"]
KOL_KAT = ["Branch", "Customer type", "Gender", "Product line", "Payment"]
E_SLOVIN = 0.05
SEED = 42


def resolve_repo_root() -> Path:
    if "__file__" in globals():
        script_dir = Path(__file__).resolve().parent
        if script_dir.name == "scripts":
            return script_dir.parent
        return script_dir
    cwd = Path.cwd()
    if (cwd / "data" / "clean").exists():
        return cwd
    if (cwd.parent / "data" / "clean").exists():
        return cwd.parent
    return cwd


def load_clean_data(repo_root: Path) -> pd.DataFrame:
    local_clean = repo_root / "data" / "clean" / "supermarket_clean.csv"
    if local_clean.exists():
        print(f"Membaca data bersih lokal: {local_clean}")
        return pd.read_csv(local_clean, parse_dates=["Date"])
    print(f"Membaca data bersih dari GitHub: {CLEAN_GITHUB_URL}")
    return pd.read_csv(CLEAN_GITHUB_URL, parse_dates=["Date"])


def simpan_grafik(fig, path: Path) -> None:
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    print(f"Tersimpan: {path}")
    if "ipykernel" in sys.modules:
        plt.show()
    else:
        plt.close(fig)


def alokasi_proporsional(ukuran_strata: pd.Series, n: int) -> pd.Series:
    # Pembulatan sisa terbesar (largest remainder) agar total tepat n
    kuota = ukuran_strata / ukuran_strata.sum() * n
    alokasi = np.floor(kuota).astype(int)
    sisa = n - alokasi.sum()
    urutan = (kuota - alokasi).sort_values(ascending=False).index[:sisa]
    alokasi[urutan] += 1
    return alokasi


def main() -> None:
    # Persiapan
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    repo_root = resolve_repo_root()
    sample_dir = repo_root / "data" / "sample"
    output_dir = repo_root / "output"
    figures_dir = repo_root / "figures"
    for d in (sample_dir, output_dir, figures_dir):
        d.mkdir(parents=True, exist_ok=True)

    df = load_clean_data(repo_root)
    N = len(df)
    print(f"Ukuran dataset bersih: {df.shape} (N = {N})")

    # 1. Ukuran sampel Slovin
    n_hitung = N / (1 + N * E_SLOVIN**2)
    n = math.ceil(n_hitung)
    print("\nRumus Slovin: n = N / (1 + N x e^2)")
    print(f"n = {N} / (1 + {N} x {E_SLOVIN}^2) = {n_hitung:.4f} -> dibulatkan ke atas n = {n}")

    # 2. Stratified random sampling proporsional per Branch
    ukuran_strata = df["Branch"].value_counts().sort_index()
    alokasi = alokasi_proporsional(ukuran_strata, n)

    tabel_alokasi = pd.DataFrame(
        {
            "Branch": ukuran_strata.index,
            "Ukuran Strata (Nh)": ukuran_strata.values,
            "Proporsi (Nh/N)": (ukuran_strata / N).round(4).values,
            "Perhitungan (Nh/N x n)": (ukuran_strata / N * n).round(3).values,
            "Sampel (nh)": alokasi.values,
        }
    )
    tabel_alokasi.loc[len(tabel_alokasi)] = ["Total", N, 1.0, round(n, 3), int(alokasi.sum())]
    print("\nAlokasi sampel per Branch:")
    print(tabel_alokasi)
    tabel_alokasi.to_csv(output_dir / "tabel_alokasi_sampel.csv", index=False)

    bagian = []
    for branch, nh in alokasi.items():
        strata = df[df["Branch"] == branch]
        bagian.append(strata.sample(n=int(nh), random_state=SEED))
    sampel = pd.concat(bagian).sort_values("Date").reset_index(drop=True)

    assert len(sampel) == n
    assert sampel["Invoice ID"].is_unique
    sample_path = sample_dir / f"supermarket_sample_{n}.csv"
    sampel.to_csv(sample_path, index=False, date_format="%Y-%m-%d")
    print(f"\nTersimpan: {sample_path} ({len(sampel)} baris, seed = {SEED})")
    print(sampel["Branch"].value_counts().sort_index())

    # 3. Statistik deskriptif numerik (sampel)
    baris = []
    for k in KOL_NUM:
        x = sampel[k]
        q1, q3 = x.quantile(0.25), x.quantile(0.75)
        modus = x.mode()
        baris.append(
            {
                "Variabel": k,
                "n": x.count(),
                "Mean": x.mean(),
                "Median": x.median(),
                "Modus": modus.iloc[0] if len(modus) < len(x) else np.nan,
                "Std. Deviasi": x.std(),
                "Varians": x.var(),
                "Min": x.min(),
                "Q1": q1,
                "Q3": q3,
                "Maks": x.max(),
                "Range": x.max() - x.min(),
                "IQR": q3 - q1,
                "Koef. Variasi (%)": x.std() / x.mean() * 100,
                "Skewness": x.skew(),
                "Kurtosis": x.kurt(),
            }
        )
    desk_num = pd.DataFrame(baris).round(4)
    print("\nStatistik deskriptif numerik (sampel):")
    print(desk_num.T)
    desk_num.to_csv(output_dir / "tabel_deskriptif_numerik.csv", index=False)

    # Perbandingan mean & std sampel vs populasi (cek keterwakilan)
    banding = pd.DataFrame(
        {
            "Variabel": KOL_NUM,
            "Mean Populasi (N=1000)": [df[k].mean() for k in KOL_NUM],
            "Mean Sampel (n=286)": [sampel[k].mean() for k in KOL_NUM],
            "Std Populasi": [df[k].std() for k in KOL_NUM],
            "Std Sampel": [sampel[k].std() for k in KOL_NUM],
        }
    )
    banding["Selisih Mean (%)"] = (
        (banding["Mean Sampel (n=286)"] - banding["Mean Populasi (N=1000)"])
        / banding["Mean Populasi (N=1000)"]
        * 100
    )
    banding = banding.round(4)
    print("\nPerbandingan sampel vs populasi:")
    print(banding)
    banding.to_csv(output_dir / "tabel_sampel_vs_populasi.csv", index=False)

    # 4. Statistik deskriptif kategorik (tabel frekuensi)
    tabel_kat = []
    for k in KOL_KAT:
        frek = sampel[k].value_counts()
        for kategori, f in frek.items():
            tabel_kat.append(
                {
                    "Variabel": k,
                    "Kategori": kategori,
                    "Frekuensi": int(f),
                    "Persentase (%)": round(f / n * 100, 2),
                    "Proporsi Populasi (%)": round((df[k] == kategori).mean() * 100, 2),
                }
            )
    desk_kat = pd.DataFrame(tabel_kat)
    print("\nTabel frekuensi kategorik (sampel):")
    print(desk_kat)
    desk_kat.to_csv(output_dir / "tabel_deskriptif_kategorik.csv", index=False)

    # 5. Visualisasi (semua memakai sampel n = 286)
    warna = "#4C72B0"

    # Histogram
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for ax, k in zip(axes.ravel(), KOL_NUM):
        ax.hist(sampel[k], bins=15, color=warna, edgecolor="white")
        ax.axvline(sampel[k].mean(), color="#C44E52", linestyle="--", label=f"Mean = {sampel[k].mean():.2f}")
        ax.axvline(sampel[k].median(), color="#55A868", linestyle=":", label=f"Median = {sampel[k].median():.2f}")
        ax.set_title(f"Histogram {k} (n = {n})")
        ax.set_xlabel(k)
        ax.set_ylabel("Frekuensi")
        ax.legend(fontsize=8)
    simpan_grafik(fig, figures_dir / "histogram_numerik.png")

    # Boxplot
    fig, axes = plt.subplots(1, 4, figsize=(12, 4.5))
    for ax, k in zip(axes, KOL_NUM):
        ax.boxplot(sampel[k], widths=0.5, patch_artist=True,
                   boxprops=dict(facecolor="#A1C4E8"), medianprops=dict(color="#C44E52"))
        ax.set_title(k)
        ax.set_xticks([])
    fig.suptitle(f"Boxplot Variabel Numerik (n = {n})")
    simpan_grafik(fig, figures_dir / "boxplot_numerik.png")

    # Boxplot Sales per Branch
    fig, ax = plt.subplots(figsize=(7, 4.5))
    branches = sorted(sampel["Branch"].unique())
    ax.boxplot([sampel.loc[sampel["Branch"] == b, "Sales"] for b in branches],
               patch_artist=True,
               boxprops=dict(facecolor="#A1C4E8"), medianprops=dict(color="#C44E52"))
    ax.set_xticks(range(1, len(branches) + 1), branches)
    ax.set_title(f"Boxplot Sales per Branch (n = {n})")
    ax.set_xlabel("Branch")
    ax.set_ylabel("Sales")
    simpan_grafik(fig, figures_dir / "boxplot_sales_branch.png")

    # Bar chart variabel kategorik
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    for ax, k in zip(axes.ravel(), ["Branch", "Customer type", "Gender", "Payment"]):
        frek = sampel[k].value_counts()
        bars = ax.bar(frek.index, frek.values, color=warna)
        ax.bar_label(bars)
        ax.set_title(f"Frekuensi {k} (n = {n})")
        ax.set_ylabel("Jumlah transaksi")
        ax.set_ylim(0, frek.max() * 1.15)
    simpan_grafik(fig, figures_dir / "bar_kategorik.png")

    # Pie chart Product line
    fig, ax = plt.subplots(figsize=(7, 7))
    frek_pl = sampel["Product line"].value_counts()
    ax.pie(frek_pl.values, labels=frek_pl.index, autopct="%1.1f%%", startangle=90,
           wedgeprops=dict(edgecolor="white"))
    ax.set_title(f"Proporsi Transaksi per Product line (n = {n})")
    simpan_grafik(fig, figures_dir / "pie_product_line.png")

    # Bar chart total Sales per Product line
    fig, ax = plt.subplots(figsize=(9, 5))
    total_pl = sampel.groupby("Product line")["Sales"].sum().sort_values()
    bars = ax.barh(total_pl.index, total_pl.values, color=warna)
    ax.bar_label(bars, fmt="%.0f", padding=3)
    ax.set_title(f"Total Sales per Product line (n = {n})")
    ax.set_xlabel("Total Sales")
    ax.set_xlim(0, total_pl.max() * 1.15)
    simpan_grafik(fig, figures_dir / "bar_sales_product_line.png")

    # Line graph total Sales mingguan
    fig, ax = plt.subplots(figsize=(10, 4.5))
    mingguan = sampel.set_index("Date")["Sales"].resample("W").sum()
    ax.plot(mingguan.index, mingguan.values, marker="o", color=warna)
    ax.set_title(f"Total Sales per Minggu, Januari–Maret 2019 (n = {n})")
    ax.set_xlabel("Minggu (akhir pekan)")
    ax.set_ylabel("Total Sales")
    ax.grid(alpha=0.3)
    simpan_grafik(fig, figures_dir / "line_sales_mingguan.png")

    # Scatter plot Sales terhadap Rating (sampel n = 286, Gambar IV.11)
    r_sr = sampel["Sales"].corr(sampel["Rating"])
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(
        sampel["Rating"],
        sampel["Sales"],
        s=18,
        alpha=0.65,
        color=warna,
        edgecolors="white",
        linewidth=0.3,
    )
    ax.set_title(f"Diagram Pencar Sales terhadap Rating (n = {n}, r = {r_sr:.4f})")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Sales")
    ax.grid(alpha=0.3)
    simpan_grafik(fig, figures_dir / "scatter_sales_rating_sampel.png")

    # Heatmap korelasi
    korelasi = sampel[KOL_NUM].corr()
    korelasi.round(4).to_csv(output_dir / "tabel_korelasi_numerik.csv")
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    im = ax.imshow(korelasi, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(KOL_NUM)), KOL_NUM, rotation=30, ha="right")
    ax.set_yticks(range(len(KOL_NUM)), KOL_NUM)
    for i in range(len(KOL_NUM)):
        for j in range(len(KOL_NUM)):
            v = korelasi.iloc[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center",
                    color="white" if abs(v) > 0.6 else "black")
    fig.colorbar(im, ax=ax, label="Koefisien korelasi Pearson")
    ax.set_title(f"Heatmap Korelasi Variabel Numerik (n = {n})")
    simpan_grafik(fig, figures_dir / "heatmap_korelasi.png")

    print("\nSelesai. Semua anggota memakai", sample_path.name, "untuk analisis setelah sampling.")


if __name__ == "__main__":
    main()
