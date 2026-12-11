import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import json
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Klasifikasi Tutupan Lahan Jawa Timur (60m 11-Band) | Sentinel-2A",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #4B5563;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background-color: #F8FAFC;
        border-radius: 10px;
        padding: 15px;
        border-left: 5px solid #2563EB;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 48px;
        white-space: pre-wrap;
        border-radius: 6px 6px 0 0;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Direktori Adaptif Terpusat
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CSV_DIR = os.path.join(DATA_DIR, "csv")
JSON_DIR = os.path.join(DATA_DIR, "json")
IMAGES_DIR = os.path.join(DATA_DIR, "images")

FEATURE_COLS = [
    "B02", "B03", "B04", "B05", "B06", "B07", "B08", "B8A", "B09", "B11", "B12",
    "NDVI", "GNDVI", "EVI", "SAVI", "NDRE1", "NDRE2", "CI_Veg", "NDII",
    "BSI", "GCI", "CI_Soil", "RI",
    "NDBI", "NBAI", "NBI", "UI", "BAEI",
    "REMI", "MVI", "CMRI", "NDMI",
    "MNDWI", "NDWI", "AWEIsh", "SMBWI"
]

COLOR_MAP = {
    "Bangunan (Built-up)": "#E6194B",
    "Hutan Biasa": "#2E7D32",
    "Hutan Mangrove": "#004D40",
    "Lahan Pertanian (Sawah)": "#FFE119",
    "Perairan (Water Body)": "#000075"
}

@st.cache_data
def load_datasets():
    csv_centroid = os.path.join(CSV_DIR, "dataset_sampel_5kelas_jatim.csv")
    csv_pixel = os.path.join(CSV_DIR, "dataset_sampel_all_pixels_jatim.csv")
    df_cent = pd.read_csv(csv_centroid) if os.path.exists(csv_centroid) else None
    df_pix = pd.read_csv(csv_pixel) if os.path.exists(csv_pixel) else None
    return df_cent, df_pix

@st.cache_resource
def load_models():
    from sklearn.ensemble import RandomForestClassifier

    p1 = os.path.join(BASE_DIR, "model_rf.pkl")
    p2 = os.path.join(BASE_DIR, "model_rf_pixel.pkl")
    df_cent, df_pix = load_datasets()

    def _load_or_fit(path, df, n_estimators):
        if os.path.exists(path):
            try:
                return joblib.load(path)
            except Exception:
                pass
        if df is not None and "kelas_nama" in df.columns:
            valid = df.dropna(subset=FEATURE_COLS + ["kelas_nama"])
            clf = RandomForestClassifier(
                n_estimators=n_estimators, random_state=42, n_jobs=-1
            )
            clf.fit(valid[FEATURE_COLS], valid["kelas_nama"])
            return clf
        return None

    m_cent = _load_or_fit(p1, df_cent, 200)
    m_pix = _load_or_fit(p2, df_pix, 150)
    return m_cent, m_pix

df_centroid, df_all_pixels = load_datasets()
model_centroid, model_pixel = load_models()

# Sidebar
st.sidebar.image("https://img.icons8.com/color/96/satellite.png", width=70)
st.sidebar.title("🛰️ Panel Kontrol LULC Rev")
st.sidebar.caption("Jawa Timur (Resolusi 60m Sentinel-2A 11-Band)")

pilihan_model = st.sidebar.radio(
    "🧠 Pilih Model Machine Learning:",
    ["Model 1: Centroid (270 Sampel Poligon)", "Model 2: Full-Pixel (52.248 Piksel)"],
    index=1,
    help="Pilih model yang akan digunakan untuk simulasi prediksi dan evaluasi."
)

use_pixel_model = "Full-Pixel" in pilihan_model
active_model = model_pixel if use_pixel_model and model_pixel is not None else model_centroid

st.sidebar.markdown("---")
model_aktif_str = "Model 2 (Full-Pixel)" if use_pixel_model else "Model 1 (Centroid)"
st.sidebar.markdown(f"""
**Status Model Aktif:**
- **Versi**: `{model_aktif_str}`
- **Band Spektral**: 11 Band (`B02 - B12`)
- **Total Fitur**: 36 Fitur (11 Band + 25 Indeks Jurnal)
- **Algoritma**: Random Forest Classifier
- **Resolusi Spasial**: 60 meter / piksel
- **Wilayah**: 38 Kab/Kota Jawa Timur
""")

