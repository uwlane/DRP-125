import pandas as pd
from pathlib import Path

# Membaca data mentah
df = pd.read_csv(Path("data") / "Coffe_sales.csv")

# Melihat jumlah baris dan kolom dalam data serta 5 baris pertama
print("1. UKURAN & RINGKASAN DATA")
print("Ukuran data (baris, kolom):", df.shape)

print("\n5 Data Teratas:")
print(df.head())


print("\n2. INFORMASI DATASET & CEK DATA DUPLIKAT")
# Mengecek informasi tipe data dan jumlah baris non-null tiap kolom
print("Informasi Dataset:")
df.info()

# Menghitung jumlah nilai yang kosong (missing value)
print("\nJumlah Data Kosong (Missing Value):")
print(df.isna().sum())

# Mengecek jumlah baris yang duplikat secara keseluruhan
print("\nJumlah Baris Duplikat:", df.duplicated().sum())


print("\n3. CEK KONDISI DATA TEKS & KATEGORI")
# Melihat sampel kolom coffee_name sebelum cleaning
print("Sampel Nama Kopi:")
print(df["coffee_name"].head())

# Mengecek distribusi nama kopi
print("\nDistribusi Nama Kopi:")
print(df["coffee_name"].value_counts(dropna=False))

# Melihat sampel kolom Time sebelum cleaning
print("\nSampel Kolom Time:")
print(df["Time"].head())

# Mengecek isi kategori teks lainnya
cat_cols = ["cash_type", "Time_of_Day", "Weekday", "Month_name"]

for col in cat_cols:
    print(f"\nDistribusi kategori untuk kolom: {col}")
    print(df[col].value_counts(dropna=False))


print("\n4. CEK KOLOM ANGKA (JAM & HARGA)")
# Melihat ringkasan statistik deskriptif
print(df[["hour_of_day", "money"]].describe())

# Mengecek batas jam transaksi terkecil dan terbesar
print("\nJam terkecil:", df["hour_of_day"].min(),
      "| Jam terbesar:", df["hour_of_day"].max())

# Mengecek jam transaksi di luar rentang 0-23
invalid_hours = (
    (df["hour_of_day"] < 0) |
    (df["hour_of_day"] > 23)
).sum()

print("Jumlah jam di luar rentang 0-23:", invalid_hours)

# Mengecek harga yang bernilai 0 atau negatif
invalid_money = (df["money"] <= 0).sum()

print("Jumlah transaksi dengan harga <= 0:", invalid_money)

# Menampilkan 5 transaksi dengan harga termurah
print("\n5 Transaksi Termurah:")
print(df.sort_values(by="money").head())

# Menampilkan 5 transaksi dengan harga termahal
print("\n5 Transaksi Termahal:")
print(df.sort_values(by="money", ascending=False).head())


print("\n5. CEK KONSISTENSI WAKTU & HARI")
# Memeriksa kesesuaian jam transaksi dengan kategori waktu
print("\nKesesuaian hour_of_day dengan Time_of_Day:")
print(pd.crosstab(df["hour_of_day"], df["Time_of_Day"]))

# Memeriksa kesesuaian urutan hari dengan nama hari
print("\nKesesuaian Weekdaysort dengan Weekday:")
print(pd.crosstab(df["Weekdaysort"], df["Weekday"]))

# Memeriksa kesesuaian urutan bulan dengan nama bulan
print("\nKesesuaian Monthsort dengan Month_name:")
print(pd.crosstab(df["Monthsort"], df["Month_name"]))

# Pengecekan Selesai
print("\n--- SEMUA PENGECEKAN KESEHATAN DATA SELESAI ---")