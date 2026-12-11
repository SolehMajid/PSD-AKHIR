# Analisis & Penjelasan Referensi Indeks Spektral (Sentinel-2)

Dokumen ini menyajikan hasil penelaahan mendalam terhadap literatur dan jurnal ilmiah rujukan yang terdapat pada direktori `UTS/Rev Model/referensi index`. Analisis mencakup latar belakang ilmiah, karakteristik spektral, alasan pemilihan indeks, saluran (*band*) sensor satelit **Sentinel-2** yang digunakan, serta formulasi matematis untuk setiap kelas tutupan lahan:
1. **Hutan (*Forest*)**
2. **Lahan Pertanian (*Agriculture / Farm Land*)**
3. **Kawasan Terbangun / Permukiman (*Built-Up Areas*)**
4. **Hutan Mangrove (*Mangrove Forest*)**
5. **Badan Air / Perairan (*Water Body*)**

---

## 1. Hutan (*Forest*)

### 1.1. Literatur Referensi
* **Judul Artikel:** *Mapping of Forest Species Using Sentinel-2A Images in the Alentejo and Algarve Regions, Portugal*
* **Penulis:** Crismeire Isbaex, Ana Margarida Coelho, Ana Cristina Gonçalves, dan Adélia M. O. Sousa
* **Jurnal & Tahun:** *Land* (MDPI), 2024, Vol. 13, Art. 2184. DOI: `10.3390/land13122184`
* **File:** `referensi index/Forest/land-13-02184.pdf`

### 1.2. Mengapa Menggunakan Indeks Ini pada Hutan?
* **Mengatasi Kejenuhan (*Saturation Effect*) Kanopi Lebat:** Pada kanopi hutan yang lebat dan memiliki biomassa tinggi, indeks vegetasi konvensional seperti NDVI sering mengalami kejenuhan (*asymptotic saturation*) karena klorofil menyerap pita merah (*Red*) secara maksimal. Penggunaan pita *Red-Edge* (B5, B6, B7) dan *Narrow NIR* (B8A) pada Sentinel-2 menyerap cahaya lebih sedikit namun sangat responsif terhadap fluktuasi kandungan klorofil dan nitrogen daun, sehingga variasi kerapatan kanopi tetap terdeteksi.
* **Membedakan Spesies Pohon dan Lapisan Bawah (*Understory*):** Lingkungan hutan sering kali memiliki kemiripan spektral antar-spesies pohon (misal *Eucalyptus spp.* vs *Pinus spp.* vs *Quercus spp.*) serta gangguan pantulan dari vegetasi bawah (*shrub* atau rumput kering). Indeks seperti **SAVI** mengoreksi pantulan latar belakang tanah (*soil background*), sementara **NDII** memanfaatkan saluran SWIR untuk mengukur kadar air daun dan struktur tajuk bagian dalam.

### 1.3. Tabel Indeks Spektral untuk Hutan