# Header Aplikasi
st.markdown('<div class="main-header">Sistem Cerdas Klasifikasi Tutupan Lahan Jawa Timur</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Monitoring Dinamika LULC Regional Citra Satelit Sentinel-2A (11 Band) & Dual Model Random Forest (Sesuai Referensi Jurnal)</div>', unsafe_allow_html=True)

# Metric Summary Cards
col_m1, col_m2, col_m3, col_m4 = st.columns(4)
with col_m1:
    st.metric("Akurasi Model Centroid", "75.00%", "Test Set 68 Poligon")
with col_m2:
    st.metric("Akurasi Model Full-Pixel", "97.67%", "Test Set 12.847 Piksel")
with col_m3:
    st.metric("Jumlah Band Sentinel-2", "11 Band", "B02-B12 (Resolusi 60m)")
with col_m4:
    st.metric("Total Fitur Spektral", "36 Fitur", "11 Band + 25 Indeks Jurnal")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🗺️ Peta Interaktif & Visualisasi", 
    "⚖️ Komparasi Dua Model (Centroid vs Pixel)", 
    "🧪 Simulator Prediksi Spektral (11 Band)", 
    "📊 Eksplorasi Dataset Sampel",
    "📈 Analisis Tanda Tangan Spektral & Visual Citra"
])

