import streamlit as st
import pandas as pd
import plotly.express as px

# Konfigurasi Halaman
st.set_page_config(page_title="Dashboard Monitoring Nilai", layout="wide")
st.title("Sistem Monitoring Nilai Mahasiswa")
st.markdown("Dashboard interaktif untuk evaluasi akademik menggunakan Streamlit, Plotly, dan Pandas.")

# Fitur Unggah Data
st.sidebar.header("Unggah Data")
uploaded_file = st.sidebar.file_uploader("Upload file Excel/CSV data mahasiswa", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Membaca data menggunakan Pandas
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.success("Data berhasil diunggah!")
        
        # Fitur Filter Data di Sidebar
        st.sidebar.header("Filter Data")
        program_studi = st.sidebar.multiselect("Pilih Program Studi", options=df["Program Studi"].unique(), default=df["Program Studi"].unique())
        mata_kuliah = st.sidebar.multiselect("Pilih Mata Kuliah", options=df["Mata Kuliah"].unique(), default=df["Mata Kuliah"].unique())
        
        # Menerapkan filter
        df_filtered = df.query("`Program Studi` == @program_studi & `Mata Kuliah` == @mata_kuliah")
        
        # Menampilkan Informasi Statistik (Pandas)
        st.subheader("Statistik Utama")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Jumlah Mahasiswa", len(df_filtered["NIM"].unique()))
        col2.metric("Rata-rata Nilai Akhir", round(df_filtered["Nilai Akhir"].mean(), 2))
        col3.metric("Nilai Tertinggi", df_filtered["Nilai Akhir"].max())
        col4.metric("Nilai Terendah", df_filtered["Nilai Akhir"].min())
        
        st.markdown("---")
        
        # Visualisasi Data dengan Plotly
        st.subheader("Visualisasi Data Akademik")
        
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            # Grafik Distribusi Nilai
            fig_dist = px.histogram(df_filtered, x="Nilai Akhir", nbins=10, 
                                    title="Distribusi Nilai Akhir Mahasiswa",
                                    color_discrete_sequence=["#1f77b4"])
            st.plotly_chart(fig_dist, use_container_width=True)
            
        with col_chart2:
            # Grafik Perbandingan Rata-rata per Mata Kuliah
            avg_per_mk = df_filtered.groupby("Mata Kuliah")["Nilai Akhir"].mean().reset_index()
            fig_bar = px.bar(avg_per_mk, x="Mata Kuliah", y="Nilai Akhir", 
                             title="Rata-rata Nilai per Mata Kuliah",
                             color="Mata Kuliah")
            st.plotly_chart(fig_bar, use_container_width=True)
            
        # Tabel Data Mentah
        st.subheader("Detail Data Mahasiswa")
        st.dataframe(df_filtered, use_container_width=True)

    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca data: {e}")
else:
    st.info("Silakan unggah file data mahasiswa (Excel/CSV) pada panel di sebelah kiri untuk mulai menggunakan dashboard.")