| No | Nama Indeks | Singkatan | Rumus Indeks | Saluran Sentinel-2 & Panjang Gelombang | Fungsi & Rasional Ilmiah |
|:---|:---|:---:|:---|:---|:---|
| 1 | **Green Normalized Difference Vegetation Index** | **GNDVI** | $\frac{B8 - B3}{B8 + B3}$ | • **B8** (NIR, 842 nm)<br>• **B3** (Green, 560 nm) | Mengukur aktivitas fotosintesis kanopi pohon. Saluran Green lebih sensitif terhadap konsentrasi klorofil variatif dibanding saluran Red, membantu pemisahan antar-spesies kanopi. |
| 2 | **Soil-Adjusted Vegetation Index** | **SAVI** | $1.5 \times \frac{B8 - B4}{B8 + B4 + 0.5}$ | • **B8** (NIR, 842 nm)<br>• **B4** (Red, 665 nm) | Mengeliminasi noise pantulan tanah terbuka di bawah kanopi hutan renggang (*understory/sparse canopy*), menjaga kestabilan sinyal vegetasi pohon. |
| 3 | **Normalized Difference Infrared Index** | **NDII** | $\frac{B8 - B11}{B8 + B11}$ | • **B8** (NIR, 842 nm)<br>• **B11** (SWIR1, 1610 nm) | Mengukur kelembapan kanopi (*canopy water content*). Kandungan air dalam sel daun menyerap gelombang SWIR, sangat efektif membedakan hutan basah/pepohonan rimbun dari semak kering. |
| 4 | **Enhanced Vegetation Index** | **EVI** | $2.5 \times \frac{B8 - B4}{B8 + 6B4 - 7.5B2 + 1}$ | • **B8** (NIR, 842 nm)<br>• **B4** (Red, 665 nm)<br>• **B2** (Blue, 490 nm) | Memiliki sensitivitas tinggi terhadap variasi biomassa hutan tanpa mengalami saturasi kanopi serta mengoreksi hamburan aerosol atmosfer via saluran Blue. |
| 5 | **Normalized Difference Red Edge Index 1** | **NDRE 1** | $\frac{B8A - B5}{B8A + B5}$ | • **B8A** (Narrow NIR, 865 nm)<br>• **B5** (Red Edge 1, 705 nm) | Memanfaatkan transisi terjal reflektansi daun (*red-edge slope*). Sangat akurat dalam mendeteksi gradasi kandungan klorofil dan membedakan jenis vegetasi berdaun jarum vs berdaun lebar. |
| 6 | **Normalized Difference Red Edge Index 2** | **NDRE 2** | $\frac{B8A - B7}{B8A + B7}$ | • **B8A** (Narrow NIR, 865 nm)<br>• **B7** (Red Edge 3, 783 nm) | Menggunakan bagian spektrum red-edge yang lebih dalam untuk estimasi struktur seluler tajuk pohon yang padat dan stratifikasi kanopi. |
| 7 | **Red-Edge Chlorophyll Index** | **CI** | $\frac{B6}{B5}$ | • **B6** (Red Edge 2, 740 nm)<br>• **B5** (Red Edge 1, 705 nm) | Rasio tajam penyerapan klorofil murni, memisahkan biomassa aktif dari dedaunan kering atau ranting kayu kanopi. |

*(Catatan: Paper ini juga memanfaatkan fitur tekstur GLCM: Mean, Variance, Correlation yang dihitung dari 3 Principal Components/PCA citra Sentinel-2 untuk membedakan tekstur tajuk pohon).*

---

## 2. Lahan Pertanian (*Agriculture / Farm Land*)

### 2.1. Literatur Referensi
* **Judul Artikel:** *Sentinel-2 Data for Land Use Mapping: Comparing Different Supervised Classifications in Semi-Arid Areas*
* **Penulis:** Khaoula Abida, Mohamed Barbouchi, Karim Boudabbous, Walid Toukabri, Khaled Saad, Houcine Bousnina, dan Taoufik Sahli Chahed
* **Jurnal & Tahun:** *Agriculture* (MDPI), 2022, Vol. 12, Art. 1429. DOI: `10.3390/agriculture12091429`
* **File:** `referensi index/Pertanian/1.land use.pdf`

### 2.2. Mengapa Menggunakan Indeks Ini pada Lahan Pertanian?
* **Dinamika Fenologis Lahan Garapan:** Karakteristik lahan pertanian sangat bervariasi mengikuti kalender tanam (lahan terbuka siap bajak $\rightarrow$ pembibitan basah $\rightarrow$ vegetasi hijau lebat $\rightarrow$ menguning panen $\rightarrow$ bera/kering). Oleh karena itu, indeks pertanian tidak hanya mengukur kehijauan, tetapi juga sifat tanah dan mineral.
* **Pembedaan Tanah Kosong (*Bare Soil*) vs Bangunan:** Sawah yang belum ditanami atau lahan bera memiliki pantulan tanah terbuka yang kerap tertukar dengan permukiman. Indeks **BSI (*Bare Soil Index*)** terbukti memiliki kontribusi korelasi tertinggi (>25% dalam model Random Forest) untuk memisahkan tanah pertanian terbuka dari permukiman pedesaan.
* **Koreksi Efek Tanah pada Vegetasi Jarang:** Pada fase awal pertumbuhan tanaman pangan (*field crops*), latar belakang tanah mendominasi piksel, sehingga faktor koreksi tanah $L$ pada **SAVI** krusial untuk mencegah galat estimasi biomassa tanaman.

