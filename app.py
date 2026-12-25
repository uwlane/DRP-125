# ==========================================================
# DASHBOARD PENJUALAN KOPI INTERAKTIF DENGAN STREAMLIT
# cara menjalankan: streamlit run app.py
# ==========================================================

# ---------- 1. IMPORT LIBRARY ----------
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st


# ---------- 2. PENGATURAN HALAMAN ----------
# harus menjadi perintah streamlit PERTAMA di dalam skrip
st.set_page_config(page_title="Dashboard Penjualan Kopi", page_icon="☕", layout="wide")

WARNA_KOPI = {
    "Americano": "#6F4E37", "Americano With Milk": "#A47148", "Cappuccino": "#C08A5B",
    "Cocoa": "#8B5E3C", "Cortado": "#D4A373", "Espresso": "#3E2723",
    "Hot Chocolate": "#B5654D", "Latte": "#D6B98C",
}
WARNA_WAKTU = {"Morning": "#E9B44C", "Afternoon": "#D98C5F", "Night": "#40566F"}
URUTAN_HARI = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
URUTAN_WAKTU = ["Morning", "Afternoon", "Night"]


def fmt_angka(nilai, desimal=2):
    return f"{nilai:,.{desimal}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_persen(nilai):
    return "—" if pd.isna(nilai) else f"{nilai:+.1f}%".replace(".", ",")


