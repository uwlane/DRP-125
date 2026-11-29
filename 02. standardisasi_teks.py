import pandas as pd
from pathlib import Path

# Membaca data hasil penghapusan duplikat
df = pd.read_csv(Path("data") / "Coffe_sales_bersih_1.csv")

# Standardisasi nama kopi
df["coffee_name"] = df["coffee_name"].str.strip().str.title()
print("\nKategori coffee_name:")
print(df["coffee_name"].value_counts())

# Standardisasi jenis pembayaran
df["cash_type"] = df["cash_type"].str.strip().str.lower()
print("\nKategori cash_type:")
print(df["cash_type"].value_counts())

# Standardisasi pembagian waktu
df["Time_of_Day"] = df["Time_of_Day"].str.strip().str.title()
print("\nKategori Time_of_Day:")
print(df["Time_of_Day"].value_counts())

# Standardisasi nama hari
df["Weekday"] = df["Weekday"].str.strip().str.title()
print("\nKategori Weekday:")
print(df["Weekday"].value_counts())

# Standardisasi nama bulan
df["Month_name"] = df["Month_name"].str.strip().str.title()
print("\nKategori Month_name:")
print(df["Month_name"].value_counts())

# Menyimpan hasil
df.to_csv(Path("data") / "Coffe_sales_bersih_2.csv", index=False)
print("\nData berhasil disimpan!")
