# Revisi Ujian Tengah Semester (REV UTS) - Proyek Sains Data

## Pemetaan & Klasifikasi Tutupan Lahan Se-Jawa Timur Berbasis 11 Band Sentinel-2A & 25 Indeks Spektral Jurnal

Selamat datang di modul dokumentasi **Revisi Ujian Tengah Semester (REV UTS) Mata Kuliah Proyek Sains Data (Semester 5)**. Modul revisi ini merupakan penyempurnaan komprehensif dari proyek sebelumnya, dengan mengintegrasikan **11 Band Spektral Sentinel-2A** dan **25 Indeks Spektral Ilmiah** yang diadopsi langsung dari berbagai jurnal internasional bereputasi (MDPI, Springer, Elsevier).

---

### Ringkasan Eksekutif Proyek Revisi (REV UTS)

| Parameter | Spesifikasi Proyek REV UTS |
| :--- | :--- |
| **Wilayah Pengamatan** | **Seluruh Provinsi Jawa Timur** (111.19° BT s.d. 114.46° BT, -6.65° LS s.d. -8.60° LS) |
| **Sensor Satelit** | **Sentinel-2A L2A** (Bottom-of-Atmosphere Surface Reflectance) |
| **Penyedia Layanan Cloud** | **Copernicus Data Space Ecosystem (CDSE)** via openEO Python API |
| **Resolusi Spasial** | **60 Meter** (Resampling di awal untuk efisiensi komputasi cloud $36\times$ lipat) |
| **Jumlah Kelas Target** | **5 Kelas Tutupan Lahan**: Bangunan (Built-up), Pertanian (Sawah), Perairan (Water Body), Hutan Biasa, Hutan Mangrove |
| **Total Sampel Digitasi** | **270 Poligon Sampel Ground Truth** Se-Jawa Timur |
| **Saluran Citra (Bands)** | **11 Band Lengkap**: `B02, B03, B04, B05, B06, B07, B08, B8A, B09, B11, B12` |
| **Total Fitur Spektral** | **36 Fitur** (11 Band + 25 Indeks Spektral Ilmiah Jurnal) |
| **Indeks Berdasarkan Jurnal** | • *Hutan*: `GNDVI, SAVI, NDII, EVI, NDRE1, NDRE2, CI` (Isbaex et al., 2024)<br>• *Pertanian*: `BSI, NDVI, SAVI, GCI, CI_soil, RI, NDBI, GLI` (Abida et al., 2022)<br>• *Bangunan*: `NDBI, NBAI, NBI, UI, BAEI` (Kebede et al., 2022)<br>• *Mangrove*: `REMI, MVI, CMRI, MI, NDMI` (Anggraeni & Setiawan, 2025)<br>• *Perairan*: `SMBWI, MNDWI, AWEIsh, NDWI` (Su et al., 2024) |
| **Algoritma Machine Learning** | **Dual Random Forest Classifier** (Centroid Model & Full-Pixel Model) |
| **Akurasi Model 1 (Centroid)** | **75.00%** (Dievaluasi pada 68 sampel titik centroid poligon uji) |
| **Akurasi Model 2 (Full-Pixel)** | **97.67%** (Dievaluasi pada 12.847 piksel poligon uji independen) |

---

### Struktur Dokumen & Modul REV UTS

Halaman dokumentasi REV UTS ini terbagi ke dalam sub-modul berikut:

1. **[Penjelasan Referensi Index](Penjelasan%20Referensi%20index.md)**: Kajian ilmiah mengenai alasan pemilihan band, landasan teoritis, dan rumus matematika dari 25 indeks spektral untuk 5 kelas tutupan lahan berdasarkan jurnal acuan.
2. **[Notebook Komputasi & Ekstraksi Fitur (60m)](ambil_data_jatim_60m.ipynb)**: Kode sumber lengkap proses crawling cloud openEO, ekstraksi spektral raster, pelatihan model Random Forest, hingga pembuatan peta interaktif LULC Jawa Timur.
3. **[Aplikasi Model Streamlit (APP MODEL)](APP%20MODEL.md)**: Dokumentasi aplikasi web interaktif GIS Streamlit untuk eksplorasi peta, simulasi prediksi 11 band, dan komparasi model machine learning (Akses Langsung: [rev-uts-klasifikasi-jawa-timur.streamlit.app](https://rev-uts-klasifikasi-jawa-timur.streamlit.app/)).
