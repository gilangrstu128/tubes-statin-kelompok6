import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

BASE_GITHUB_URL = "https://raw.githubusercontent.com/gilangrstu128/tubes-statin-kelompok6/main/"

KOL_NUM = ["Unit price", "Quantity", "Sales", "Rating"]
KOL_KAT = ["Branch", "Customer type", "Gender", "Product line", "Payment"]
ALPHA = 0.05


def resolve_repo_root() -> Path:
    if "__file__" in globals():
        script_dir = Path(__file__).resolve().parent
        if script_dir.name == "scripts":
            return script_dir.parent
        return script_dir
    cwd = Path.cwd()
    if (cwd / "data").exists():
        return cwd
    if (cwd.parent / "data").exists():
        return cwd.parent
    return cwd


def load_csv(repo_root: Path, rel_path: str) -> pd.DataFrame:
    local = repo_root / rel_path
    if local.exists():
        print(f"Membaca file lokal: {local}")
        df = pd.read_csv(local)
    else:
        url = BASE_GITHUB_URL + rel_path
        print(f"Membaca file dari GitHub: {url}")
        df = pd.read_csv(url)
    df["Date"] = pd.to_datetime(df["Date"], format="mixed")
    return df


def simpan_grafik(fig, path: Path) -> None:
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    print(f"Tersimpan: {path}")
    if "ipykernel" in sys.modules:
        plt.show()
    else:
        plt.close(fig)


def keputusan(p: float) -> str:
    return "Tolak H0" if p < ALPHA else "Gagal tolak H0"