# ----------------- TAB 1: PETA INTERAKTIF -----------------
with tab1:
    st.subheader("Eksplorasi Peta Interaktif Spasial Jawa Timur (Resolusi 60m)")
    
    col_sel1, col_sel2 = st.columns([1.6, 1])
    with col_sel1:
        pilihan_peta = st.selectbox(
            "Pilih Lapisan Peta Tematik:",
            [
                "Peta Utama: Peta Interaktif Raster LULC (Overlay Google Hybrid)",
                "Peta 1: Sebaran 270 Poligon Sampel Digitasi Ground Truth",
                "Peta 2: Pembagian Data Spasial (Training 75% vs Testing 25%)",
                "Peta 3: Hasil Evaluasi Klasifikasi (Prediksi Benar vs Prediksi Meleset)"
            ],
            index=0
        )
    with col_sel2:
        st.markdown(f"**Model Aktif Terpilih:** `{model_aktif_str}`")
        st.caption("Pilihan model dapat diubah melalui menu sidebar di sebelah kiri.")

    if "Peta Utama" in pilihan_peta:
        stats_file = os.path.join(JSON_DIR, "lulc_stats.json")
        stats_dict = None
        if os.path.exists(stats_file):
            with open(stats_file, "r", encoding="utf-8") as f:
                stats_dict = json.load(f)
                
        active_key = "pixel" if use_pixel_model else "centroid"
        current_stats = stats_dict.get(active_key) if stats_dict else None
        
        st.markdown("---")
        slider_col1, slider_col2 = st.columns([1.2, 1.8])
        with slider_col1:
            transparansi = st.slider(
                "Transparansi Lapisan Raster LULC:",
                min_value=0,
                max_value=100,
                value=90,
                step=5,
                help="Atur tingkat opasitas transparansi raster LULC di atas citra satelit."
            )
        with slider_col2:
            st.markdown(f"""
            <div style="padding-top: 15px; font-size: 13px;">
                <b>Tingkat Transparansi Aktif:</b> <span style="color: #ea580c; font-weight: bold;">{transparansi}% Opasitas ({100-transparansi}% Transparan)</span><br>
                <small style="color: #64748b;">💡 <i>Anda juga dapat menggeser slider transparansi interaktif langsung di dalam jendela peta Leaflet secara real-time.</i></small>
            </div>
            """, unsafe_allow_html=True)
            
        target_map_file = "peta_lulc_interactive_pixel.html" if use_pixel_model else "peta_lulc_interactive_centroid.html"
        map_path = os.path.join(BASE_DIR, target_map_file)
        
        if os.path.exists(map_path):
            with open(map_path, 'r', encoding='utf-8') as f:
                html_map = f.read()
                
            html_map = html_map.replace('value="90"', f'value="{transparansi}"')
            html_map = html_map.replace('changeRasterOpacity(90)', f'changeRasterOpacity({transparansi})')
            st.components.v1.html(html_map, height=620, scrolling=True)
        else:
            st.warning(f"Berkas peta {target_map_file} sedang dipersiapkan...")
            
        if current_stats:
            with st.expander("📊 Lihat Tabel Rekapitulasi Luas Tutupan Lahan Full Jawa Timur (Data Raster)", expanded=True):
                rekap_data = []
                for k, v in current_stats.items():
                    rekap_data.append({
                        "Kelas Tutupan Lahan": v["display"],
                        "Jumlah Piksel Raster": f"{v['count']:,}",
                        "Estimasi Luas (Hektar)": f"{v['ha']:,.1f} Ha",
                        "Estimasi Luas (km²)": f"{v.get('km2', v.get('ha', 0) / 100):,.2f} km²",
                        "Persentase Luas (%)": f"{v['pct']:.2f}%"
                    })
                rekap_df = pd.DataFrame(rekap_data)
                st.dataframe(rekap_df, use_container_width=True)
                st.caption(f"Rekapitulasi dihitung dari total 5.894.570 piksel daratan Jawa Timur menggunakan {model_aktif_str}.")

    else:
        file_map = {
            "Peta 1: Sebaran 270 Poligon Sampel Digitasi Ground Truth": "peta_sampel_jatim.html",
            "Peta 2: Pembagian Data Spasial (Training 75% vs Testing 25%)": "peta_split_data_jatim.html",
            "Peta 3: Hasil Evaluasi Klasifikasi (Prediksi Benar vs Prediksi Meleset)": "peta_evaluasi_klasifikasi_jatim.html"
        }
        map_filename = file_map.get(pilihan_peta, "peta_sampel_jatim.html")
        map_path = os.path.join(BASE_DIR, map_filename)
        
        if os.path.exists(map_path):
            with open(map_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            st.components.v1.html(html_content, height=600, scrolling=True)
        else:
            st.warning(f"Berkas {map_filename} belum ditemukan di direktori.")

# ----------------- TAB 2: KOMPARASI DUA MODEL -----------------
with tab2:
    st.subheader("Perbandingan Head-to-Head: Model Centroid vs Model Full-Pixel (36 Fitur)")
    
    st.markdown("""
    Untuk menjawab tantangan representasi data spasial, proyek revisi ini mengekstrak dan melatih **dua model Machine Learning independen** berbasis **11 Band Sentinel-2A** dan **25 Indeks Spektral Jurnal**:
    1. **Model Centroid (`model_rf.pkl`)**: 1 sampel per poligon (mengambil titik centroid, total 270 sampel).
    2. **Model Full-Pixel (`model_rf_pixel.pkl`)**: Seluruh piksel di dalam poligon dengan pemisahan poligon spasial independen (*Spatial Group Split*).
    """)
    
    df_komparasi = pd.DataFrame({
        "Parameter Komparasi": [
            "Metode Ekstraksi Data",
            "Jumlah Band Input",
            "Jumlah Indeks Spektral Jurnal",
            "Total Fitur Spektral",
            "Total Sampel Latih (Training)",
            "Total Sampel Uji (Testing)",
            "Akurasi Model pada Test Set",
            "Waktu Ekstraksi Citra",
            "Resistensi Bias Luas Poligon",
            "Representasi Spektral",
            "Tujuan Penggunaan Utama"
        ],
        "Model 1: Centroid (model_rf.pkl)": [
            "1 Titik Centroid per Poligon",
            "11 Band (B02-B12)",
            "25 Indeks Jurnal",
            "36 Fitur",
            "202 Sampel Centroid (75%)",
            "68 Sampel Centroid (25%)",
            "75.00% (Test Set)",
            "< 1 Detik",
            "Sangat Tinggi (1 poligon = 1 sampel)",
            "Mewakili inti homogen poligon",
            "Klasifikasi cepat & benchmark baseline"
        ],
        "Model 2: Full-Pixel (model_rf_pixel.pkl)": [
            "Seluruh Piksel dalam Poligon (rasterio.mask)",
            "11 Band (B02-B12)",
            "25 Indeks Jurnal",
            "36 Fitur",
            "39.401 Piksel (202 Poligon Latih)",
            "12.847 Piksel (68 Poligon Uji)",
            "97.67% (Test Set)",
            "~2.5 Detik",
            "Rentan jika luas poligon timpang",
            "Merekam variasi mikro & mixed pixels",
            "Pemetaan tutupan lahan raster detail"
        ]
    })
    
    st.table(df_komparasi)
    
    st.markdown("---")
    st.subheader("Analisis 15 Fitur Paling Berpengaruh (Feature Importance)")
    
    col_fi1, col_fi2 = st.columns(2)
    with col_fi1:
        st.markdown("**Feature Importance: Model Centroid (Top 15)**")
        if model_centroid is not None:
            fn = model_centroid.feature_names_in_ if hasattr(model_centroid, "feature_names_in_") else FEATURE_COLS
            imp_c = pd.Series(model_centroid.feature_importances_, index=fn).sort_values(ascending=True).tail(15)
            fig_c, ax_c = plt.subplots(figsize=(6, 5))
            imp_c.plot(kind='barh', ax=ax_c, color='#2563EB')
            ax_c.set_xlabel('Relative Importance')
            st.pyplot(fig_c)
    with col_fi2:
        st.markdown("**Feature Importance: Model Full-Pixel (Top 15)**")
        if model_pixel is not None:
            fn_p = model_pixel.feature_names_in_ if hasattr(model_pixel, "feature_names_in_") else FEATURE_COLS
            imp_p = pd.Series(model_pixel.feature_importances_, index=fn_p).sort_values(ascending=True).tail(15)
            fig_p, ax_p = plt.subplots(figsize=(6, 5))
            imp_p.plot(kind='barh', ax=ax_p, color='#059669')
            ax_p.set_xlabel('Relative Importance')
            st.pyplot(fig_p)

# ----------------- TAB 3: UJI PREDIKSI INTERAKTIF -----------------
with tab3:
    st.subheader("Simulator Prediksi Spektral LULC (11 Band & 25 Indeks)")
    st.info(f"Model Klasifikasi Aktif: **{pilihan_model}**")
    
    st.markdown("##### 1. Atur Nilai Pantulan Spektral 11 Band Sentinel-2A (Reflektansi x10.000):")
    col_in1, col_in2, col_in3 = st.columns(3)
    with col_in1:
        st.caption("🔵 Visible Bands (10m)")
        val_b2 = st.slider("Band 2 (Blue - 490 nm)", 0, 5000, 750, step=10)
        val_b3 = st.slider("Band 3 (Green - 560 nm)", 0, 5000, 920, step=10)
        val_b4 = st.slider("Band 4 (Red - 665 nm)", 0, 5000, 680, step=10)
    with col_in2:
        st.caption("🔴 Red Edge & NIR (20m/10m)")
        val_b5 = st.slider("Band 5 (Red Edge 1 - 705 nm)", 0, 5000, 1200, step=10)
        val_b6 = st.slider("Band 6 (Red Edge 2 - 740 nm)", 0, 6000, 2400, step=10)
        val_b7 = st.slider("Band 7 (Red Edge 3 - 783 nm)", 0, 6000, 2900, step=10)
        val_b8 = st.slider("Band 8 (NIR Broad - 842 nm)", 0, 6000, 3100, step=10)
    with col_in3:
        st.caption("🟣 Narrow NIR & SWIR (20m/60m)")
        val_b8a = st.slider("Band 8A (Narrow NIR - 865 nm)", 0, 6000, 3250, step=10)
        val_b9  = st.slider("Band 9 (Water Vapour - 945 nm)", 0, 5000, 1100, step=10)
        val_b11 = st.slider("Band 11 (SWIR 1 - 1610 nm)", 0, 5000, 1400, step=10)
        val_b12 = st.slider("Band 12 (SWIR 2 - 2190 nm)", 0, 5000, 900, step=10)
        
    # Perhitungan Otomatis 25 Indeks Spektral Jurnal
    eps = 1e-6
    # 1. Forest Indices (Isbaex et al., 2024)
    c_ndvi = (val_b8 - val_b4) / (val_b8 + val_b4 + eps)
    c_gndvi = (val_b8 - val_b3) / (val_b8 + val_b3 + eps)
    c_evi = 2.5 * (val_b8 - val_b4) / (val_b8 + 6.0 * val_b4 - 7.5 * val_b2 + 1.0 + eps)
    c_savi = 1.5 * (val_b8 - val_b4) / (val_b8 + val_b4 + 0.5 + eps)
    c_ndre1 = (val_b8a - val_b5) / (val_b8a + val_b5 + eps)
    c_ndre2 = (val_b8a - val_b7) / (val_b8a + val_b7 + eps)
    c_ci_veg = val_b6 / (val_b5 + eps)
    c_ndii = (val_b8 - val_b11) / (val_b8 + val_b11 + eps)

    # 2. Pertanian & Tanah (Abida et al., 2022)
    c_bsi = ((val_b11 + val_b4) - (val_b8 + val_b2)) / ((val_b11 + val_b4) + (val_b8 + val_b2) + eps)
    c_gci = (val_b8 / (val_b3 + eps)) - 1.0
    c_ci_soil = (val_b4 - val_b3) / (val_b4 + val_b3 + eps)
    c_ri = (val_b4 ** 2) / ((val_b3 ** 2) + eps)

    # 3. Lahan Terbangun (Kebede et al., 2022)
    c_ndbi = (val_b11 - val_b8) / (val_b11 + val_b8 + eps)
    c_nbai = (val_b12 - val_b11) / (val_b12 + val_b11 + eps)
    c_nbi = (val_b4 * val_b11) / (val_b8 + eps)
    c_ui = (val_b12 - val_b8) / (val_b12 + val_b8 + eps)
    c_baei = (val_b4 + 0.3) / (val_b3 + val_b11 + eps)

    # 4. Mangrove Pesisir (Anggraeni & Setiawan, 2025)
    c_remi = (val_b5 - val_b4) / (val_b11 - val_b3 + eps)
    c_mvi = (val_b8 - val_b3) / (val_b11 - val_b3 + eps)
    c_ndwi = (val_b3 - val_b8) / (val_b3 + val_b8 + eps)
    c_cmri = c_ndvi - c_ndwi
    c_ndmi = (val_b12 - val_b3) / (val_b12 + val_b3 + eps)

    # 5. Tubuh Air (Su et al., 2024)
    c_mndwi = (val_b3 - val_b11) / (val_b3 + val_b11 + eps)
    c_aweish = val_b2 + 2.5 * val_b3 - 1.5 * (val_b8 + val_b11) - 0.25 * val_b12
    c_smbwi = val_b2 + 2.5 * val_b3 - 2.0 * (val_b8 + val_b8a + val_b9) - val_b11 - val_b12

    st.markdown("##### 2. Indeks Spektral Terhitung Otomatis (Sesuai Referensi Jurnal):")
    idx_col1, idx_col2, idx_col3, idx_col4, idx_col5 = st.columns(5)
    idx_col1.metric("NDVI (Hutan)", f"{c_ndvi:.4f}")
    idx_col2.metric("BSI (Lahan Terbuka)", f"{c_bsi:.4f}")
    idx_col3.metric("NDBI (Bangunan)", f"{c_ndbi:.4f}")
    idx_col4.metric("REMI (Mangrove)", f"{c_remi:.4f}")
    idx_col5.metric("MNDWI (Perairan)", f"{c_mndwi:.4f}")

    sample_input = {
        "B02": val_b2, "B03": val_b3, "B04": val_b4, "B05": val_b5, "B06": val_b6, "B07": val_b7,
        "B08": val_b8, "B8A": val_b8a, "B09": val_b9, "B11": val_b11, "B12": val_b12,
        "NDVI": c_ndvi, "GNDVI": c_gndvi, "EVI": c_evi, "SAVI": c_savi,
        "NDRE1": c_ndre1, "NDRE2": c_ndre2, "CI_Veg": c_ci_veg, "NDII": c_ndii,
        "BSI": c_bsi, "GCI": c_gci, "CI_Soil": c_ci_soil, "RI": c_ri,
        "NDBI": c_ndbi, "NBAI": c_nbai, "NBI": c_nbi, "UI": c_ui, "BAEI": c_baei,
        "REMI": c_remi, "MVI": c_mvi, "CMRI": c_cmri, "NDMI": c_ndmi,
        "MNDWI": c_mndwi, "NDWI": c_ndwi, "AWEIsh": c_aweish, "SMBWI": c_smbwi
    }
    
    if active_model is not None:
        model_feats = active_model.feature_names_in_ if hasattr(active_model, "feature_names_in_") else FEATURE_COLS
        input_df = pd.DataFrame([{col: sample_input.get(col, 0.0) for col in model_feats}])
        pred_label = active_model.predict(input_df)[0]
        pred_proba = active_model.predict_proba(input_df)[0]
        classes = active_model.classes_
        
        st.markdown("---")
        res_col1, res_col2 = st.columns([1, 2])
        with res_col1:
            st.success(f"### Hasil Prediksi: {pred_label}")
            color_hex = COLOR_MAP.get(pred_label, "#888")
            st.markdown(f"Warna Representatif: <span style='display:inline-block;width:22px;height:22px;background-color:{color_hex};vertical-align:middle;border-radius:4px;'></span>", unsafe_allow_html=True)
            st.markdown(f"**Keyakinan Model:** `{np.max(pred_proba)*100:.2f}%`")
        with res_col2:
            st.markdown("**Distribusi Probabilitas Tiap Kelas Tutupan Lahan:**")
            prob_df = pd.DataFrame({'Kelas': classes, 'Probabilitas (%)': pred_proba * 100}).sort_values('Probabilitas (%)', ascending=False)
            st.bar_chart(prob_df.set_index('Kelas'))

# ----------------- TAB 4: EKSPLORASI DATASET -----------------
with tab4:
    st.subheader("Eksplorasi Data Ground Truth Tutupan Lahan (Rev Model/data/csv)")
    subtab_a, subtab_b = st.tabs(["Dataset Centroid (270 Sampel)", "Dataset Full-Pixel (52.248 Piksel)"])
    
    with subtab_a:
        if df_centroid is not None:
            st.dataframe(df_centroid.head(100), use_container_width=True)
            st.caption(f"Total baris: {len(df_centroid)} sampel centroid | Jumlah Kolom: {df_centroid.shape[1]}")
            st.download_button(
                "⬇️ Unduh Dataset Centroid CSV",
                df_centroid.to_csv(index=False).encode('utf-8'),
                "dataset_sampel_5kelas_jatim.csv",
                "text/csv"
            )
        else:
            st.warning("File CSV Centroid belum ditemukan di Rev Model/data/csv/")
            
    with subtab_b:
        if df_all_pixels is not None:
            st.dataframe(df_all_pixels.head(100), use_container_width=True)
            st.caption(f"Total baris: {len(df_all_pixels):,} piksel dari 270 poligon | Jumlah Kolom: {df_all_pixels.shape[1]}")
            st.download_button(
                "⬇️ Unduh Dataset Full-Pixel CSV",
                df_all_pixels.to_csv(index=False).encode('utf-8'),
                "dataset_sampel_all_pixels_jatim.csv",
                "text/csv"
            )
        else:
            st.warning("File CSV Full-Pixel belum ditemukan di Rev Model/data/csv/")

# ----------------- TAB 5: ANALISIS SPEKTRAL & CITRA DARI NOTEBOOK -----------------
with tab5:
    st.subheader("Galeri Visualisasi & Analisis Spektral Citra Satelit (Dari Notebook)")
    st.caption("Hasil analisis visual, kurva spektral, dan peta tematik yang diekstrak langsung dari proses komputasi notebook.")
    
    img_sig = os.path.join(IMAGES_DIR, "spectral_signatures_60m.png")
    img_vis = os.path.join(IMAGES_DIR, "visualisasi_full_jatim_60m.png")
    img_lulc = os.path.join(IMAGES_DIR, "peta_lulc_jatim_60m.png")
    
    col_g1, col_g2 = st.columns(2)
    with col_g1:
        if os.path.exists(img_sig):
            st.markdown("##### 1. Kurva Tanda Tangan Spektral (*Spectral Signatures*) 5 Kelas:")
            st.image(img_sig, use_column_width=True, caption="Pola pantulan spektral 11 band untuk 5 kelas tutupan lahan.")
    with col_g2:
        if os.path.exists(img_lulc):
            st.markdown("##### 2. Peta Tematik Hasil Klasifikasi (LULC Map Jatim):")
            st.image(img_lulc, use_column_width=True, caption="Peta tematik tutupan lahan hasil klasifikasi raster 60m.")
            
    if os.path.exists(img_vis):
        st.markdown("##### 3. Citra Komposit Sentinel-2A True Color & False Color Se-Jawa Timur:")
        st.image(img_vis, use_column_width=True, caption="Komposit True Color (B04-B03-B02) dan False Color Infrared (B08-B04-B03).")
