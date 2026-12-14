# Klasifikasi Sepatu Rapi Atau Tidak (`RAPI` vs `BERANTAKAN`)

Halaman ini mendokumentasikan arsitektur model, strategi pelatihan *Deep Learning*, serta integrasi sistem **klasifikasi kerapian sepatu** berbasis **CNN Transfer Learning (MobileNetV2)** dan perangkat **ESP32-CAM ShoeSense**.

:::{note}
**Akses Aplikasi Demo:**
Aplikasi web Flask untuk uji kamera langsung, QR Code kamera HP, dan integrasi ESP32-CAM dapat diakses melalui:
- **Link Demo Utama:** [https://citra3b.proyeksainsdata.my.id](https://citra3b.proyeksainsdata.my.id)
- **Link Alternatif:** [https://lokonenk.pythonanywhere.com/](https://lokonenk.pythonanywhere.com/)
:::

---

## 1. Business Understanding

- **Latar Belakang Masalah:** Penataan alas kaki atau sepatu di ruang publik, masjid, laboratorium kampus, maupun area masuk rumah sering kali tidak rapi dan berserakan. Pengawasan manual untuk mengingatkan pengunjung agar merapikan sepatu tidak efisien dilakukan secara terus-menerus.
- **Tujuan Bisnis:** Menyediakan sistem deteksi kerapian sepatu otomatis berbasis kamera (webcam, kamera HP, maupun perangkat IoT **ESP32-CAM**) yang mampu memberi peringatan suara ramah (*anti-spam*) dan indikator LED secara otomatis saat susunan sepatu terdeteksi berantakan.
- **Tujuan Teknis (*Data Science Goal*):** Membangun model klasifikasi citra biner (`RAPI` vs `BERANTAKAN`) berbasis *Convolutional Neural Network* ringan (**MobileNetV2 Transfer Learning**) yang tetap akurat pada dataset berukuran terbatas dan cepat saat dijalankan pada aplikasi web Flask.
- **Kriteria Keberhasilan:** Akurasi evaluasi pada *Test Set* melampaui **90%** serta mekanisme stabilisasi peringatan (deteksi berantakan kontinu 3 detik + jeda *cooldown* 30 detik) berjalan andal tanpa memicu notifikasi berulang yang mengganggu.

---

## 2. Data Understanding

Dataset berjumlah **207 gambar sepatu** yang dikumpulkan langsung dari berbagai sudut dan kondisi pencahayaan (termasuk foto smartphone berformat `.jpg`, `.jpeg`, dan `.heic`):

| Kelas | Label Numerik | Jumlah Gambar | Proporsi |
| :--- | :---: | :---: | :---: |
| `BERANTAKAN` | `0` | 110 | 53,1% |
| `RAPI` | `1` | 97 | 46,9% |
| **Total** | — | **207** | **100%** |

### Karakteristik & Tantangan Data (`train_mobilenetv2.ipynb`)
1. **Variasi Format & Orientasi EXIF:** Foto yang diambil dari berbagai perangkat HP (termasuk iPhone berformat `.heic`) sering membawa metadata rotasi EXIF. Penanganan dilakukan menggunakan `pillow-heif` dan `ImageOps.exif_transpose(img).convert("RGB")` sebelum di-resize ke **`224 × 224`**.
2. **Ukuran Dataset Terbatas & Sedikit Tidak Seimbang:** Jumlah sampel 207 gambar (110 vs 97) berisiko menyebabkan *overfitting* jika melatih CNN dari nol. Masalah ini diatasi dengan *Transfer Learning* **MobileNetV2**, *Data Augmentation* tertanam, penggunaan `class_weight` seimbang, serta pembagian **Stratified Split (`70% Train / 15% Validation / 15% Test`, `SEED = 42`)**.
3. **Efisiensi Pembacaan Data:** Menggunakan pipeline `tf.data.Dataset` dengan `tf.data.AUTOTUNE` untuk *prefetch* batch gambar secara efisien selama pelatihan.

---

## 3. Bedah Arsitektur Model & Augmentasi

Seluruh *preprocessing* input dan augmentasi ditanam langsung sebagai layer di dalam model Keras, sehingga model yang diekspor (`model_mobilenetv2_sepatu.keras`) siap menerima gambar RGB mentah `[0, 255]` saat inferensi.

| Komponen / Layer | Fungsi & Parameter | Alasan Teknis |
| :--- | :--- | :--- |
| **Data Augmentation** | `RandomFlip("horizontal")`, `RandomRotation`, `RandomZoom`, `RandomContrast` | Memperbanyak variasi sudut & pencahayaan secara *on-the-fly* saat training untuk mencegah *overfitting* pada dataset berukuran 207 gambar. |
| **Rescaling** | `layers.Rescaling(1/127.5, offset=-1.0)` | Mengubah rentang nilai piksel `[0, 255]` menjadi `[-1.0, 1.0]` sesuai standar input *pretrained* MobileNetV2 ImageNet. |
| **Backbone** | `MobileNetV2(weights="imagenet", include_top=False)` | Ekstraktor fitur ringan (*depthwise separable convolutions*) yang sudah terlatih pada jutaan gambar ImageNet. |
| **Pooling & Regularisasi** | `GlobalAveragePooling2D()` → `Dropout(0.3)` | Mereduksi *feature map* spasial menjadi vektor fitur 1D dan menonaktifkan 30% neuron secara acak saat training untuk mengurangi *overfitting*. |
| **Output Layer** | `Dense(1, activation="sigmoid")` | Menghasilkan probabilitas kontinu `[0, 1]` untuk klasifikasi biner (`0 = BERANTAKAN`, `1 = RAPI`). |

---

## 4. Strategi Training 2 Tahap & Hasil Evaluasi

Pelatihan dilakukan menggunakan `binary_crossentropy` dengan `class_weight` seimbang (mengkompensasi selisih jumlah 110 vs 97 gambar) dalam dua tahap:

1. **Tahap 1 — *Feature Extraction* (`lr = 1e-3`):**
   - Seluruh layer `MobileNetV2` dibekukan (`base_model.trainable = False`).
   - Hanya *classifier head* (`Dense`) yang dilatih agar bobot acak awal tidak merusak fitur bawaan ImageNet.
2. **Tahap 2 — *Fine-Tuning* (`lr = 1e-5`):**
   - Membuka **30 layer teratas** (`fine_tune_at = len(base_model.layers) - 30`) dengan *learning rate* jauh lebih kecil agar fitur tingkat tinggi beradaptasi khusus ke pola sepatu.
   - Layer **`BatchNormalization` tetap dibekukan** agar statistik *mean/variance* bawaan tidak rusak pada ukuran batch/dataset yang kecil.

### Hasil Evaluasi pada Test Set
- **Test Accuracy:** **93,75%**
- **Test Loss:** **0,1829**

---

## 5. Integrasi Sistem Produksi & IoT

Pada aplikasi Flask yang di-deploy, model terlatih dihubungkan dengan fitur *real-time* dan perangkat IoT (`bahan praktek psd/shoe_sense_esp32s3.ino`):

- **Kamera Live & QR Code HP:** Mendukung akses kamera laptop maupun ponsel (melalui HTTPS).
- **Integrasi ESP32-CAM ShoeSense:** Backend mencari perangkat melalui UDP port `4210`, `192.168.4.1`, atau mDNS `shoesense-cam.local`, lalu mengambil gambar dari endpoint `/capture`.
- **Kontrol LED & Peringatan Suara Anti-Spam:**
  - Jika probabilitas `BERANTAKAN` mencapai ambang batas (default **70%**, dapat diatur 50%–95%) secara stabil selama **3 detik**, sistem memutar peringatan suara **"Perbaiki sepatunya" 3×** dengan masa jeda (*cooldown*) **30 detik**, serta menyalakan LED ESP32 melalui `/led?state=on`.
  - Saat sepatu kembali rapi, status langsung di-reset dan LED dimatikan (`/led?state=off`).
