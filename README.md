#  HR Analytics: Compensation & Benefit Claim Evaluation

**Author:** Muhammad Sidik  
**Tech Stack:** Python (Pandas) & Google Sheets / Microsoft Excel

---

## 📌 Latar Belakang & Konsep Bisnis
Kesejahteraan karyawan melalui fasilitas medis merupakan investasi krusial bagi perusahaan. Namun, tanpa pemantauan yang tepat, biaya asuransi kesehatan dapat membebani arus kas secara berlebihan. 

Proyek ini bertujuan untuk mengolah dan menganalisis data klaim asuransi kesehatan karyawan guna mengevaluasi efisiensi *benefit*, menghitung rasio kerugian (*Claim/Loss Ratio*), dan menyusun *insight* strategis. Hasil analisis ini dirancang untuk mendukung **Departemen HR** dalam mengambil keputusan berbasis data (*data-driven decision making*).

---

## 🧹 Tahap 1: Data Preparation & Cleansing
Data mentah yang diekstrak dari sistem HRIS (*Human Resources Information System*) seringkali memiliki anomali seperti duplikasi, spasi tersembunyi, atau status transaksi yang tidak valid. Sebelum divisualisasikan, proses *cleansing* mutlak diperlukan agar hasil agregasi (seperti *Sum* atau *Average*) akurat.

Langkah-langkah pembersihan data yang saya lakukan meliputi:
1. **Penghapusan Duplikasi (Remove Duplicates):** Memastikan tidak ada *record* ganda akibat *error* sistem yang dapat menggelembungkan perhitungan premi maupun klaim.
2. **Standarisasi Format Teks:** Mengubah nilai pada kolom `business_unit` dan `job_level` menjadi format *Title Case*, serta `status_clean` menjadi *lowercase*.
3. **Penanganan Missing Values:** Mengeliminasi baris yang tidak memiliki nilai nominal pada biaya premi atau klaim.
4. **Penyaringan Transaksi Valid:** Mengeliminasi data klaim yang berstatus `cancelled` atau `refund`. Kalkulasi rasio keuangan hanya menggunakan klaim yang dananya telah benar-benar cair (`complete`).

> 💡 **Catatan Teknis:** Seluruh proses ekstraksi dan transformasi (ETL) di atas dieksekusi menggunakan *library* **Pandas di Python**. *Source code* lengkap untuk proses pembersihan ini dapat dilihat pada file `data_cleansing.py` di dalam repositori ini.

---

## 📊 Tahap 2: Data Modeling & Executive Dashboard
Dataset yang telah bersih kemudian diimpor ke dalam Spreadsheet. Menggunakan fitur **Pivot Table** dan **Calculated Field**, saya menyusun visualisasi interaktif berupa *Executive Dashboard*. 

Desain ini menerapkan tata letak *F-Pattern* dan penyorotan warna (*Color Highlighting*) untuk memandu manajemen langsung ke departemen atau kategori yang memerlukan intervensi.

<img width="1824" height="511" alt="Screenshot 2026-07-18 144703" src="https://github.com/user-attachments/assets/1853383f-2cad-4a4a-8f2f-31d994757c02" />


*(File Excel interaktif dengan rumus Pivot lengkap tersedia di `HR Insurance Benefit Data Clean.xlsx`)*

---

## 💡 Strategic Insight & Key Findings

Berdasarkan visualisasi *Dashboard* dan agregasi data, terdapat tiga temuan kritikal mengenai kondisi beban biaya *Compensation & Benefit* perusahaan saat ini:

1. **Analisis Rasio Klaim (Claim Ratio) per Departemen:**
   * **Fakta Data:** Departemen **Production** mencatat rasio klaim tertinggi mencapai **84.31%**, jauh melampaui rata-rata perusahaan (sekitar 77%), disusul oleh Sales & Marketing. Sebaliknya, IT & Tech dan Operations memiliki rasio yang lebih sehat (di bawah 73%).
   * **Insight Bisnis:** Rasio di atas 80% merupakan *red flag* (lampu merah) bagi perusahaan asuransi (TPA). Tingginya angka ini menandakan bahwa premi yang dibayarkan perusahaan hampir habis terkuras untuk membayar klaim karyawan Produksi. Jika dibiarkan, pihak asuransi kemungkinan besar akan **menaikkan harga premi (premium hike)** secara signifikan pada saat perpanjangan kontrak tahun depan.

