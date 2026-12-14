# Klasifikasi Tutupan Lahan Jawa Timur (Sentinel-2A 60m)

Aplikasi web interaktif ini dibangun menggunakan **Streamlit** untuk menyajikan implementasi model *machine learning* terbaru berbasis **11 Band Spektral Sentinel-2A** dan **25 Indeks Spektral Jurnal** dalam klasifikasi dan pemetaan tutupan lahan (*Land Use / Land Cover*) di seluruh wilayah Provinsi Jawa Timur (Resolusi 60m).

:::{note}
**Akses Aplikasi Demo:**
Aplikasi web GIS interaktif untuk peta LULC Jawa Timur, komparasi model, dan simulator prediksi 11 band dapat langsung diakses secara publik melalui:
- **Link Demo Utama:** [https://lulc3b.proyeksainsdata.my.id](https://lulc3b.proyeksainsdata.my.id)
- **Link Alternatif (Streamlit Cloud):** [https://klasifikasi-tutupan-lahan.streamlit.app/](https://klasifikasi-tutupan-lahan.streamlit.app/)
:::

---

## 1. Business Understanding

- **Latar Belakang Masalah:** Provinsi Jawa Timur memiliki dinamika penggunaan dan tutupan lahan (*Land Use / Land Cover* — LULC) yang tinggi, mencakup kawasan perkotaan/permukiman, lahan pertanian produktif, ekosistem hutan daratan, hutan mangrove pesisir, dan perairan. Pemetaan tutupan lahan secara manual di wilayah seluas Jawa Timur memakan waktu lama dan biaya survei lapangan yang besar.
- **Tujuan Bisnis:** Menyediakan sistem klasifikasi dan pemetaan tutupan lahan otomatis berbasis citra satelit resolusi 60 meter serta dashboard Web GIS interaktif yang membantu pemangku kepentingan memantau estimasi luas dan sebaran 5 kelas tutupan lahan di Jawa Timur.
- **Tujuan Teknis (*Data Science Goal*):** Membangun model *Machine Learning* (**Random Forest**) menggunakan 11 band spektral Sentinel-2A dan 25 indeks spektral berbasis literatur jurnal, serta membandingkan pendekatan ekstraksi **Centroid** vs **Full-Pixel** dengan validasi **Spatial Group Split** untuk mencegah kebocoran data spasial (*spatial data leakage*).
- **Kriteria Keberhasilan:** Model mampu memisahkan 5 kelas tutupan lahan (termasuk kelas yang secara spektral mirip seperti *Hutan Biasa* vs *Hutan Mangrove*) dengan akurasi tinggi dan menghasilkan peta tematik interaktif beserta simulator prediksi 11 band di Streamlit Cloud.

---

## 2. Data Understanding

- **Sumber Citra Satelit:** Citra multispektral **Sentinel-2A** yang diakuisisi melalui *Copernicus Data Space Ecosystem (CDSE)* menggunakan protokol **openEO** untuk periode **1–31 Agustus 2024** (musim kemarau dengan tutupan awan terendah) pada resolusi **60 meter** (total **5.894.570 piksel** daratan Jawa Timur).
- **Data Sampel Ground Truth (`data/geojson/`):** Sebanyak **270 poligon sampel digitasi** tersebar di seluruh Jawa Timur yang terbagi ke dalam 5 kelas target:
  - **Bangunan (*Built-up*):** 60 poligon (`building.geojson`)
  - **Lahan Pertanian (*Sawah*):** 60 poligon (`sawah.geojson`)
  - **Perairan (*Water Body*):** 50 poligon (`perairan.geojson`)
  - **Hutan Biasa (*Forest*):** 50 poligon (`Hutan Biasa.geojson`)
  - **Hutan Mangrove (*Mangrove*):** 50 poligon (`Mangrove.geojson`)
- **Dua Skema Ekstraksi Dataset (`data/csv/`):**
  1. **Dataset Centroid (`dataset_sampel_5kelas_jatim.csv`):** 1 titik tengah representatif per poligon (**270 sampel**).
  2. **Dataset Full-Pixel (`dataset_sampel_all_pixels_jatim.csv`):** Seluruh piksel murni di dalam 270 poligon (**52.248 piksel**).
- **Struktur Fitur (36 Fitur Numerik):** Terdiri dari **11 Band Spektral asli** (`B02, B03, B04, B05, B06, B07, B08, B8A, B09, B11, B12`) dan **25 Indeks Spektral Jurnal** (seperti `NDVI`, `EVI`, `SAVI`, `BSI`, `NDBI`, `REMI`, `MVI`, `MNDWI`, `AWEIsh`, `SMBWI`) untuk mempertajam pemisahan antar kelas.

---

## 3. Fitur Utama Dashboard Web GIS (Rev Model)

1. **Dukungan Dua Model Machine Learning (Dual-Model Switcher)**:
   - **Model 1: Centroid (`model_rf.pkl`)**: Dilatih dari titik tengah poligon representatif (202 train, 68 test centroid, akurasi 75.00%).
   - **Model 2: Full-Pixel (`model_rf_pixel.pkl`)**: Dilatih dari 52.248 piksel poligon (39.401 train, 12.847 test, akurasi piksel 97.67%).
   - Pengguna dapat beralih model kapan saja melalui tombol radio di sidebar kiri.

2. **Peta Interaktif Spasial (Overlay Google Hybrid)**:
   - **Peta Utama**: Raster LULC Jawa Timur 60m di atas *Google Hybrid (Label)* dan *Google Satellite*.
   * **Kontrol Layer per Kelas**: Filter layer Air, Mangrove, Hutan Biasa, Bangunan, dan Pertanian.
   * **Slider Transparansi Real-Time**: Mengatur tingkat opasitas raster LULC (0% s/d 100%) secara interaktif.
   * **Tabel Rekapitulasi Luas Area**: Menghitung otomatis estimasi luas tutupan lahan dalam satuan Hektar (Ha), $km^2$, dan persentase luas wilayah dari total 5.894.570 piksel.
   * **Peta Sebaran Sampel & Evaluasi**: Pilihan peta sebaran 270 poligon sampel ground truth, pembagian data split (Train 75% vs Test 25%), serta evaluasi prediksi benar vs meleset.

3. **Komparasi Head-to-Head Kedua Model**:
   - Membandingkan metodologi ekstraksi data, waktu inferensi, dan resistensi bias spasial.
   - Grafik interaktif **Top 15 Feature Importance** untuk Model Centroid dan Model Full-Pixel dari ke-36 fitur spektral.

4. **Simulator Prediksi Spektral 11 Band**:
   - Uji coba interaktif dengan menggeser nilai pantulan 11 band (`B02, B03, B04, B05, B06, B07, B08, B8A, B09, B11, B12`).
   - Perhitungan otomatis 25 indeks spektral jurnal (NDVI, BSI, NDBI, REMI, MNDWI, dll.) beserta prediksi kelas tutupan lahan dan diagram probabilitas kelas.

5. **Eksplorasi Data Sampel Ground Truth**:
   - Menjelajahi dataset 270 sampel centroid vs dataset 52.248 piksel dengan tombol unduh CSV langsung.

6. **Galeri Analisis Spektral Citra Satelit**:
   - Menampilkan visualisasi kurva tanda tangan spektral (*spectral signatures*) 5 kelas, citra komposit True Color & False Color, dan peta tematik resolusi 60 meter se-Jawa Timur.

---

## 4. Bedah Arsitektur & Fungsi Utama Kode (`app.py`)

Aplikasi Streamlit pada folder ini (`Klasifikasi tutupan lahan/app.py`) dirancang agar tetap ringan dan cepat saat dijalankan di `streamlit.io` tanpa harus memuat file raster `.tif` berukuran besar (~495 MB):

| Komponen / Fungsi di `app.py` | Peran & Cara Kerja Teknis |
| :--- | :--- |
| **Direktori Adaptif (`BASE_DIR`, `DATA_DIR`)** | Menggunakan `os.path.dirname(os.path.abspath(__file__))` agar seluruh path ke `data/csv`, `data/json`, `data/images`, dan file model `.pkl` selalu valid baik di lokal maupun di server Streamlit Cloud. |
| **`load_datasets()` (`@st.cache_data`)** | Memuat `dataset_sampel_5kelas_jatim.csv` (270 centroid) dan `dataset_sampel_all_pixels_jatim.csv` (52.248 piksel) sekali saja ke cache memori agar perpindahan tab tidak mengulang pembacaan CSV. |
| **`load_models()` (`@st.cache_resource`)** | Memuat dua model *Random Forest* (`model_rf.pkl` & `model_rf_pixel.pkl`) menggunakan `joblib.load()` sehingga pengguna dapat beralih model secara instan melalui *Dual-Model Switcher* di sidebar. |
| **Tab 1 — Peta Interaktif Leaflet (`peta_*.html`)** | Merender 5 file HTML peta Folium yang sudah di-*precompute* (`peta_lulc_interactive_centroid.html`, `peta_lulc_interactive_pixel.html`, `peta_sampel_jatim.html`, `peta_split_data_jatim.html`, `peta_evaluasi_klasifikasi_jatim.html`) sekaligus menyuntikkan nilai slider transparansi secara *real-time* dan membaca rekapitulasi luas wilayah dari `data/json/lulc_stats.json`. |
| **Tab 3 — Simulator Prediksi 11 Band** | Menerima input 11 nilai pantulan band Sentinel-2A (`B02`–`B12`), menghitung otomatis **25 indeks spektral jurnal** (NDVI, EVI, SAVI, BSI, NDBI, REMI, MVI, MNDWI, dll.) menjadi tepat **36 fitur (`FEATURE_COLS`)**, lalu memanggil `model.predict()` dan `model.predict_proba()` untuk menampilkan kelas prediksi beserta diagram probabilitasnya. |
| **Tab 4 & 5 — Eksplorasi & Galeri Spektral** | Menyajikan tabel dataset dengan tombol unduh CSV serta menampilkan visualisasi prarender dari `data/images/` (`spectral_signatures_60m.png`, `peta_lulc_jatim_60m.png`, `feature_importance_centroid.png`, `visualisasi_full_jatim_60m.png`). |

Untuk menjalankan secara lokal di komputer, gunakan perintah terminal:
```bash
streamlit run "Klasifikasi tutupan lahan/app.py"
```
Local URL: `http://localhost:8501`
