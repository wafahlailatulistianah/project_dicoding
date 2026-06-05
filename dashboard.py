import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import os

# ======================
# CONFIG PAGE
# ======================

st.set_page_config(
    page_title="Bike Sharing Dashboard",
    page_icon="🚲",
    layout="wide"
)

st.title("🚲 Bike Sharing Dashboard")
st.markdown("Analisis Penyewaan Sepeda Tahun 2011–2012")

# ======================
# LOAD DATA
# ======================

path = os.path.join(os.path.dirname(__file__), "main_data1.csv")
df = pd.read_csv(path)

df['dteday'] = pd.to_datetime(df['dteday'])

# ======================
# SIDEBAR
# ======================

st.sidebar.header("Filter Data")

start_date = st.sidebar.date_input(
    "Tanggal Awal",
    df["dteday"].min()
)

end_date = st.sidebar.date_input(
    "Tanggal Akhir",
    df["dteday"].max()
)

main_df = df[
    (df["dteday"] >= pd.to_datetime(start_date))
    &
    (df["dteday"] <= pd.to_datetime(end_date))
]

# ======================
# KPI
# ======================

total_rental = int(main_df["cnt"].sum())
avg_rental = int(main_df["cnt"].mean())
max_rental = int(main_df["cnt"].max())

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Penyewaan",
    f"{total_rental:,}"
)

col2.metric(
    "Rata-rata Penyewaan",
    f"{avg_rental:,}"
)

col3.metric(
    "Penyewaan Tertinggi",
    f"{max_rental:,}"
)

st.markdown("---")

# ======================
# KONDISI CUACA
# ======================

st.subheader("Rata-rata Penyewaan Berdasarkan Kondisi Cuaca")

weather_analysis = (
    main_df.groupby("weathersit")["cnt"]
    .mean()
    .reset_index()
)

weather_labels = {
    1: "Cerah",
    2: "Berawan",
    3: "Hujan Ringan"
}

weather_analysis["Cuaca"] = weather_analysis[
    "weathersit"
].map(weather_labels)

fig, ax = plt.subplots(figsize=(8, 5))

sns.barplot(
    data=weather_analysis,
    x="Cuaca",
    y="cnt",
    ax=ax
)

ax.set_title(
    "Rata-rata Penyewaan Berdasarkan Kondisi Cuaca"
)

ax.set_xlabel("Kondisi Cuaca")
ax.set_ylabel("Rata-rata Penyewaan")

st.pyplot(fig)

st.write(
    """
    Kondisi cuaca cerah menghasilkan rata-rata
    penyewaan sepeda tertinggi dibandingkan
    kondisi cuaca lainnya.
    """
)

st.markdown("---")

# ======================
# MUSIM
# ======================

st.subheader("Rata-rata Penyewaan Berdasarkan Musim")

season_analysis = (
    main_df.groupby("season")["cnt"]
    .mean()
    .reset_index()
)

season_labels = {
    1: "Spring",
    2: "Summer",
    3: "Fall",
    4: "Winter"
}

season_analysis["Musim"] = season_analysis[
    "season"
].map(season_labels)

fig2, ax2 = plt.subplots(figsize=(8, 5))

sns.barplot(
    data=season_analysis,
    x="Musim",
    y="cnt",
    ax=ax2
)

ax2.set_title(
    "Rata-rata Penyewaan Berdasarkan Musim"
)

ax2.set_xlabel("Musim")
ax2.set_ylabel("Rata-rata Penyewaan")

st.pyplot(fig2)

st.write(
    """
    Musim Fall memiliki rata-rata penyewaan
    sepeda tertinggi dibandingkan musim lainnya.
    """
)

st.markdown("---")

# ======================
# ANALISIS LANJUTAN
# ======================

st.subheader("Distribusi Tingkat Penyewaan")

main_df["rental_category"] = pd.cut(
    main_df["cnt"],
    bins=[0, 3000, 6000, main_df["cnt"].max()],
    labels=["Rendah", "Sedang", "Tinggi"]
)

fig3, ax3 = plt.subplots(figsize=(8, 5))

sns.countplot(
    data=main_df,
    x="rental_category",
    order=["Rendah", "Sedang", "Tinggi"],
    ax=ax3
)

ax3.set_title(
    "Distribusi Tingkat Penyewaan Sepeda"
)

ax3.set_xlabel("Kategori Penyewaan")
ax3.set_ylabel("Jumlah Hari")

st.pyplot(fig3)

st.write(
    """
    Penyewaan sepeda dikelompokkan menjadi
    kategori Rendah, Sedang, dan Tinggi
    berdasarkan jumlah penyewaan harian.
    """
)

st.markdown("---")

# ======================
# PREVIEW DATASET
# ======================

st.subheader("Preview Dataset")

st.dataframe(main_df.head())

# ======================
# FOOTER
# ======================

st.caption(
    "Bike Sharing Dataset Analysis | Dicoding Data Analytics Project"
)