def main() -> None:
    # Persiapan
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    repo_root = resolve_repo_root()
    output_dir = repo_root / "output"
    figures_dir = repo_root / "figures"
    output_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    df = load_csv(repo_root, "data/clean/supermarket_clean.csv")
    sampel = load_csv(repo_root, "data/sample/supermarket_sample_286.csv")
    N, n = len(df), len(sampel)
    print(f"Data bersih: {df.shape} (N = {N}) | Sampel: {sampel.shape} (n = {n})")
    warna = "#4C72B0"

    # =====================================================================
    # BAGIAN 1. EXPLORATORY DATA ANALYSIS (data bersih N = 1.000)
    # =====================================================================
    print("\n" + "=" * 70 + "\nEDA (data bersih N = 1.000)\n" + "=" * 70)

    # 1a. Ringkasan struktur data
    struktur = pd.DataFrame(
        {
            "Tipe data": df.dtypes.astype(str),
            "Jumlah nilai": df.count(),
            "Nilai kosong": df.isna().sum(),
            "Nilai unik": df.nunique(),
        }
    )
    print("\nStruktur data:")
    print(struktur)
    struktur.to_csv(output_dir / "eda_struktur_data.csv")

    # 1b. Pencilan per variabel numerik (aturan IQR)
    baris = []
    for k in KOL_NUM:
        q1, q3 = df[k].quantile([0.25, 0.75])
        iqr = q3 - q1
        bawah, atas = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        jml = int(((df[k] < bawah) | (df[k] > atas)).sum())
        baris.append(
            {"Variabel": k, "Q1": q1, "Q3": q3, "IQR": iqr,
             "Batas bawah": bawah, "Batas atas": atas, "Jumlah pencilan": jml}
        )
    pencilan = pd.DataFrame(baris).round(4)
    print("\nPencilan (aturan IQR):")
    print(pencilan)
    pencilan.to_csv(output_dir / "eda_pencilan_iqr.csv", index=False)

    # 1c. Ringkasan Sales per kategori
    ringkas = []
    for k in KOL_KAT:
        g = df.groupby(k)["Sales"].agg(["count", "mean", "median", "std", "sum"])
        for kategori, row in g.iterrows():
            ringkas.append({"Variabel": k, "Kategori": kategori, "Jumlah transaksi": int(row["count"]),
                            "Mean Sales": row["mean"], "Median Sales": row["median"],
                            "Std Sales": row["std"], "Total Sales": row["sum"]})
    ringkas = pd.DataFrame(ringkas).round(2)
    print("\nSales per kategori:")
    print(ringkas)
    ringkas.to_csv(output_dir / "eda_sales_per_kategori.csv", index=False)

    # 1d. Tabulasi silang yang relevan dengan RM
    ct_pay = pd.crosstab(df["Customer type"], df["Payment"], margins=True, margins_name="Total")
    ct_pl = pd.crosstab(df["Product line"], df["Branch"], margins=True, margins_name="Total")
    print("\nCustomer type x Payment:")
    print(ct_pay)
    print("\nProduct line x Branch:")
    print(ct_pl)
    ct_pay.to_csv(output_dir / "eda_crosstab_customer_payment.csv")
    ct_pl.to_csv(output_dir / "eda_crosstab_productline_branch.csv")

    # 1e. Korelasi data penuh
    kor = df[KOL_NUM].corr().round(4)
    print("\nKorelasi Pearson (N = 1.000):")
    print(kor)
    kor.to_csv(output_dir / "eda_korelasi_populasi.csv")

    # Grafik EDA: Sales per Customer type dan per Branch
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for ax, k in zip(axes, ["Customer type", "Branch"]):
        kat = sorted(df[k].unique())
        ax.boxplot([df.loc[df[k] == c, "Sales"] for c in kat], patch_artist=True,
                   boxprops=dict(facecolor="#A1C4E8"), medianprops=dict(color="#C44E52"))
        ax.set_xticks(range(1, len(kat) + 1), kat)
        ax.set_title(f"Sales per {k} (N = {N})")
        ax.set_xlabel(k)
        ax.set_ylabel("Sales")
    simpan_grafik(fig, figures_dir / "eda_boxplot_sales_kategori.png")

    # Grafik EDA: rata-rata Sales per Product line dan Gender
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), gridspec_kw={"width_ratios": [2, 1]})
    m_pl = df.groupby("Product line")["Sales"].mean().sort_values()
    b = axes[0].barh(m_pl.index, m_pl.values, color=warna)
    axes[0].bar_label(b, fmt="%.1f", padding=3)
    axes[0].set_xlim(0, m_pl.max() * 1.18)
    axes[0].set_title(f"Rata-rata Sales per Product line (N = {N})")
    axes[0].set_xlabel("Rata-rata Sales")
    m_g = df.groupby("Gender")["Sales"].mean()
    b = axes[1].bar(m_g.index, m_g.values, color=warna)
    axes[1].bar_label(b, fmt="%.1f")
    axes[1].set_ylim(0, m_g.max() * 1.15)
    axes[1].set_title(f"Rata-rata Sales per Gender (N = {N})")
    axes[1].set_ylabel("Rata-rata Sales")
    simpan_grafik(fig, figures_dir / "eda_mean_sales_productline_gender.png")

    # Grafik EDA: scatter Sales vs Rating
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(df["Rating"], df["Sales"], s=12, alpha=0.5, color=warna)
    ax.set_title(f"Sebaran Sales terhadap Rating (N = {N}, r = {kor.loc['Sales', 'Rating']:.3f})")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Sales")
    simpan_grafik(fig, figures_dir / "eda_scatter_sales_rating.png")

    # Grafik EDA RM2: persentase metode pembayaran per Customer type
    pct_pay = pd.crosstab(df["Customer type"], df["Payment"], normalize="index") * 100
    fig, ax = plt.subplots(figsize=(8, 4.5))
    x = np.arange(len(pct_pay.columns))
    lebar = 0.38
    for i, (ct, warna_ct) in enumerate(zip(pct_pay.index, ["#4C72B0", "#DD8452"])):
        b = ax.bar(x + (i - 0.5) * lebar, pct_pay.loc[ct].values, lebar, label=ct, color=warna_ct)
        ax.bar_label(b, fmt="%.1f%%", padding=2, fontsize=9)
    ax.set_xticks(x, pct_pay.columns)
    ax.set_ylim(0, pct_pay.values.max() * 1.35)
    ax.set_ylabel("Persentase transaksi (%)")
    ax.set_title(f"Metode Pembayaran per Customer type (N = {N})")
    ax.legend(title="Customer type", ncol=2, loc="upper center")
    simpan_grafik(fig, figures_dir / "eda_rm2_payment_customer.png")

    # Grafik EDA RM4: jumlah transaksi Product line per Branch
    ct4 = pd.crosstab(df["Product line"], df["Branch"])
    fig, ax = plt.subplots(figsize=(10, 4.8))
    x = np.arange(len(ct4.index))
    lebar = 0.27
    for i, (br, warna_br) in enumerate(zip(ct4.columns, ["#4C72B0", "#DD8452", "#55A868"])):
        b = ax.bar(x + (i - 1) * lebar, ct4[br].values, lebar, label=br, color=warna_br)
        ax.bar_label(b, padding=2, fontsize=8)
    ax.set_xticks(x, ct4.index, rotation=15, ha="right")
    ax.set_ylim(0, ct4.values.max() * 1.32)
    ax.set_ylabel("Jumlah transaksi")
    ax.set_title(f"Jumlah Transaksi Product line per Branch (N = {N})")
    ax.legend(title="Branch", ncol=3, loc="upper center")
    simpan_grafik(fig, figures_dir / "eda_rm4_productline_branch.png")

    # =====================================================================
    # BAGIAN 2. RM1 - Rata-rata Sales Member vs Normal (sampel n = 286)
    # H0: mu_Member = mu_Normal   |   H1: mu_Member != mu_Normal
    # =====================================================================
    print("\n" + "=" * 70 + "\nRM1: Uji-t dua sampel Sales Member vs Normal (n = 286)\n" + "=" * 70)

    member = sampel.loc[sampel["Customer type"] == "Member", "Sales"]
    normal = sampel.loc[sampel["Customer type"] == "Normal", "Sales"]

    desk_rm1 = sampel.groupby("Customer type")["Sales"].agg(["count", "mean", "median", "std", "var"]).round(4)
    print("\nDeskriptif per kelompok:")
    print(desk_rm1)
    desk_rm1.to_csv(output_dir / "rm1_deskriptif.csv")

    # Uji asumsi: normalitas per kelompok dan homogenitas varians
    sw_m = stats.shapiro(member)
    sw_n = stats.shapiro(normal)
    lev1 = stats.levene(member, normal, center="median")
    varians_sama = lev1.pvalue >= ALPHA

    # Uji-t (Student bila varians homogen, Welch bila tidak)
    t_res = stats.ttest_ind(member, normal, equal_var=varians_sama)
    nama_uji = "Uji-t Student (varians sama)" if varians_sama else "Uji-t Welch (varians tidak sama)"
    ci = t_res.confidence_interval(confidence_level=1 - ALPHA)
    selisih = member.mean() - normal.mean()

    # Ukuran efek Cohen's d
    sp = np.sqrt(((len(member) - 1) * member.var() + (len(normal) - 1) * normal.var())
                 / (len(member) + len(normal) - 2))
    cohen_d = selisih / sp

    # Uji pembanding nonparametrik (karena Sales tidak normal)
    mw = stats.mannwhitneyu(member, normal, alternative="two-sided")

    hasil_rm1 = pd.DataFrame(
        [
            ["Shapiro-Wilk Sales Member", sw_m.statistic, sw_m.pvalue, "Normal" if sw_m.pvalue >= ALPHA else "Tidak normal"],
            ["Shapiro-Wilk Sales Normal", sw_n.statistic, sw_n.pvalue, "Normal" if sw_n.pvalue >= ALPHA else "Tidak normal"],
            ["Levene (homogenitas varians)", lev1.statistic, lev1.pvalue, "Varians homogen" if varians_sama else "Varians tidak homogen"],
            [nama_uji, t_res.statistic, t_res.pvalue, keputusan(t_res.pvalue)],
            ["Mann-Whitney U (pembanding)", mw.statistic, mw.pvalue, keputusan(mw.pvalue)],
        ],
        columns=["Uji", "Statistik", "p-value", "Keputusan"],
    )
    hasil_rm1["Statistik"] = hasil_rm1["Statistik"].round(4)
    hasil_rm1["p-value"] = hasil_rm1["p-value"].round(4)
    print("\nHasil uji RM1:")
    print(hasil_rm1)
    print(f"\nDerajat bebas         : {t_res.df:.2f}")
    print(f"Selisih mean (M - N)  : {selisih:.4f}")
    print(f"CI 95% selisih mean   : [{ci.low:.4f}, {ci.high:.4f}]")
    print(f"Cohen's d             : {cohen_d:.4f}")
    print(f"Kesimpulan            : {keputusan(t_res.pvalue)} pada alpha = {ALPHA}")
    hasil_rm1.to_csv(output_dir / "rm1_hasil_uji.csv", index=False)

    ringkasan_rm1 = pd.DataFrame(
        [{
            "Uji": nama_uji, "n Member": len(member), "n Normal": len(normal),
            "Mean Member": member.mean(), "Mean Normal": normal.mean(),
            "Selisih mean": selisih, "t hitung": t_res.statistic, "df": t_res.df,
            "t tabel (dua sisi)": stats.t.ppf(1 - ALPHA / 2, t_res.df),
            "p-value": t_res.pvalue, "CI 95% bawah": ci.low, "CI 95% atas": ci.high,
            "Cohen's d": cohen_d, "Keputusan": keputusan(t_res.pvalue),
        }]
    ).round(4)
    ringkasan_rm1.to_csv(output_dir / "rm1_ringkasan_uji_t.csv", index=False)

    # Grafik RM1
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].boxplot([member, normal], patch_artist=True,
                    boxprops=dict(facecolor="#A1C4E8"), medianprops=dict(color="#C44E52"))
    axes[0].set_xticks([1, 2], [f"Member (n={len(member)})", f"Normal (n={len(normal)})"])
    axes[0].set_title("Boxplot Sales per Customer type")
    axes[0].set_ylabel("Sales")
    means = [member.mean(), normal.mean()]
    errs = []
    for x in (member, normal):
        ci_x = stats.t.interval(1 - ALPHA, len(x) - 1, loc=x.mean(), scale=stats.sem(x))
        errs.append(x.mean() - ci_x[0])
    bars = axes[1].bar(["Member", "Normal"], means, yerr=errs, capsize=8, color=warna)
    axes[1].bar_label(bars, fmt="%.2f", padding=12)
    axes[1].set_ylim(0, max(means) * 1.35)
    axes[1].set_title("Rata-rata Sales dan CI 95%")
    axes[1].set_ylabel("Rata-rata Sales")
    fig.suptitle(f"RM1: Sales Member vs Normal (n = {n}, p = {t_res.pvalue:.4f})")
    simpan_grafik(fig, figures_dir / "rm1_sales_customer_type.png")

    # =====================================================================
    # BAGIAN 3. RM3 - Rata-rata Sales antar Branch (sampel n = 286)
    # H0: mu_Alex = mu_Cairo = mu_Giza  |  H1: minimal satu berbeda
    # =====================================================================
    print("\n" + "=" * 70 + "\nRM3: One-Way ANOVA Sales antar Branch (n = 286)\n" + "=" * 70)

    branches = sorted(sampel["Branch"].unique())
    grup = [sampel.loc[sampel["Branch"] == b, "Sales"] for b in branches]

    desk_rm3 = sampel.groupby("Branch")["Sales"].agg(["count", "mean", "median", "std", "var"]).round(4)
    print("\nDeskriptif per Branch:")
    print(desk_rm3)
    desk_rm3.to_csv(output_dir / "rm3_deskriptif.csv")

    # Tabel ANOVA manual (SS, df, MS, F)
    grand_mean = sampel["Sales"].mean()
    ssb = sum(len(g) * (g.mean() - grand_mean) ** 2 for g in grup)
    ssw = sum(((g - g.mean()) ** 2).sum() for g in grup)
    df_b, df_w = len(grup) - 1, n - len(grup)
    msb, msw = ssb / df_b, ssw / df_w
    f_hitung = msb / msw
    p_anova = stats.f.sf(f_hitung, df_b, df_w)
    f_tabel = stats.f.ppf(1 - ALPHA, df_b, df_w)
    eta_sq = ssb / (ssb + ssw)

    tabel_anova = pd.DataFrame(
        [
            ["Antar kelompok (Branch)", ssb, df_b, msb, f_hitung, f_tabel, p_anova],
            ["Dalam kelompok (Error)", ssw, df_w, msw, np.nan, np.nan, np.nan],
            ["Total", ssb + ssw, n - 1, np.nan, np.nan, np.nan, np.nan],
        ],
        columns=["Sumber variasi", "SS", "df", "MS", "F hitung", "F tabel", "p-value"],
    ).round(4)
    print("\nTabel ANOVA:")
    print(tabel_anova)
    print(f"Eta squared: {eta_sq:.4f}")
    print(f"Kesimpulan : {keputusan(p_anova)} pada alpha = {ALPHA}")
    tabel_anova.to_csv(output_dir / "rm3_tabel_anova.csv", index=False)

    # Uji asumsi dan pembanding
    lev3 = stats.levene(*grup, center="median")
    sw3 = [stats.shapiro(g) for g in grup]
    kw = stats.kruskal(*grup)
    asumsi_rm3 = pd.DataFrame(
        [[f"Shapiro-Wilk Sales {b}", s.statistic, s.pvalue,
          "Normal" if s.pvalue >= ALPHA else "Tidak normal"] for b, s in zip(branches, sw3)]
        + [
            ["Levene (homogenitas varians)", lev3.statistic, lev3.pvalue,
             "Varians homogen" if lev3.pvalue >= ALPHA else "Varians tidak homogen"],
            ["One-Way ANOVA", f_hitung, p_anova, keputusan(p_anova)],
            ["Kruskal-Wallis (pembanding)", kw.statistic, kw.pvalue, keputusan(kw.pvalue)],
        ],
        columns=["Uji", "Statistik", "p-value", "Keputusan"],
    )
    asumsi_rm3["Statistik"] = asumsi_rm3["Statistik"].round(4)
    asumsi_rm3["p-value"] = asumsi_rm3["p-value"].round(4)
    print("\nUji asumsi dan pembanding RM3:")
    print(asumsi_rm3)
    asumsi_rm3.to_csv(output_dir / "rm3_uji_asumsi.csv", index=False)

    # Uji lanjut Tukey HSD (dilaporkan untuk melihat pasangan yang paling berbeda)
    tukey = pairwise_tukeyhsd(sampel["Sales"], sampel["Branch"], alpha=ALPHA)
    tabel_tukey = pd.DataFrame(tukey.summary().data[1:], columns=tukey.summary().data[0])
    print("\nTukey HSD:")
    print(tabel_tukey)
    tabel_tukey.to_csv(output_dir / "rm3_tukey_hsd.csv", index=False)

    # Grafik RM3
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].boxplot(grup, patch_artist=True,
                    boxprops=dict(facecolor="#A1C4E8"), medianprops=dict(color="#C44E52"))
    axes[0].set_xticks(range(1, len(branches) + 1), [f"{b} (n={len(g)})" for b, g in zip(branches, grup)])
    axes[0].set_title("Boxplot Sales per Branch")
    axes[0].set_ylabel("Sales")
    means = [g.mean() for g in grup]
    errs = [g.mean() - stats.t.interval(1 - ALPHA, len(g) - 1, loc=g.mean(), scale=stats.sem(g))[0] for g in grup]
    bars = axes[1].bar(branches, means, yerr=errs, capsize=8, color=warna)
    axes[1].bar_label(bars, fmt="%.2f", padding=12)
    axes[1].set_ylim(0, max(means) * 1.4)
    axes[1].set_title("Rata-rata Sales dan CI 95%")
    axes[1].set_ylabel("Rata-rata Sales")
    fig.suptitle(f"RM3: Sales antar Branch (n = {n}, F = {f_hitung:.3f}, p = {p_anova:.4f})")
    simpan_grafik(fig, figures_dir / "rm3_sales_branch.png")

    print("\nSelesai.")


if __name__ == "__main__":
    main()
