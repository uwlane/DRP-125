import pandas as pd
from pathlib import Path

# Membaca data hasil standardisasi teks
df = pd.read_csv(Path("data") / "Coffe_sales_bersih_2.csv")

# Standardisasi format waktu
df["Time"] = pd.to_datetime(df["Time"], format="mixed").dt.strftime("%H:%M:%S")

# Cek hasil standardisasi waktu
print("\n5 data waktu setelah standardisasi:")
print(df["Time"].head())

# Cek kembali missing value
print("\nMissing value:")
print(df.isna().sum())

# Cek kembali duplikat
print("\nJumlah duplikat:", df.duplicated().sum())

# Cek ukuran data akhir
print("\nUkuran data akhir:", df.shape)

# Menyimpan hasil akhir
df.to_csv(Path("data") / "Coffe_sales_bersih_3.csv", index=False)

print("\nData berhasil disimpan!")

# Pengecekan Selesai
print("\n--- DATA CLEANING SELESAI ---")