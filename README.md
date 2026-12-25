# Dashboard Penjualan Kopi (Streamlit)

Proyek mata kuliah **Data Raya dan Pemrograman**: mengolah data penjualan kopi
hingga tahap bersih (`Coffe_sales_bersih_3.csv`) lalu menampilkannya sebagai
dashboard interaktif satu halaman (*single-page*) menggunakan **Streamlit**,
**Pandas**, dan **Plotly**.

## Fitur Utama

- **Filter Data (Sidebar):** Menyaring data berdasarkan rentang tanggal, jenis kopi, waktu hari (`Morning`, `Afternoon`, `Night`), hari dalam pekan, dan metode pembayaran.
- **Kartu KPI Utama:** Menampilkan total penjualan, jumlah transaksi, rata-rata per transaksi, varian terlaris, varian dengan transaksi terbanyak, dan jam paling sibuk.
- **Peringkat Varian Kopi:** Diagram batang horizontal untuk total penjualan dan jumlah transaksi per varian kopi (diurutkan dari terbesar ke terkecil).
- **Analisis Waktu Hari & Jam:** Perbandingan total penjualan per waktu hari serta distribusi jumlah transaksi per jam (`hour_of_day`).
- **Pivot Table & Tren Bulanan:** Tabel *pivot* jumlah transaksi (`Varian Kopi × Hari`), tabel ringkasan dan pertumbuhan bulanan, serta grafik garis tren penjualan per bulan.
- **Heatmap & Metode Pembayaran:** *Heatmap* jumlah transaksi per varian kopi dan hari, serta ringkasan data metode pembayaran.
- **Insight Singkat & Tabel Data:** Ringkasan otomatis berdasarkan filter yang dipilih, tabel data transaksi bersih, dan tombol unduh CSV.

> **Catatan Data:** Nilai nominal pada kolom `money` mengikuti satuan asli dataset, bukan Rupiah.

## Cara Menjalankan

```bash
# 1. Aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. Pasang library yang dibutuhkan
pip install -r requirements.txt

# 3. Jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `01.hapus_duplicate.py` | `Coffe_sales_bersih_1.csv` |
| 2 | `02.standardisasi_teks.py` | `Coffe_sales_bersih_2.csv` |
| 3 | `03.standardisasi_waktu.py` | `Coffe_sales_bersih_3.csv` |

`app.py` membaca `data/Coffe_sales_bersih_3.csv`.

## Struktur folder

```text
Dashboard python/
├── .venv/                       # Virtual environment Python
├── catatan/                     # Word studi kasus (.docx)
├── data/                        # Data mentah (Coffe_sales.csv) & hasil bersih (Coffe_sales_bersih_3.csv)
├── hasil_analisis/              # Rekap output analisis CSV (01_kpi_utama.csv s.d. 08_tabel_silang.csv)
├── 01. hapus_duplikat.py        # Skrip pembersihan data duplikat
├── 02. standardisasi_tek...     # Skrip standarisasi teks
├── 03. standardisasi_wa...      # Skrip standarisasi waktu
├── analisis.py                  # Skrip analisis data
├── app.py                       # Dashboard utama Streamlit
├── cek_data.py                  # Skrip pemeriksaan data
├── README.md                    # Dokumentasi proyek
└── requirements.txt             # Daftar library Python