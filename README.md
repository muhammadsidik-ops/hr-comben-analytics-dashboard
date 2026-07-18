#  HR Analytics: Compensation & Benefit (ComBen) Claim Evaluation

**Author:** [Nama Anda]
**Target Role:** HR Data Analyst Intern  
**Tools:** Microsoft Excel / Google Sheets

---

## 📌 Latar Belakang & Konsep Bisnis
Kesejahteraan karyawan melalui fasilitas medis merupakan investasi krusial perusahaan. Proyek ini bertujuan untuk mengolah dan menganalisis data klaim asuransi kesehatan karyawan guna mengevaluasi efisiensi *benefit*, menghitung rasio kerugian (*Claim/Loss Ratio*), dan menyusun *insight* strategis. 

Hasil analisis ini dirancang untuk mendukung **Departemen HR ComBen** dalam:
1. Mempersiapkan data untuk kebutuhan negosiasi (*bidding/renewal*) premi asuransi.
2. Menyusun rekomendasi *Wellness Program* berbasis data.
3. Mengevaluasi pemakaian fasilitas kesehatan berdasarkan level jabatan (*Job Level*).

## 🧹 Tahap 1: Data Preparation & Cleansing
Sebelum divisualisasikan, data mentah diekstrak dari sistem HRIS dan dibersihkan dari anomali untuk memastikan perhitungan yang akurat. Langkah pembersihan meliputi:
*   **Penghapusan Duplikasi:** Memastikan tidak ada data ganda yang dapat mengacaukan total perhitungan premi dan klaim.
*   **Standarisasi Data:** Merapikan inkonsistensi spasi dan format teks pada kolom *Business Unit* dan *Job Level*.
*   **Penyaringan Transaksi:** Mengeliminasi data klaim asuransi yang berstatus *cancelled* dan *refund* agar kalkulasi *Claim Ratio* hanya menghitung dana yang benar-benar dicairkan oleh perusahaan.

## 📊 Tahap 2: Executive Dashboard
Data yang telah bersih kemudian diagregasi menggunakan *Pivot Table* untuk menghasilkan *Executive Dashboard*. Desain ini sengaja menerapkan prinsip *Data Storytelling* menggunakan kontras dan gradasi warna untuk menyoroti area bisnis yang paling kritis.

![Dashboard Preview](<img width="912" height="256" alt="image" src="https://github.com/user-attachments/assets/5f10ff55-8394-4c1d-93e2-8f60d44551e9" />
)

## 💡 Strategic Insight & Key Findings

1. **Premium vs Claim Analysis by Business Unit:**
   * Departemen **Production** mencatat *Claim Ratio* tertinggi (mencapai 84.31%). Warna merah pekat pada visualisasi sengaja digunakan untuk menyoroti urgensi departemen ini karena mendekati batas toleransi kerugian asuransi perusahaan.
2. **Top Cost Driver:**
   * Kategori **Outpatient (Rawat Jalan)** mendominasi hampir setengah (49.6%) dari total biaya tagihan fasilitas medis secara keseluruhan.
3. **Utilization Analysis by Employee Level:**
   * Level **Director** secara rata-rata mencetak tagihan per individu (*Average Claim Amount*) yang paling tinggi, tergambar dari gradasi warna biru paling gelap pada grafik batang.

## 🎯 Rekomendasi Tindakan untuk HR / Management

**1. Rekomendasi Strategi Asuransi:**
* Mengajukan negosiasi premi yang lebih kompetitif kepada pihak TPA/Asuransi khusus untuk proteksi risiko di unit Produksi.
* Mempertimbangkan skema pembagian biaya (*Co-Share*) atau penyesuaian batas limit plafon tahunan untuk jajaran Direktur guna menjaga arus kas.

**2. Rekomendasi Wellness Program:**
* **Preventive Health:** Mengingat tingginya rasio klaim di unit Produksi, HR disarankan untuk menginspeksi ulang SOP K3, mengadakan sesi senam peregangan di lokasi pabrik, atau memfasilitasi *Medical Check-Up* (MCU) berkala.
* **Edukasi & Suplemen:** Membengkaknya volume klaim Rawat Jalan bisa ditekan dengan langkah preventif, seperti membagikan paket suplemen dan vitamin saat musim pancaroba, yang biayanya jauh lebih efisien dibandingkan membayar tagihan dokter.