def rapikan(fig, height=380):
    fig.update_layout(
        separators=",.", height=height, margin=dict(l=10, r=10, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#3E3028"}, legend_title_text="", hoverlabel=dict(font_size=13),
    )
    return fig


# ---------- 3. MEMBACA DATA ----------
@st.cache_data
def load_data():
    nama_file = "Coffe_sales_bersih_3.csv"
    kandidat = [
        Path(__file__).resolve().parent / "data" / nama_file,
        Path(__file__).resolve().parent / nama_file,
        Path("data") / nama_file,
        Path(nama_file),
    ]
    path = next((p for p in kandidat if p.exists()), None)
    if path is None:
        return pd.DataFrame()

    df = pd.read_csv(path, parse_dates=["Date"])
    df["money"] = pd.to_numeric(df["money"], errors="coerce")
    df["hour_of_day"] = pd.to_numeric(df["hour_of_day"], errors="coerce")
    df = df.dropna(subset=["Date", "money", "hour_of_day", "coffee_name", "Time_of_Day", "Weekday", "cash_type"]).copy()
    df["bulan"] = df["Date"].dt.to_period("M").dt.to_timestamp()
    df["nama_bulan"] = df["bulan"].dt.strftime("%Y-%m")
    df["Weekday"] = pd.Categorical(df["Weekday"], categories=URUTAN_HARI, ordered=True)
    return df


df = load_data()
if df.empty:
    st.error("File `Coffe_sales_bersih_3.csv` tidak ditemukan di folder proyek atau folder `data`.")
    st.stop()


# ---------- 4. SIDEBAR: FILTER ----------
st.sidebar.header("🔎 Filter Data")
tgl_min, tgl_max = df["Date"].min().date(), df["Date"].max().date()
rentang = st.sidebar.date_input("Rentang tanggal", value=(tgl_min, tgl_max), min_value=tgl_min, max_value=tgl_max)
if isinstance(rentang, (list, tuple)) and len(rentang) == 2:
    tgl_awal, tgl_akhir = rentang
else:
    st.sidebar.info("Pilih juga tanggal akhir.")
    tgl_awal, tgl_akhir = tgl_min, tgl_max

if tgl_awal > tgl_akhir:
    st.sidebar.error("Tanggal awal tidak boleh melebihi tanggal akhir.")
    st.stop()

pilih_kopi = st.sidebar.multiselect("Jenis kopi", sorted(df["coffee_name"].unique()), default=sorted(df["coffee_name"].unique()))
opsi_waktu = [w for w in URUTAN_WAKTU if w in df["Time_of_Day"].unique()]
pilih_waktu = st.sidebar.multiselect("Waktu hari", opsi_waktu, default=opsi_waktu)
opsi_hari = [h for h in URUTAN_HARI if h in df["Weekday"].astype(str).unique()]
pilih_hari = st.sidebar.multiselect("Hari dalam pekan", opsi_hari, default=opsi_hari)
pilih_bayar = st.sidebar.multiselect("Metode pembayaran", sorted(df["cash_type"].unique()), default=sorted(df["cash_type"].unique()))
st.sidebar.caption("Sumber: Coffe_sales_bersih_3.csv")

data = df[
    (df["Date"].dt.date >= tgl_awal) & (df["Date"].dt.date <= tgl_akhir)
    & (df["coffee_name"].isin(pilih_kopi)) & (df["Time_of_Day"].isin(pilih_waktu))
    & (df["Weekday"].astype(str).isin(pilih_hari)) & (df["cash_type"].isin(pilih_bayar))
].copy()

if data.empty:
    st.warning("Tidak ada data untuk kombinasi filter ini. Silakan ubah filter di sidebar.")
    st.stop()


# ---------- 5. JUDUL & KPI ----------
st.title("☕ Dashboard Penjualan Kopi")
st.caption(
    f"Periode {tgl_awal:%d-%m-%Y} s.d. {tgl_akhir:%d-%m-%Y} · "
    f"{fmt_angka(len(data), 0)} dari {fmt_angka(len(df), 0)} transaksi ditampilkan · "
    "Nilai nominal mengikuti satuan asli dataset (bukan Rupiah)."
)

per_kopi = (
    data.groupby("coffee_name", as_index=False)
    .agg(total_penjualan=("money", "sum"), jumlah_transaksi=("money", "count"), rata_rata=("money", "mean"))
    .sort_values("total_penjualan", ascending=False)
)
per_jam = data.groupby("hour_of_day", as_index=False).agg(jumlah_transaksi=("money", "count"), total_penjualan=("money", "sum")).sort_values("hour_of_day")

k1, k2, k3 = st.columns([1, 1.8, 1])
k1.metric("Total Penjualan", fmt_angka(data["money"].sum()))
k2.metric("Jumlah Transaksi", fmt_angka(len(data), 0))
k3.metric("Rata-rata / Transaksi", fmt_angka(data["money"].mean()))

k4, k5, k6 = st.columns([1, 1.8, 1])
k4.metric("Penjualan nominal terbesar", per_kopi.iloc[0]["coffee_name"])
k5.metric("Transaksi Terbanyak", per_kopi.sort_values("jumlah_transaksi", ascending=False).iloc[0]["coffee_name"])
k6.metric("Jam Paling Sibuk", f"{int(per_jam.loc[per_jam['jumlah_transaksi'].idxmax(), 'hour_of_day']):02d}:00")

st.divider()


# ---------- 6. PERINGKAT VARIAN KOPI ----------
st.subheader("Peringkat Varian Kopi")
kiri, kanan = st.columns(2)

urutan_jual_desc = per_kopi.sort_values("total_penjualan", ascending=False)["coffee_name"].tolist()
urutan_trx_desc = per_kopi.sort_values("jumlah_transaksi", ascending=False)["coffee_name"].tolist()

with kiri:
    st.markdown("**Total Penjualan per Varian Kopi**")
    fig_jual = px.bar(
        per_kopi.sort_values("total_penjualan", ascending=False),
        x="total_penjualan", y="coffee_name", orientation="h",
        text="total_penjualan", color="coffee_name", color_discrete_map=WARNA_KOPI,
        labels={"total_penjualan": "Total Penjualan (Unit Dataset)", "coffee_name": ""},
    )
    fig_jual.update_traces(texttemplate="%{text:,.2f}", textposition="outside", cliponaxis=False)
    fig_jual.update_layout(showlegend=False, yaxis=dict(categoryorder="array", categoryarray=urutan_jual_desc[::-1]))
    st.plotly_chart(rapikan(fig_jual, height=420), use_container_width=True)

with kanan:
    st.markdown("**Jumlah Transaksi per Varian Kopi**")
    fig_trx = px.bar(
        per_kopi.sort_values("jumlah_transaksi", ascending=False),
        x="jumlah_transaksi", y="coffee_name", orientation="h",
        text="jumlah_transaksi", color="coffee_name", color_discrete_map=WARNA_KOPI,
        labels={"jumlah_transaksi": "Jumlah Transaksi", "coffee_name": ""},
    )
    fig_trx.update_traces(textposition="outside", cliponaxis=False)
    fig_trx.update_layout(showlegend=False, yaxis=dict(categoryorder="array", categoryarray=urutan_trx_desc[::-1]))
    st.plotly_chart(rapikan(fig_trx, height=420), use_container_width=True)


# ---------- 7. ANALISIS WAKTU HARI & JAM ----------
st.subheader("Analisis Waktu Hari & Jam")
kiri, kanan = st.columns(2)

per_waktu = (
    data.groupby("Time_of_Day", as_index=False)
    .agg(total_penjualan=("money", "sum"), jumlah_transaksi=("money", "count"))
)
per_waktu["Time_of_Day"] = pd.Categorical(per_waktu["Time_of_Day"], categories=URUTAN_WAKTU, ordered=True)
per_waktu = per_waktu.sort_values("Time_of_Day")

with kiri:
    fig_waktu = px.bar(
        per_waktu, x="Time_of_Day", y="total_penjualan", text="total_penjualan",
        color="Time_of_Day", color_discrete_map=WARNA_WAKTU,
        title="Total Penjualan per Waktu Hari",
        labels={"Time_of_Day": "Waktu Hari", "total_penjualan": "Total Penjualan (Unit Dataset)"},
    )
    fig_waktu.update_traces(texttemplate="%{text:,.2f}", textposition="outside", cliponaxis=False)
    fig_waktu.update_layout(showlegend=False)
    st.plotly_chart(rapikan(fig_waktu, height=370), use_container_width=True)

with kanan:
    fig_jam = px.bar(
        per_jam, x="hour_of_day", y="jumlah_transaksi", text="jumlah_transaksi",
        title="Jumlah Transaksi per Jam (hour_of_day)",
        labels={"hour_of_day": "Jam", "jumlah_transaksi": "Jumlah Transaksi"},
    )
    fig_jam.update_traces(
        textposition="outside", cliponaxis=False,
        marker=dict(color=per_jam["jumlah_transaksi"], colorscale="Tealgrn", showscale=False),
    )
    fig_jam.update_layout(xaxis=dict(dtick=1))
    st.plotly_chart(rapikan(fig_jam, height=370), use_container_width=True)


# ---------- 8. PIVOT TABLE & TREN BULANAN ----------
st.subheader("Pivot Table & Tren Bulanan")
per_bulan = (
    data.groupby(["bulan", "nama_bulan"], as_index=False)
    .agg(jumlah_transaksi=("money", "count"), total_penjualan=("money", "sum"), rata_rata=("money", "mean"))
    .sort_values("bulan")
)
per_bulan["pertumbuhan_%"] = per_bulan["total_penjualan"].pct_change() * 100

kiri, kanan = st.columns(2)
pivot_hari = pd.pivot_table(
    data, index="coffee_name", columns="Weekday", values="money",
    aggfunc="count", fill_value=0, observed=False,
).reindex(columns=[h for h in URUTAN_HARI if h in data["Weekday"].astype(str).unique()], fill_value=0)
pivot_hari.index.name = "Varian Kopi"

with kiri:
    st.markdown("**Pivot Table: Jumlah Transaksi (Varian Kopi × Hari)**")
    st.dataframe(pivot_hari, use_container_width=True)

with kanan:
    st.markdown("**Ringkasan & Pertumbuhan Bulanan**")
    st.dataframe(
        per_bulan[["nama_bulan", "jumlah_transaksi", "total_penjualan", "rata_rata", "pertumbuhan_%"]],
        hide_index=True, use_container_width=True,
        column_config={
            "nama_bulan": "Bulan",
            "jumlah_transaksi": st.column_config.NumberColumn("Transaksi", format="%d"),
            "total_penjualan": st.column_config.NumberColumn("Total Penjualan", format="localized"),
            "rata_rata": st.column_config.NumberColumn("Rata-rata", format="%.2f"),
            "pertumbuhan_%": st.column_config.NumberColumn("Pertumbuhan (%)", format="%.1f%%"),
        },
    )

fig_bulan = px.line(
    per_bulan, x="nama_bulan", y="total_penjualan", markers=True, text="total_penjualan",
    title="Tren Total Penjualan per Bulan",
    labels={"nama_bulan": "Bulan", "total_penjualan": "Total Penjualan (Unit Dataset)"},
)
fig_bulan.update_traces(
    texttemplate="%{text:,.0f}", textposition="top center",
    line=dict(color="#A47148", width=3), marker=dict(color="#D6A15D", size=8),
)
st.plotly_chart(rapikan(fig_bulan, height=380), use_container_width=True)

if len(per_bulan) >= 2:
    b_akhir, b_sblm = per_bulan.iloc[-1], per_bulan.iloc[-2]
    m1, m2, m3 = st.columns(3)
    m1.metric("Penjualan Bulan Terakhir", fmt_angka(b_akhir["total_penjualan"]), delta=fmt_persen(b_akhir["pertumbuhan_%"]))
    m2.metric("Penjualan Bulan Sebelumnya", fmt_angka(b_sblm["total_penjualan"]))
    m3.metric("Transaksi Bulan Terakhir", fmt_angka(b_akhir["jumlah_transaksi"], 0))


# ---------- 9. HEATMAP TRANSAKSI ----------
st.subheader("Heatmap Jumlah Transaksi: Varian Kopi × Hari")
fig_heat = px.imshow(
    pivot_hari, text_auto=True, aspect="auto",
    color_continuous_scale=[[0, "#F5EBDD"], [0.35, "#D6B98C"], [0.7, "#9C6644"], [1, "#3E2723"]],
    labels={"x": "Hari", "y": "Varian Kopi", "color": "Transaksi"},
)
st.plotly_chart(rapikan(fig_heat, height=430), use_container_width=True)

# ---------- 10. METODE PEMBAYARAN ----------
st.subheader("Analisis Metode Pembayaran")
per_bayar = data.groupby("cash_type", as_index=False).agg(jumlah_transaksi=("money", "count"), total_penjualan=("money", "sum"))
if per_bayar["cash_type"].nunique() <= 1:
    st.info(f"Dataset hanya mencatat metode pembayaran '{per_bayar.iloc[0]['cash_type']}', sehingga perbandingan antar-metode belum tersedia.")
    st.dataframe(per_bayar, use_container_width=True, hide_index=True)
else:
    kiri, kanan = st.columns(2)
    with kiri:
        fig_bayar_trx = px.pie(
            per_bayar, names="cash_type", values="jumlah_transaksi", hole=0.55,
            title="Proporsi Transaksi berdasarkan Metode Pembayaran",
        )
        st.plotly_chart(rapikan(fig_bayar_trx, height=360), use_container_width=True)
    with kanan:
        fig_bayar = px.bar(
            per_bayar, x="cash_type", y="total_penjualan", text="total_penjualan",
            title="Total Penjualan per Metode Pembayaran",
            labels={"cash_type": "Metode Pembayaran", "total_penjualan": "Total Penjualan"},
        )
        fig_bayar.update_traces(texttemplate="%{text:,.2f}", textposition="outside", cliponaxis=False, marker_color="#A47148")
        st.plotly_chart(rapikan(fig_bayar, height=360), use_container_width=True)

# ---------- 11. INSIGHT OTOMATIS & DATA ----------
st.subheader("💡 Insight Singkat")

kopi_jual_top = per_kopi.iloc[0]
kopi_trx_top = per_kopi.sort_values("jumlah_transaksi", ascending=False).iloc[0]

rekap_waktu = data.groupby("Time_of_Day", observed=False).agg(
    total=("money", "sum"), trx=("money", "count")
)
waktu_top_nama = rekap_waktu["total"].idxmax()
waktu_top = rekap_waktu.loc[waktu_top_nama]

rekap_hari = data.groupby("Weekday", observed=False).agg(
    total=("money", "sum"), trx=("money", "count")
)
hari_top_nama = rekap_hari["total"].idxmax()
hari_top = rekap_hari.loc[hari_top_nama]

rekap_bulan = per_bulan.set_index("nama_bulan")
bulan_top_nama = rekap_bulan["total_penjualan"].idxmax()
bulan_top = rekap_bulan.loc[bulan_top_nama]

jam_top_row = per_jam.loc[per_jam["jumlah_transaksi"].idxmax()]
jam_top_str = f"{int(jam_top_row['hour_of_day']):02d}:00"

st.markdown(
    f"""
- Varian penjualan terbesar: **{kopi_jual_top['coffee_name']}** ({fmt_angka(kopi_jual_top['total_penjualan'])} · {fmt_angka(kopi_jual_top['jumlah_transaksi'], 0)} transaksi)
- Varian transaksi terbanyak: **{kopi_trx_top['coffee_name']}** ({fmt_angka(kopi_trx_top['jumlah_transaksi'], 0)} transaksi · total {fmt_angka(kopi_trx_top['total_penjualan'])})
- Waktu hari penjualan terbesar: **{waktu_top_nama}** ({fmt_angka(waktu_top['total'])})
- Hari penjualan terbesar: **{hari_top_nama}** ({fmt_angka(hari_top['total'])})
- Bulan penjualan tertinggi: **{bulan_top_nama}** ({fmt_angka(bulan_top['total_penjualan'])})
- Jam transaksi terbanyak: **{jam_top_str}** ({fmt_angka(jam_top_row['jumlah_transaksi'], 0)} transaksi)
"""
)

with st.expander("📋 Lihat & Unduh Data Transaksi Bersih"):
    kolom_tampil = ["Date", "Time", "hour_of_day", "Time_of_Day", "Weekday", "coffee_name", "cash_type", "money"]
    tabel = data[kolom_tampil].sort_values(["Date", "Time"], ascending=[False, False]).copy()
    tabel["Date"] = tabel["Date"].dt.strftime("%d-%m-%Y")
    st.dataframe(tabel, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Unduh Data Transaksi (CSV)",
        data=data.to_csv(index=False).encode("utf-8-sig"),
        file_name="data_transaksi_terfilter.csv",
        mime="text/csv",
    )