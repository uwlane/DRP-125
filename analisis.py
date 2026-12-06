import pandas as pd
from pathlib import Path

# 1. Membaca data bersih
df = pd.read_csv(Path("data") / "Coffe_sales_bersih_3.csv",parse_dates=["Date"])
print("Ukuran data:", df.shape)
print(df.dtypes)

# 2. Membuat kolom turunan
tgl = df["Date"]
df["tahun"] = tgl.dt.year
df["bulan"] = tgl.dt.to_period("M").dt.to_timestamp()
df["kuartal"] = tgl.dt.quarter
print("\nKolom turunan berhasil dibuat")

# 3. Menghitung KPI
total_penjualan = df["money"].sum()
jumlah_transaksi = len(df)
rata_rata_penjualan = df["money"].mean()
jumlah_jenis_kopi = df["coffee_name"].nunique()

kpi = pd.DataFrame({"KPI": ["Total Penjualan","Jumlah Transaksi","Rata-rata Penjualan","Jumlah Jenis Kopi"],"Nilai": [total_penjualan,jumlah_transaksi,rata_rata_penjualan,jumlah_jenis_kopi]})
print("\nHASIL KPI")
print(kpi)


# 4. Grouping berdasarkan jenis kopi
per_kopi = (df.groupby("coffee_name").agg(total_penjualan=("money", "sum"),rata_rata=("money", "mean"),jumlah_transaksi=("money", "count")).sort_values("total_penjualan", ascending=False).reset_index())
print("\nPENJUALAN PER JENIS KOPI")
print(per_kopi)

# 5. Grouping berdasarkan waktu
per_waktu = (df.groupby("Time_of_Day").agg(total_penjualan=("money", "sum"),rata_rata=("money", "mean"),jumlah_transaksi=("money", "count")).sort_values("total_penjualan", ascending=False).reset_index())
print("\nPENJUALAN BERDASARKAN WAKTU")
print(per_waktu)

# 6. Analisis tren perbulan
per_bulan = (df.groupby("bulan", as_index=False).agg(total_penjualan=("money", "sum"),jumlah_transaksi=("money", "count")).sort_values("bulan"))
bulan_tertinggi = per_bulan.nlargest(1, "total_penjualan")
print("\nPENJUALAN PER BULAN")
print(per_bulan)
print("\nBULAN TERTINGGI")
print(bulan_tertinggi)

# 7. Pertumbuhan per tahun
per_tahun = (df.groupby("tahun")["money"].sum().reset_index(name="total_penjualan"))
per_tahun["pertumbuhan"] = (per_tahun["total_penjualan"].pct_change() * 100)
print("\nPERTUMBUHAN PER TAHUN")
print(per_tahun)

# 8. Top 5 jenis kopi
top_5 = per_kopi.nlargest(5, "total_penjualan")
print("\nTOP 5 JENIS KOPI")
print(top_5)

# 9. Analisis per kuartal
per_kuartal = (df.groupby(["tahun", "kuartal"], as_index=False).agg(total_penjualan=("money", "sum"),jumlah_transaksi=("money", "count")))

# 10. Pivot table
tabel_silang = pd.pivot_table(df,index="coffee_name",columns="tahun",values="money",aggfunc="sum",fill_value=0).reset_index()

# 11. Menyimpan hasil analisis
folder_hasil = Path("hasil_analisis")
folder_hasil.mkdir(exist_ok=True)

kpi.to_csv(folder_hasil / "01_kpi_utama.csv",index=False)

per_kopi.to_csv(folder_hasil / "02_penjualan_per_kopi.csv",index=False)

per_waktu.to_csv(folder_hasil / "03_penjualan_per_waktu.csv",index=False)

per_bulan.to_csv(folder_hasil / "04_penjualan_per_bulan.csv",index=False)

per_tahun.to_csv(folder_hasil / "05_pertumbuhan_per_tahun.csv",index=False)

top_5.to_csv(folder_hasil / "06_top_5_produk.csv",index=False)

per_kuartal.to_csv(folder_hasil / "07_penjualan_per_kuartal.csv",index=False)

tabel_silang.to_csv(folder_hasil / "08_tabel_silang.csv",index=False)

print("\nSemua hasil analisis berhasil disimpan!")