2. **Distribusi Pemakaian Berdasarkan Jenis Benefit (Top Cost Driver):**
   * **Fakta Data:** Pemakaian fasilitas **Outpatient (Rawat Jalan)** mendominasi secara absolut dengan porsi **49.6%** dari total seluruh biaya klaim, disusul oleh Inpatient (Rawat Inap) sebesar 24.0%.
   * **Insight Bisnis:** Tingginya persentase Rawat Jalan menunjukkan masalah *High Frequency, Low Severity* (frekuensi sakit tinggi, namun tingkat keparahan rendah). Hal ini mengindikasikan bahwa karyawan sering absen untuk penyakit ringan (seperti flu, demam, atau kelelahan). Selain membebani anggaran asuransi, tingginya frekuensi sakit ringan ini berpotensi besar menurunkan produktivitas harian perusahaan.

3. **Beban Biaya Rata-Rata Berdasarkan Level Jabatan:**
   * **Fakta Data:** Terdapat ketimpangan beban yang sangat tajam antar level. Rata-rata biaya klaim per individu (*Average Claim Amount*) untuk level **Director** menembus angka di atas **17.000**, sangat timpang dibandingkan *Manager* (sekitar 12.800) dan *Staff* (sekitar 9.300).
   * **Insight Bisnis:** Meskipun level eksekutif memiliki batas limit plafon yang lebih tinggi secara kontrak, konsumsi anggaran yang sangat terpusat pada segmen Direktur ini menyebabkan inefisiensi. Porsi kecil karyawan menguras porsi besar dari total anggaran kesehatan perusahaan.

---

## 🎯 Rekomendasi Tindakan untuk HR & Management

Sebagai tindak lanjut dari temuan di atas, saya merekomendasikan intervensi strategis yang terbagi dalam dua pilar:

**1. Strategi Finansial & Negosiasi Asuransi (Cost Containment):**
* **Leverage Negosiasi Bidding:** HR dapat menggunakan data rasio klaim yang sangat sehat di departemen IT dan Operations sebagai argumen negosiasi (*leverage*) kepada pihak asuransi untuk mencegah kenaikan premi secara pukul rata pada kontrak tahun depan.
* **Restrukturisasi Limit & Co-Share:** Untuk menekan lonjakan biaya di level Direktur dan menekan tingginya tagihan Rawat Jalan, perusahaan disarankan mengkaji skema *Co-Payment* (karyawan menanggung sekian persen dari tagihan rawat jalan) atau menyesuaikan ulang batas maksimal (plafon) tahunan per jabatan.
* **Integrasi Telemedisin:** Memasukkan layanan konsultasi dokter *online* (seperti Halodoc/Alodokter for Corporate) ke dalam fasilitas perusahaan untuk memangkas biaya administrasi rumah sakit yang mahal pada kasus Rawat Jalan ringan.

**2. Optimalisasi Program Kesehatan (Wellness Program):**
* **Fokus Intervensi K3 di Unit Produksi:** Tingginya rasio klaim di Produksi mengindikasikan perlunya audit Keselamatan dan Kesehatan Kerja (K3). HR disarankan mengadakan program *Fatigue Management* (manajemen kelelahan), rotasi *shift* yang lebih ergonomis, dan *Medical Check-Up* (MCU) wajib di area pabrik/lapangan.
* **Preventive Health Program:** Karena setengah anggaran habis untuk Rawat Jalan (penyakit ringan yang sering berulang), HR dapat melakukan efisiensi dengan tindakan preventif massal. Contohnya: menyediakan suplemen/vitamin gratis di kantor, mengadakan vaksinasi flu tahunan, dan memperbaiki kualitas sirkulasi udara di ruang kerja. Biaya tindakan preventif ini secara statistik jauh lebih murah daripada membayar tagihan dokter secara reaktif.
