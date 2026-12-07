import sys
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
from statsmodels.stats.diagnostic import lilliefors

CLEAN_GITHUB_URLS = [
    "https://raw.githubusercontent.com/gilangrstu128/tubes-statin-kelompok6/main/data/clean/supermarket_clean.csv",
    "https://raw.githubusercontent.com/gilangrstu128/tubes-statin-kelompok6/gilang/data/clean/supermarket_clean.csv",
]

KOL_NUM = ["Unit price", "Quantity", "Sales", "Rating"]
ALPHA = 0.05


def resolve_repo_root() -> Path:
    if "__file__" in globals():
        script_dir = Path(__file__).resolve().parent
        if script_dir.name == "scripts":
            return script_dir.parent
        return script_dir
    cwd = Path.cwd()
    if (cwd / "data" / "clean").exists() or (cwd / "data" / "raw").exists():
        return cwd
    if (cwd.parent / "data" / "clean").exists() or (cwd.parent / "data" / "raw").exists():
        return cwd.parent
    return cwd


def load_clean_data(repo_root: Path) -> pd.DataFrame:
    candidates = [
        repo_root / "data" / "clean" / "supermarket_clean.csv",
        Path.cwd() / "supermarket_clean.csv",
    ]
    for path in candidates:
        if path.exists():
            print(f"Membaca data bersih lokal: {path}")
            return pd.read_csv(path)

    for url in CLEAN_GITHUB_URLS:
        try:
            print(f"Membaca data bersih dari GitHub: {url}")
            return pd.read_csv(url)
        except Exception:
            continue

    raise FileNotFoundError(
        "Dataset bersih 'data/clean/supermarket_clean.csv' belum ditemukan. "
        "Jalankan scripts/01_cleansing.py terlebih dahulu."
    )


def main() -> None:
    # Persiapan
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    repo_root = resolve_repo_root()
    output_dir = repo_root / "output"
    figures_dir = repo_root / "figures"
    output_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    df = load_clean_data(repo_root)
    n_clean = len(df)
    print(f"Ukuran dataset bersih: {df.shape} (N = {n_clean})")

    # Uji normalitas
    baris = []
    for k in KOL_NUM:
        x = df[k]
        w, p_sw = stats.shapiro(x)
        d, p_lf = lilliefors(x, dist="norm")
        k2, p_dp = stats.normaltest(x)
        baris.append(
            {
                "Variabel": k,
                "N": len(x),
                "Skewness": round(x.skew(), 4),
                "Kurtosis": round(x.kurt(), 4),
                "Shapiro-Wilk W": round(w, 4),
                "p Shapiro-Wilk": p_sw,
                "Lilliefors D": round(d, 4),
                "p Lilliefors": p_lf,
                "D'Agostino K2": round(k2, 4),
                "p D'Agostino": p_dp,
                "Kesimpulan": "Normal" if min(p_sw, p_lf, p_dp) >= ALPHA else "Tidak Normal",
            }
        )

    hasil_normalitas = pd.DataFrame(baris)
    table_path = output_dir / "tabel_uji_normalitas.csv"
    hasil_normalitas.to_csv(table_path, index=False)
    print(f"\nTersimpan: {table_path}")
    print(hasil_normalitas)

    # Q-Q plot
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for ax, k in zip(axes.ravel(), KOL_NUM):
        stats.probplot(df[k], dist="norm", plot=ax)
        ax.set_title(f"Q-Q Plot {k} (N = {n_clean})")
        ax.set_xlabel("Kuantil teoretis")
        ax.set_ylabel("Kuantil data")
    plt.tight_layout()

    fig_path = figures_dir / "qqplot_normalitas.png"
    plt.savefig(fig_path, dpi=200)
    print(f"Tersimpan: {fig_path}")

    if "ipykernel" in sys.modules:
        plt.show()
    else:
        plt.close(fig)


if __name__ == "__main__":
    main()