### 2.3. Tabel Indeks Spektral untuk Lahan Pertanian

| No | Nama Indeks | Singkatan | Rumus Indeks | Saluran Sentinel-2 & Panjang Gelombang | Fungsi & Rasional Ilmiah |
|:---|:---|:---:|:---|:---|:---|
| 1 | **Bare Soil Index** | **BSI** | $\frac{(B11 + B4) - (B8 + B2)}{(B11 + B4) + (B8 + B2)}$ | • **B11** (SWIR1, 1610 nm)<br>• **B4** (Red, 665 nm)<br>• **B8** (NIR, 842 nm)<br>• **B2** (Blue, 490 nm) | **Kovariat paling berpengaruh (>25% kepentingan fitur)**. Memadukan tingginya pantulan tanah pada SWIR dan Red dengan rendahnya pantulan pada NIR dan Blue, sangat efektif memisahkan lahan terbuka/lahan bera dari lahan terbangun. |
| 2 | **Normalized Difference Vegetation Index** | **NDVI** | $\frac{B8 - B4}{B8 + B4}$ | • **B8** (NIR, 842 nm)<br>• **B4** (Red, 665 nm) | Parameter utama penentuan tutupan tanaman pangan hijau, membedakan vegetasi aktif dari tanah kosong dan saluran irigasi. |
| 3 | **Soil-Adjusted Vegetation Index** | **SAVI** | $\frac{B8 - B4}{B8 + B4 + L} \times (1 + L)$<br>*(dengan $L = 0.428$ s.d. $0.5$)* | • **B8** (NIR, 842 nm)<br>• **B4** (Red, 665 nm) | Mengoreksi pengaruh kecerahan dan kelembapan tanah latar belakang pada petak sawah/ladang dengan tajuk tanaman yang belum rapat. |
| 4 | **Green Chlorophyll Index** | **GCI** | $\left(\frac{B8}{B3}\right) - 1$ | • **B8** (NIR, 842 nm)<br>• **B3** (Green, 560 nm) | Menaksir kandungan klorofil daun pada beragam jenis tanaman budidaya serta mendeteksi kondisi stres tanaman atau fase pematangan bulir. |
| 5 | **Coloration Index** | **CI** | $\frac{B4 - B3}{B4 + B3}$ | • **B4** (Red, 665 nm)<br>• **B3** (Green, 560 nm) | Mengindikasikan kandungan bahan organik tanah dan komposisi mineral permukaan tanah lahan garapan. |
| 6 | **Redness Index** | **RI** | $\frac{B4^2}{B3^2}$ | • **B4** (Red, 665 nm)<br>• **B3** (Green, 560 nm) | Mengidentifikasi mineralogi tanah, khususnya pengayaan oksida besi (*hematite/ferric iron*) pada lahan pertanian terbuka. |
| 7 | **Normalized Difference Built-up Index** | **NDBI** | $\frac{B11 - B8}{B11 + B8}$ | • **B11** (SWIR1, 1610 nm)<br>• **B8** (NIR, 842 nm) | Digunakan sebagai filter pembeda untuk menyingkirkan elemen buatan manusia (jalan usaha tani, lumbung, bangunan) dari lahan sawah/kebun. |
| 8 | **Green Leaf Index** | **GLI** | $\frac{2B3 - B4 - B2}{2B3 + B4 + B2}$ | • **B3** (Green, 560 nm)<br>• **B4** (Red, 665 nm)<br>• **B2** (Blue, 490 nm) | Mengevaluasi kehijauan daun menggunakan kanal tampak (*visible bands*), sangat berguna sebagai penegas kanopi tanaman muda. |

---

## 3. Kawasan Terbangun (*Built-Up Areas / Building*)

