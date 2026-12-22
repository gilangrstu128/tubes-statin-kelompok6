"""Analisis RM2, RM4, RM5 pada sampel yang sama (n=286)."""

from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import confint_proportions_2indep, proportions_ztest


ALPHA = 0.05
ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "data" / "sample" / "supermarket_sample_286.csv"
OUT = ROOT / "output"
FIG = ROOT / "figures"


def save_figure(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / name, dpi=200)
    if "ipykernel" in sys.modules:
        plt.show()
    else:
        plt.close(fig)


def decision(p):
    return "Tolak H0" if p < ALPHA else "Gagal tolak H0"


def main():
    if not SAMPLE.exists():
        raise FileNotFoundError(f"Sampel belum ada: {SAMPLE}; jalankan script 03 dahulu")
    OUT.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    df = pd.read_csv(SAMPLE)
    required = {"Invoice ID", "Customer type", "Payment", "Branch", "Product line", "Sales", "Rating"}
    if missing := required.difference(df.columns):
        raise ValueError(f"Kolom sampel tidak lengkap: {sorted(missing)}")
    if df["Invoice ID"].duplicated().any() or df[list(required)].isna().any().any():
        raise ValueError("Sampel mengandung ID ganda atau nilai kosong pada variabel analisis")
    if len(df) != 286:
        raise ValueError(f"Diharapkan sampel 286 transaksi; ditemukan {len(df)}")

    # RM2: p(Member, Ewallet) - p(Normal, Ewallet), uji dua sisi.
    groups = ["Member", "Normal"]
    if set(df["Customer type"]) != set(groups):
        raise ValueError("Customer type harus tepat Member dan Normal")
    counts = np.array([((df["Customer type"] == g) & (df["Payment"] == "Ewallet")).sum() for g in groups])
    sizes = np.array([(df["Customer type"] == g).sum() for g in groups])
    z, p2 = proportions_ztest(counts, sizes, alternative="two-sided")
    ci2 = confint_proportions_2indep(int(counts[0]), int(sizes[0]), int(counts[1]), int(sizes[1]),
                                    compare="diff", method="newcomb", alpha=ALPHA)
    diff = counts[0] / sizes[0] - counts[1] / sizes[1]
    pd.DataFrame([{
        "n Member": sizes[0], "Ewallet Member": counts[0], "Proporsi Member": counts[0] / sizes[0],
        "n Normal": sizes[1], "Ewallet Normal": counts[1], "Proporsi Normal": counts[1] / sizes[1],
        "Selisih proporsi (Member-Normal)": diff, "z hitung": z, "p-value": p2,
        "CI 95% bawah (Newcombe)": ci2[0], "CI 95% atas (Newcombe)": ci2[1],
        "Keputusan": decision(p2),
    }]).round(6).to_csv(OUT / "rm2_uji_dua_proporsi.csv", index=False)
    tab2 = pd.crosstab(df["Customer type"], df["Payment"]).reindex(groups)
    tab2.to_csv(OUT / "rm2_customer_payment.csv")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    pcts = counts / sizes * 100
    bars = ax.bar(groups, pcts, color=["#4C72B0", "#DD8452"])
    ax.bar_label(bars, labels=[f"{v:.1f}% ({k}/{n})" for v, k, n in zip(pcts, counts, sizes)], padding=3)
    ax.set_ylim(0, max(pcts) * 1.3)
    ax.set_xlabel("Jenis pelanggan")
    ax.set_ylabel("Persentase transaksi Ewallet (%)")
    ax.set_title(f"RM2: Pembayaran Ewallet menurut jenis pelanggan (p={p2:.4f})")
    save_figure(fig, "rm2_ewallet_customer_type.png")

    # RM4: independensi Product line dan Branch.
    tab4 = pd.crosstab(df["Product line"], df["Branch"]).sort_index(axis=0).sort_index(axis=1)
    if tab4.shape != (6, 3):
        raise ValueError(f"Diharapkan tabel 6x3; ditemukan {tab4.shape}")
    chi2, p4, dof, expected = stats.chi2_contingency(tab4, correction=False)
    expected_df = pd.DataFrame(expected, index=tab4.index, columns=tab4.columns)
    residual = (tab4 - expected_df) / np.sqrt(expected_df)
    cramers_v = np.sqrt(chi2 / (tab4.to_numpy().sum() * min(tab4.shape[0]-1, tab4.shape[1]-1)))
    tab4.to_csv(OUT / "rm4_observed.csv")
    expected_df.round(4).to_csv(OUT / "rm4_expected.csv")
    residual.round(4).to_csv(OUT / "rm4_residual_pearson.csv")
    pd.DataFrame([{"Chi-square": chi2, "df": dof, "p-value": p4,
                   "Expected minimum": expected.min(), "Expected < 5": int((expected < 5).sum()),
                   "Cramer's V": cramers_v, "Keputusan": decision(p4)}]
                 ).round(6).to_csv(OUT / "rm4_uji_chi_square.csv", index=False)
    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(tab4.index))
    for i, branch in enumerate(tab4.columns):
        bars = ax.bar(x + (i-1)*0.25, tab4[branch].values, width=0.25, label=branch)
        ax.bar_label(bars, fontsize=8)
    ax.set_xticks(x, tab4.index, rotation=15, ha="right")
    ax.set_xlabel("Product line")
    ax.set_ylabel("Jumlah transaksi")
    ax.set_title(f"RM4: Product line per Branch (p={p4:.4f})")
    ax.legend()
    save_figure(fig, "rm4_productline_branch.png")

    # RM5: hubungan linear Sales dengan Rating, X=Rating, Y=Sales.
    x = df["Rating"].astype(float).to_numpy()
    y = df["Sales"].astype(float).to_numpy()
    regression = stats.linregress(x, y)
    rho, p_spearman = stats.spearmanr(x, y)
    residual5 = y - (regression.intercept + regression.slope * x)
    tcrit = stats.t.ppf(1-ALPHA/2, len(df)-2)
    low = regression.slope - tcrit * regression.stderr
    high = regression.slope + tcrit * regression.stderr
    pd.DataFrame([{"n": len(df), "X": "Rating", "Y": "Sales", "Pearson r": regression.rvalue,
                   "Pearson p-value": regression.pvalue, "Intercept": regression.intercept,
                   "Slope": regression.slope, "Slope SE": regression.stderr,
                   "Slope CI 95% bawah": low, "Slope CI 95% atas": high,
                   "R-squared": regression.rvalue**2, "Spearman rho": rho,
                   "Spearman p-value": p_spearman, "Keputusan Pearson": decision(regression.pvalue)}]
                 ).round(6).to_csv(OUT / "rm5_korelasi_regresi.csv", index=False)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].scatter(x, y, s=16, alpha=.55)
    xs = np.linspace(x.min(), x.max(), 100)
    axes[0].plot(xs, regression.intercept + regression.slope * xs, color="#C44E52")
    axes[0].set(
        xlabel="Rating",
        ylabel="Sales",
        title=f"Sales vs Rating\n(r={regression.rvalue:.3f}, R²={regression.rvalue**2:.3f})",
    )
    axes[1].scatter(regression.intercept + regression.slope*x, residual5, s=16, alpha=.55)
    axes[1].axhline(0, color="#C44E52", linestyle="--")
    axes[1].set(xlabel="Sales prediksi", ylabel="Residual", title="Residual terhadap nilai prediksi")
    save_figure(fig, "rm5_sales_rating_regresi.png")

    print(f"RM2: z={z:.4f}, p={p2:.4f}, beda={diff:.4f}, CI={ci2}")
    print(f"RM4: chi2={chi2:.4f}, df={dof}, p={p4:.4f}, V={cramers_v:.4f}")
    print(f"RM5: r={regression.rvalue:.4f}, p={regression.pvalue:.4f}, R2={regression.rvalue**2:.4f}")


if __name__ == "__main__":
    main()
