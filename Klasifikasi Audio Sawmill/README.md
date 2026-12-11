# Klasifikasi Audio Sawmill (Sawmill vs Non-Sawmill)

Halaman ini mendokumentasikan alur lengkap sistem **pemantauan dan klasifikasi akustik lingkungan** untuk mendeteksi suara aktivitas mesin gergaji kayu (*Sawmill*) terhadap kebisingan lingkungan normal (*Non-Sawmill*).

:::{note}
**Akses Aplikasi Demo (Server Kampus):**
Aplikasi *real-time monitoring* dan unggah file audio dijalankan terpisah pada server kampus:
- **Link Demo Web:** `[Tambahkan URL Server Kampus di sini]`
:::

---

## 1. Arsitektur Pipeline (7 Tahap Notebook)

Seluruh proses mulai dari pengumpulan data hingga pengujian model terdokumentasi secara berurutan pada menu sub-bab di sebelah kiri:

| Tahap | Notebook | Fungsi Utama |
| :---: | :--- | :--- |
| **1** | `1.crawling sound` | Mengunduh sampel audio dari daftar tautan TikTok menggunakan **TikWM API** (`download_tiktok_sound`), membersihkan nama file (`sanitize_filename`), dan mencatat log ke `log_crawling_sound.csv`. |
| **2** | `2.potong_audio` | Memotong audio panjang menjadi segmen seragam (*non-destructive slicing*) melalui `process_and_slice_audio` menggunakan `soundfile` agar durasi antar sampel konsisten. |
| **3** | `3.5.pilih 100 acak` | Melakukan *random sampling* 100 segmen audio `NON SAWMIL` secara acak agar distribusi jumlah data antar kelas seimbang (*class balance*). |
| **4** | `3.ekstraksi audio` | Mengekstrak **74 fitur akustik numerik** dari setiap file audio menggunakan `librosa` (`extract_features`) dan menyimpannya ke `hasil_ekstraksi_audio.csv`. |
| **5** | `4.klasifikasi-audio` | Melatih dan menyetel *hyperparameter* 4 algoritma (**SVM-RBF, Random Forest, XGBoost, LightGBM**) dengan pencegahan *data leakage* dan validasi silang (*Cross-Validation*). |
| **6** | `5.klasifikasi-tanpa-strategi` | Eksperimen pembanding (*baseline*) menggunakan parameter default tanpa strategi optimasi (termasuk **KNN**) untuk mengukur dampak optimasi. |
| **7** | `5.testing` | Menguji model terbaik pada data audio baru menggunakan fungsi ekstraksi dengan normalisasi **AGC (*Automatic Gain Control*)** dan prediksi per file (`predict_audio`). |

---

## 2. Bedah Ekstraksi 74 Fitur Akustik (`extract_features`)

Pada tahap ekstraksi fitur (`3.ekstraksi audio.ipynb`), setiap file audio dimuat dengan *sample rate* standar **`sr=22050` Hz** melalui `librosa.load(file_path, sr=22050)`. Untuk mengubah sinyal deret waktu (*time-series*) menjadi vektor fitur tabular, setiap fitur dihitung nilai **`mean` (rata-rata)** dan **`std` (standar deviasi)**-nya:

| Kelompok Fitur | Fungsi Librosa & Parameter | Jumlah Fitur | Makna Akustik & Peran Klasifikasi |
| :--- | :--- | :---: | :--- |
| **MFCC** | `librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)` | **40** (`20 × 2`) | Menangkap karakteristik selubung spektral (*timbre*) yang membedakan suara mekanis gergaji mesin dari suara alam/manusia. |
| **Chroma STFT** | `librosa.feature.chroma_stft(y=y, sr=sr)` | **24** (`12 × 2`) | Memetakan energi spektrum ke 12 kelas nada (*pitch class*); membantu mengenali pola harmonik/nada konstan dari putaran mesin. |
| **Spectral Centroid** | `librosa.feature.spectral_centroid(y=y, sr=sr)` | **2** (`mean, std`) | Menunjukkan "pusat massa" frekuensi spektrum (kecerahan suara); suara gergaji cenderung memiliki energi frekuensi tinggi yang khas. |
| **Spectral Bandwidth** | `librosa.feature.spectral_bandwidth(y=y, sr=sr)` | **2** (`mean, std`) | Mengukur lebar sebaran frekuensi di sekitar *centroid* untuk membedakan suara pita sempit vs kebisingan lebar. |
| **Spectral Rolloff** | `librosa.feature.spectral_rolloff(y=y, sr=sr)` | **2** (`mean, std`) | Batas frekuensi di bawah mana 85% energi spektral terkonsentrasi; sensitif terhadap komponen frekuensi tinggi mesin. |
| **Zero Crossing Rate (ZCR)** | `librosa.feature.zero_crossing_rate(y=y)` | **2** (`mean, std`) | Mengukur seberapa sering sinyal melewati titik nol; efektif membedakan suara berisik/gesekan gergaji (*percussive/noisy*) dari suara tenang. |
| **RMS Energy** | `librosa.feature.rms(y=y)` | **2** (`mean, std`) | Mengukur energi/amplitudo rata-rata (*Root Mean Square*) untuk menangkap dinamika keras-lemahnya suara. |
| **Total Fitur** | — | **74 Fitur** | Disimpan bersama label kelas ke `hasil_ekstraksi_audio.csv`. |

---

## 3. Arsitektur Deployment Real-Time (Server Kampus)

Pada sistem produksi yang berjalan di server kampus:
1. **Model Terlatih:** Menggunakan `RandomForestClassifier` (Scikit-Learn) yang disimpan dalam format `.joblib`.
2. **Sliding Window:** Audio *streaming* dari mikrofon dianalisis per jendela durasi **2,5 detik** dengan pergeseran (*hop*) setiap **0,5 detik**.
3. **Automatic Gain Control (AGC):** Normalisasi amplitudo adaptif diterapkan sebelum ekstraksi 74 fitur agar prediksi tetap stabil meskipun jarak sumber suara berubah.
4. **Pemicu Peringatan Otomatis:** Penghitung durasi memantau deteksi `Sawmill` secara kontinu; jika bertahan **≥ 10 detik**, sistem mengirimkan notifikasi peringatan otomatis ke WhatsApp melalui *Webhook*.

---

## 4. Publikasi / Paper Ilmiah (ELTIKOM)

Dokumen paper terkait penelitian klasifikasi audio sawmill ini dapat diunduh melalui tautan berikut:

- {download}`Unduh Paper ELTIKOM (Bahasa Indonesia - DOCX) <./PAPER_ELTIKOM_ID.docx>`
- {download}`Download ELTIKOM Paper (English - DOCX) <./PAPER_ELTIKOM_EN.docx>`

*(Catatan: Untuk menampilkan preview langsung di halaman web, file `.docx` di atas dapat diekspor ke `.pdf` dan disematkan menggunakan tag `<iframe>`.)*