### 3.1. Literatur Referensi
* **Judul Artikel:** *Evaluation of spectral built-up indices for impervious surface extraction using Sentinel-2A MSI imageries: A case of Addis Ababa city, Ethiopia*
* **Penulis:** Tsion Ayalew Kebede, Binyam Tesfaw Hailu, dan Karuturi Venkata Suryabhagavan
* **Jurnal & Tahun:** *Environmental Challenges* (Elsevier), 2022, Vol. 9, Art. 100612.
* **File:** `referensi index/building up/1.pdf`

### 3.2. Mengapa Menggunakan Indeks Ini pada Area Terbangun?
* **Mereduksi Kebingungan Spektral (*Spectral Confusion*):** Bahan material buatan manusia seperti atap seng, beton, genteng, aspal, dan paving memiliki kurva pantulan yang meningkat drastis pada rentang gelombang *Short-Wave Infrared* (SWIR) dan menurun pada *Near-Infrared* (NIR). Namun, tanah kering tak bervegetasi (*bare soil*) memiliki kurva yang mirip.
* **Memanfaatkan Kombinasi Saluran SWIR1, SWIR2, dan Tampak:** Studi ini membandingkan 7 indeks lahan terbangun untuk menemukan indeks dengan nilai *Spectral Discrimination Index* (SDI) tertinggi. Indeks seperti **NBAI, NBI, dan NDBI** terbukti paling unggul dalam membedakan permukaan kedap air (*impervious surface*) terhadap tanah terbuka, ruang terbuka hijau, dan badan air perkotaan.

### 3.3. Tabel Indeks Spektral untuk Lahan Terbangun

