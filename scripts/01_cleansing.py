from pathlib import Path
import pandas as pd

RAW_GITHUB_URL = (
    "https://raw.githubusercontent.com/gilangrstu128/"
    "tubes-statin-kelompok6/main/data/raw/SuperMarket%20Analysis.csv"
)


def resolve_repo_root() -> Path:
    if "__file__" in globals():
        script_dir = Path(__file__).resolve().parent
        if script_dir.name == "scripts":
            return script_dir.parent
        return script_dir
    cwd = Path.cwd()
    if (cwd / "data" / "raw").exists():
        return cwd
    if (cwd.parent / "data" / "raw").exists():
        return cwd.parent
    return cwd


def load_raw_data(repo_root: Path) -> pd.DataFrame:
    local_raw = repo_root / "data" / "raw" / "SuperMarket Analysis.csv"
    if local_raw.exists():
        print(f"Membaca data mentah lokal: {local_raw}")
        return pd.read_csv(local_raw)
    print(f"Membaca data mentah dari GitHub: {RAW_GITHUB_URL}")
    return pd.read_csv(RAW_GITHUB_URL)


def main() -> None:
    # Persiapan
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    repo_root = resolve_repo_root()
    clean_dir = repo_root / "data" / "clean"
    output_dir = repo_root / "output"
    clean_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    df_raw = load_raw_data(repo_root)
    print("Ukuran data mentah:", df_raw.shape)

    # Cek awal dataset
    print("\nLima baris pertama:")
    print(df_raw.head())

    print("\nTipe data:")
    df_raw.info()

    print("\nRingkasan statistik numerik:")
    print(df_raw.describe().T)

    print("\nRingkasan statistik kategorik:")
    print(df_raw.describe(include="object").T)

    print("\nJumlah nilai kosong per kolom:")
    cek_kosong = pd.DataFrame(
        {
            "tipe_data": df_raw.dtypes.astype(str),
            "jumlah_kosong": df_raw.isna().sum(),
            "jumlah_nol": (df_raw == 0).sum(),
            "jumlah_unik": df_raw.nunique(),
        }
    )
    print(cek_kosong)

    # Data cleansing
    print("\nBukti alasan drop kolom:")
    print(
        "gross margin percentage - nilai unik:",
        df_raw["gross margin percentage"].round(4).unique(),
    )
    print()
    print("Pasangan Branch - City:")
    print(pd.crosstab(df_raw["Branch"], df_raw["City"]))
    print()
    print(
        "Selisih maks Tax 5% vs 5% x cogs      :",
        round((df_raw["Tax 5%"] - 0.05 * df_raw["cogs"]).abs().max(), 10),
    )
    print(
        "Selisih maks cogs vs Unit price x Qty :",
        round((df_raw["cogs"] - df_raw["Unit price"] * df_raw["Quantity"]).abs().max(), 10),
    )
    print(
        "Selisih maks gross income vs Tax 5%   :",
        round((df_raw["gross income"] - df_raw["Tax 5%"]).abs().max(), 10),
    )
    print()
    print("Korelasi dengan Sales:")
    print(df_raw[["Tax 5%", "cogs", "gross income"]].corrwith(df_raw["Sales"]).round(4))

    # Drop kolom
    kolom_drop = {
        "gross margin percentage": "Nilai konstan (4,7619) di semua baris",
        "City": "Mengulang Branch (Alex=Yangon, Cairo=Mandalay, Giza=Naypyitaw)",
        "Tax 5%": "Turunan langsung: 5% dari cogs, korelasi dengan Sales = 1",
        "cogs": "Turunan langsung: Unit price x Quantity, korelasi dengan Sales = 1",
        "gross income": "Identik dengan Tax 5%",
        "Time": "Tidak dipakai di rumusan masalah atau grafik",
    }
    df = df_raw.drop(columns=list(kolom_drop))
    print("\nDrop kolom:")
    print("Jumlah kolom sebelum:", df_raw.shape[1], "| sesudah:", df.shape[1])
    print(pd.DataFrame({"Kolom di-drop": list(kolom_drop), "Alasan": list(kolom_drop.values())}))

    # Cek duplikat
    print("\nCek duplikat:")
    baris_sebelum = len(df)
    print("Baris duplikat penuh :", df_raw.duplicated().sum())
    print("Invoice ID ganda     :", df["Invoice ID"].duplicated().sum())
    df = df.drop_duplicates(subset="Invoice ID")
    print("Jumlah baris sebelum :", baris_sebelum, "| sesudah:", len(df))

    # Penanganan nilai kosong
    print("\nPenanganan nilai kosong:")
    kol_num = ["Unit price", "Quantity", "Sales", "Rating"]
    kol_kat = ["Branch", "Customer type", "Gender", "Product line", "Payment"]

    kosong_sebelum = df.isna().sum()
    for k in kol_num:
        df[k] = df[k].fillna(df[k].mean())
    for k in kol_kat:
        df[k] = df[k].fillna(df[k].mode()[0])
    kosong_sesudah = df.isna().sum()
    print(pd.DataFrame({"kosong_sebelum": kosong_sebelum, "kosong_sesudah": kosong_sesudah}))

    # Konsistensi label kategori
    print("\nKonsistensi label kategori:")
    for k in kol_kat:
        df[k] = df[k].str.strip()
        print(k, "->", df[k].value_counts().to_dict())

    # Konversi tipe Date
    print("\nKonversi tipe Date:")
    print("Tipe Date sebelum:", df["Date"].dtype)
    df["Date"] = pd.to_datetime(df["Date"], format="%m/%d/%Y")
    print("Tipe Date sesudah:", df["Date"].dtype)
    print("Periode:", df["Date"].min().date(), "s.d.", df["Date"].max().date())

    # Validasi akhir dan simpan dataset bersih
    print("\nValidasi akhir:")
    n_clean = len(df)
    print("Jumlah record setelah cleansing (N):", n_clean)
    print("Jumlah kolom:", df.shape[1])
    print("Total nilai kosong tersisa:", int(df.isna().sum().sum()))
    print("Total baris duplikat tersisa:", int(df.duplicated().sum()))
    df.info()

    clean_path = clean_dir / "supermarket_clean.csv"
    df.to_csv(clean_path, index=False)
    print(f"Tersimpan: {clean_path}")
    print(df.head(10))

    # Tabel ringkasan cleansing
    print("\nTabel ringkasan cleansing:")
    ringkasan = pd.DataFrame(
        [
            [
                "gross margin percentage, City, Tax 5%, cogs, gross income, Time",
                "Kolom tidak dipakai (konstan/turunan/berulang)",
                "17 kolom",
                "Drop 6 kolom dengan alasan per kolom",
                f"{df.shape[1]} kolom",
            ],
            [
                "Invoice ID dan seluruh kolom",
                "Data ganda (duplikat)",
                f"{int(df_raw.duplicated().sum())} baris",
                "Dicek; tidak ada baris yang dihapus",
                f"{n_clean} baris",
            ],
            [
                "Unit price, Quantity, Sales, Rating",
                "Data kosong (null)",
                f"{int(df_raw[kol_num].isna().sum().sum())} sel",
                "Dicek; imputasi mean bila ada",
                f"{n_clean} baris",
            ],
            [
                "Branch, Customer type, Gender, Product line, Payment",
                "Data kosong / label tidak konsisten",
                f"{int(df_raw[kol_kat].isna().sum().sum())} sel",
                "Dicek; imputasi modus bila ada",
                f"{n_clean} baris",
            ],
            [
                "Date",
                "Tipe data teks",
                f"{n_clean} baris",
                "Diubah ke tipe tanggal (YYYY-MM-DD)",
                f"{n_clean} baris",
            ],
        ],
        columns=[
            "Nama Kolom",
            "Jenis Masalah",
            "Jumlah Awal",
            "Tindakan Cleansing",
            "Jumlah Akhir (Valid)",
        ],
    )
    summary_path = output_dir / "tabel_ringkasan_cleansing.csv"
    ringkasan.to_csv(summary_path, index=False)
    print(f"Tersimpan: {summary_path}")
    print(ringkasan)


if __name__ == "__main__":
    main()
