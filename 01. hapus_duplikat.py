import pandas as pd
from pathlib import Path

# Membaca data mentah
df = pd.read_csv(Path("data") / "Coffe_sales.csv")

# Mengecek jumlah duplikat
jumlah_duplikat = df.duplicated().sum()
print("\nJumlah data duplikat:", jumlah_duplikat)

# Menghapus data duplikat jika ditemukan
df = df.drop_duplicates()

# Mengecek kembali jumlah duplikat
print("\nDuplikat setelah cleaning:", df.duplicated().sum())

# Menyimpan hasil
df.to_csv(Path("data") / "Coffe_sales_bersih_1.csv", index=False)

print("\nData berhasil disimpan!")