| No | Nama Indeks | Singkatan | Rumus Indeks | Saluran Sentinel-2 & Panjang Gelombang | Fungsi & Rasional Ilmiah |
|:---|:---|:---:|:---|:---|:---|
| 1 | **Normalized Difference Built-up Index** | **NDBI** | $\frac{B11 - B8}{B11 + B8}$ | • **B11** (SWIR1, 1610 nm)<br>• **B8** (NIR, 842 nm) | Indeks dasar ekstraksi area terbangun. Memanfaatkan fakta bahwa material bangunan memiliki pantulan lebih tinggi di SWIR dibanding NIR, berkebalikan dengan respon vegetasi. |
| 2 | **Normalized Built-up Area Index** | **NBAI** | $\frac{\frac{B12 - B11}{B3}}{\frac{B12 + B11}{B3}} = \frac{B12 - B11}{B12 + B11}$ | • **B12** (SWIR2, 2190 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B3** (Green, 560 nm) | **Salah satu indeks dengan nilai SDI tertinggi**. Menggunakan perbedaan kemiringan (*slope*) antara kedua kanal SWIR (B12 dan B11) yang dinormalisasi kanal Green untuk menekan interferensi tanah terbuka. |
| 3 | **New Built-up Index** | **NBI** | $\frac{B4 \times B11}{B8}$ | • **B4** (Red, 665 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B8** (NIR, 842 nm) | Mengalikan saluran Red dan SWIR lalu dibagi NIR. Nilai indeks melonjak tajam pada atap dan struktur bangunan buatan, sementara vegetasi ditekan karena nilai pembagi NIR yang tinggi. |
| 4 | **Urban Index** | **UI** | $\frac{B12 - B8}{B12 + B8}$ | • **B12** (SWIR2, 2190 nm)<br>• **B8** (NIR, 842 nm) | Mirip dengan NDBI tetapi menggunakan kanal SWIR2 yang lebih panjang gelombangnya (2190 nm). Memiliki korelasi linier kuat terhadap kepadatan bangunan perkotaan. |
| 5 | **Built-up Area Extraction Index** | **BAEI** | $\frac{B4 + 0.3}{B3 + B11}$ | • **B4** (Red, 665 nm)<br>• **B3** (Green, 560 nm)<br>• **B11** (SWIR1, 1610 nm) | Menggunakan kanal Red dan Green dengan konstanta aditif 0.3 untuk meningkatkan kontras visual area perkotaan padat terhadap lingkungan sekitarnya. |
| 6 | **Band Ratio for Built-up Area** | **BRBA** | $\frac{B4}{B11}$ | • **B4** (Red, 665 nm)<br>• **B11** (SWIR1, 1610 nm) | Rasio spektral sederhana antara kanal Red dan SWIR1 untuk penapisan awal material permukaan keras. |
| 7 | **Modified Built-up Index** | **MBI** | $\frac{B11 - B12 - B8}{B11 + B12 + B8}$ | • **B11** (SWIR1, 1610 nm)<br>• **B12** (SWIR2, 2190 nm)<br>• **B8** (NIR, 842 nm) | Memadukan kedua kanal SWIR untuk mendiskriminasi bangunan terhadap batuan dan tanah tandus secara simultan. |

---

## 4. Hutan Mangrove (*Mangrove Forest*)

### 4.1. Literatur Referensi
* **Judul Artikel:** *ECOMangrove an interactive Earth engine apps for Mangrove index calculating and mapping*
* **Penulis:** Agnes Risma Anggraeni dan Naufal Setiawan
* **Jurnal & Tahun:** *Discover Geoscience* (Springer Nature), 2025, Vol. 3, Art. 192. DOI: `10.1007/s44288-025-00294-4`
* **File:** `referensi index/magrove/3.pdf`

### 4.2. Mengapa Menggunakan Indeks Khusus pada Mangrove?
* **Substrat Campuran Air dan Lumpur di Zona Pasang-Surut (*Intertidal*):** Mangrove adalah vegetasi yang hidup di zona pesisir dengan substrat yang tergenang air pasang dan lumpur basah. Indeks vegetasi terestrial biasa (seperti NDVI standar) sering kali memberikan nilai rendah palsu atau terdistorsi karena penyerapan cahaya oleh air laut dan lumpur basah di bawah tajuk mangrove.
* **Pembedaan Mangrove vs Hutan Daratan Biasa (*Terrestrial Forest*):** Sinyal spektral daun mangrove kaya akan kelembapan dan sering berasosiasi dengan fluktuasi pasang surut air laut. Indeks spesifik mangrove memadukan saluran klorofil (*NIR / Red-Edge*) dengan saluran sensitif air (*Green / SWIR*) sehingga sanggup membedakan mangrove dari hutan darat biasa, tambak garam/ikan, air laut terbuka, dan permukiman pesisir.

### 4.3. Tabel Indeks Spektral untuk Hutan Mangrove

| No | Nama Indeks | Singkatan | Rumus Indeks | Saluran Sentinel-2 & Panjang Gelombang | Fungsi & Rasional Ilmiah |
|:---|:---|:---:|:---|:---|:---|
| 1 | **Red-Edge Mangrove Index** | **REMI** | $\frac{B5 - B4}{B11 - B3}$ | • **B5** (Red Edge 1, 705 nm)<br>• **B4** (Red, 665 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B3** (Green, 560 nm) | **Akurasi tertinggi dalam studi (Overall Accuracy 92.18%)**. Memanfaatkan Red-Edge Sentinel-2 yang tidak lekas jenuh terhadap tajuk lebat, dikombinasikan dengan rasio kelembapan SWIR-Green untuk delineasi kanopi mangrove yang presisi. |
| 2 | **Mangrove Vegetation Index** | **MVI** | $\frac{B8 - B3}{B11 - B3}$ | • **B8** (NIR, 842 nm)<br>• **B3** (Green, 560 nm)<br>• **B11** (SWIR1, 1610 nm) | **Akurasi tinggi (OA 85.93%)**. Didesain khusus oleh Baloloy et al. untuk menangkap rasio unik antara kehijauan daun (*greenness*) dan kadar air (*water content*) tajuk mangrove, memisahkan mangrove dari vegetasi darat maupun tambak. |
| 3 | **Combined Mangrove Recognition Index** | **CMRI** | $NDVI - NDWI = \frac{B8 - B4}{B8 + B4} - \frac{B3 - B8}{B3 + B8}$ | • **B8** (NIR, 842 nm)<br>• **B4** (Red, 665 nm)<br>• **B3** (Green, 560 nm) | Menggabungkan sinyal klorofil vegetasi (NDVI) dan mengurangkannya dengan sinyal air (NDWI). Mengisolasi kanopi mangrove secara tajam dari latar belakang air pasang di sekitarnya. |
| 4 | **Mangrove Index** | **MI** | $\left[\frac{B8 - B11}{B8 \times B11}\right] \times 10000$ | • **B8** (NIR, 842 nm)<br>• **B11** (SWIR1, 1610 nm) | Diformulasikan (Winarso et al.) untuk mendeteksi kerapatan tutupan kanopi mangrove pesisir dan memetakan area mangrove yang terdegradasi. |
| 5 | **Normalized Difference Mangrove Index** | **NDMI** | $\frac{B12 - B3}{B12 + B3}$ | • **B12** (SWIR2, 2190 nm)<br>• **B3** (Green, 560 nm) | Memanfaatkan sensitivitas kanal SWIR2 terhadap substrat pasang-surut dan kelembapan tajuk, mempertegas perbedaan kontras antara vegetasi pesisir dan vegetasi non-pesisir. |

---

## 5. Badan Air / Perairan (*Water Body*)

### 5.1. Literatur Referensi
* **Judul Artikel:** *A New and Robust Index for Water Body Extraction from Sentinel-2 Imagery*
* **Penulis:** Zhenfeng Su, Longwei Xiang, Holger Steffen, Lulu Jia, Fan Deng, Wenliang Wang, dkk.
* **Jurnal & Tahun:** *Remote Sensing* (MDPI), 2024, Vol. 16, Art. 2749. DOI: `10.3390/rs16152749`
* **File:** `referensi index/water body/1.pdf`

### 5.2. Mengapa Menggunakan Indeks Ini pada Badan Air?
* **Penyerapan Kuat Gelombang NIR dan SWIR oleh Air:** Air murni menyerap hampir 100% radiasi elektromagnetik pada spektrum inframerah dekat (*NIR*) dan inframerah gelombang pendek (*SWIR*), sehingga pantulan air pada kanal B8, B11, dan B12 mendekati angka nol. Sebaliknya, air memiliki pantulan moderat pada kanal cahaya tampak, khususnya kanal Hijau (*Green, B3*) dan Biru (*Blue, B2*).
* **Mengeliminasi Gangguan Bayangan Gedung, Awan, dan Lahan Basah:** Kelemahan terbesar indeks air sederhana (seperti NDWI) adalah sering mengklasifikasikan bayangan gedung perkotaan (*building shadows*), bayangan awan, serta sawah tergenang air sebagai badan air alami karena bayangan memiliki pantulan rendah yang mirip air. Indeks baru **SMBWI** dan indeks komposit seperti **AWEI** mengatasi kelemahan ini dengan memasukkan kombinasi multi-kanal tertimbang.

### 5.3. Tabel Indeks Spektral untuk Badan Air

| No | Nama Indeks | Singkatan | Rumus Indeks | Saluran Sentinel-2 & Panjang Gelombang | Fungsi & Rasional Ilmiah |
|:---|:---|:---:|:---|:---|:---|
| 1 | **Sentinel Multi-Band Water Index** | **SMBWI** | $B2 + 2.5B3 - 2(B8 + B8A + B9) - B11 - B12$ | • **B2** (Blue, 490 nm)<br>• **B3** (Green, 560 nm)<br>• **B8** (NIR, 842 nm)<br>• **B8A** (Narrow NIR, 865 nm)<br>• **B9** (Water Vapor, 945 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B12** (SWIR2, 2190 nm) | **Indeks paling unggul dalam studi (Overall Accuracy 98.00%, Kappa 0.95)**. Sangat tangguh mengeliminasi misklasifikasi akibat bayangan gedung bertingkat, bayangan awan, dan lahan pertanian basah di sekeliling waduk/danau. |
| 2 | **Automated Water Extraction Index (Shadows)** | **AWEIsh** | $B2 + 2.5B3 - 1.5(B8 + B11) - 0.25B12$ | • **B2** (Blue, 490 nm)<br>• **B3** (Green, 560 nm)<br>• **B8** (NIR, 842 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B12** (SWIR2, 2190 nm) | Dirancang spesifik oleh Feyisa et al. untuk area dengan bayangan masif (perkotaan padat gedung tinggi atau perbukitan curam). Koefisien aditif Blue dan Green menekan sinyal permukaan gelap non-air. |
| 3 | **Automated Water Extraction Index (No Shadows)** | **AWEInsh** | $4(B3 - B11) - (0.25B8 + 2.75B12)$ | • **B3** (Green, 560 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B8** (NIR, 842 nm)<br>• **B12** (SWIR2, 2190 nm) | Dioptimalkan untuk daerah terbuka tanpa bayangan pegunungan/gedung. Memaksimalkan separasi air terhadap tanah kering dan vegetasi. |
| 4 | **Modified Normalized Difference Water Index** | **MNDWI** | $\frac{B3 - B11}{B3 + B11}$ | • **B3** (Green, 560 nm)<br>• **B11** (SWIR1, 1610 nm) | Mengganti saluran NIR dengan SWIR1. Sangat efektif menekan reflektansi area terbangun yang sering keliru terbaca sebagai air pada NDWI klasik. |
| 5 | **Normalized Difference Water Index** | **NDWI** | $\frac{B3 - B8}{B3 + B8}$ | • **B3** (Green, 560 nm)<br>• **B8** (NIR, 842 nm) | Indeks perintis ekstraksi air (McFeeters). Memaksimalkan pantulan kanal hijau air dan menekan pantulan NIR vegetasi dan tanah. |
| 6 | **Multi-Band Water Index** | **MBWI** | $2B3 - B4 - B8 - B11 - B12$ | • **B3** (Green, 560 nm)<br>• **B4** (Red, 665 nm)<br>• **B8** (NIR, 842 nm)<br>• **B11** (SWIR1, 1610 nm)<br>• **B12** (SWIR2, 2190 nm) | Menggandakan bobot kanal Green dan mengurangi seluruh respon inframerah, meminimalkan efek turbiditas (kekeruhan sedimen air). |
| 7 | **Revised Water Index** | **RWI** | $\frac{B3 + B5 - B8 - B8A - B12}{B3 + B5 + B8 + B8A + B12}$ | • **B3** (Green, 560 nm)<br>• **B5** (Red Edge, 705 nm)<br>• **B8** (NIR, 842 nm)<br>• **B8A** (Narrow NIR, 865 nm)<br>• **B12** (SWIR2, 2190 nm) | Memasukkan kanal Red-Edge untuk memperjelas batas garis pantai atau tepi danau pada piksel campuran (*mixed edge pixels*). |
| 8 | **Sentinel-2 Water Index** | **SWI** | $B2 + B3 - B8$ | • **B2** (Blue, 490 nm)<br>• **B3** (Green, 560 nm)<br>• **B8** (NIR, 842 nm) | Formulasi sederhana khusus saluran beresolusi 10 meter (tanpa memerlukan resampling kanal 20 meter). |
| 9 | **Revised Normalized Difference Water Index** | **RNDWI** | $\frac{B12 - B4}{B12 + B4}$ | • **B12** (SWIR2, 2190 nm)<br>• **B4** (Red, 665 nm) | Menggunakan rasio ternormalisasi antara kanal SWIR2 dan Red untuk mendeteksi variasi tubuh air dangkal. |

---

## 6. Ringkasan Lintas Saluran (*Cross-Band Reference*) Sentinel-2

Untuk mempermudah implementasi komputasi (misalnya pada script Python / Google Earth Engine), berikut adalah spesifikasi teknis saluran citra **Sentinel-2 MSI (Level-2A)** yang digunakan dalam perumusan seluruh indeks di atas:

| Band Satelit | Nama Spektral | Panjang Gelombang Pusat ($\mu m$) | Resolusi Spasial Asli | Peran Utama dalam Indeks |
|:---:|:---|:---:|:---:|:---|
| **B2** | Blue | 490 nm | 10 m | Koreksi atmosfer pada EVI; penambah bobot peredam bayangan pada AWEIsh dan SMBWI. |
| **B3** | Green | 560 nm | 10 m | Saluran puncak pantulan air pada NDWI/MNDWI/SMBWI; acuan rasio kehijauan pada MVI dan REMI. |
| **B4** | Red | 665 nm | 10 m | Saluran penyerapan klorofil utama pada NDVI, SAVI; saluran pantulan bangunan pada NBI, BAEI, BRBA. |
| **B5** | Vegetation Red Edge 1 | 705 nm | 20 m | Titik awal lereng pantulan klorofil; sangat krusial pada REMI (mangrove) dan NDRE 1 (hutan). |
| **B6** | Vegetation Red Edge 2 | 740 nm | 20 m | Titik tengah kurva red-edge untuk estimasi klorofil pada CI (hutan). |
| **B7** | Vegetation Red Edge 3 | 783 nm | 20 m | Transisi menuju plateau inframerah untuk NDRE 2 (hutan). |
| **B8** | Near-Infrared (NIR) | 842 nm | 10 m | Puncak pantulan sel mesofil daun (NDVI, SAVI, EVI, GNDVI, MVI); saluran penyerapan air (NDWI). |
| **B8A** | Narrow NIR | 865 nm | 20 m | Saluran inframerah sempit bebas uap air; digunakan pada NDRE 1, NDRE 2, RWI, dan SMBWI. |
| **B9** | Water Vapor | 945 nm | 60 m | Mengukur uap air atmosfer; digunakan sebagai subtrahend pada SMBWI. |
| **B11** | Short-Wave Infrared 1 (SWIR1) | 1610 nm | 20 m | Pantulan tinggi material buatan/bangunan (NDBI, NBI); kelembapan daun (NDII); penyerapan tajam air (MNDWI, SMBWI, MVI). |
| **B12** | Short-Wave Infrared 2 (SWIR2) | 2190 nm | 20 m | Pemisah spesifik bangunan (UI, NBAI); pembeda substrat pesisir (NDMI mangrove); penekan tanah pada SMBWI/AWEI. |

---

## 7. Rekomendasi Pemilihan Indeks untuk Model Klasifikasi Jawa Timur

Berdasarkan sintesis dari kelima referensi jurnal di atas, berikut adalah kombinasi indeks terbaik yang direkomendasikan untuk digunakan sebagai fitur input (*feature layer*) pada model klasifikasi Machine Learning (misal Random Forest) untuk daerah Jawa Timur:

1. **Untuk Memetakan Bangunan (*Built-Up*):**
   * Gunakan kombinasi **NBAI**, **NDBI**, dan **NBI**. Ketiganya memiliki nilai separabilitas spektral (*SDI*) tertinggi untuk memisahkan atap perkotaan dari tanah sawah bera/kering.
2. **Untuk Memetakan Lahan Pertanian (*Agriculture*):**
   * Gunakan **BSI** (wajib, karena berkontribusi >25% akurasi dalam membedakan lahan garapan/tanah kosong dengan kawasan terbangun), didampingi oleh **NDVI** dan **SAVI** untuk menangkap variasi siklus tanam.
3. **Untuk Memetakan Hutan (*Forest*):**
   * Gunakan **NDRE 1** (atau **NDRE 2**), **EVI**, dan **NDII**. Indeks Red-Edge mencegah efek kejenuhan kanopi pada hutan pegunungan yang lebat di Jawa Timur, sementara NDII menangkap kadar air tajuk pohon.
4. **Untuk Memetakan Hutan Mangrove (*Mangrove Forest*):**
   * Gunakan **REMI** dan **MVI**. Kombinasi ini terbukti paling akurat (OA > 85–92%) memisahkan mangrove dari hutan darat dan tambak air pesisir pantai utara/selatan Jawa Timur.
5. **Untuk Memetakan Badan Air (*Water Body*):**
   * Gunakan **SMBWI** atau **MNDWI** / **AWEIsh**. Sangat ampuh menyingkirkan interferensi bayangan bangunan di kawasan urban Surabaya/Malang serta bayangan topografi pegunungan curam di Jawa Timur.
