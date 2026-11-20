import os

guide_path = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Panduan_Penyesuaian_Slide_Canva_TehYan.md"

md_content = """# PANDUAN LENGKAP PENYESUAIAN SLIDE PRESENTASI CANVA (KELOMPOK 5)
## Proyek: Sistem POS & Self-Ordering QR Terintegrasi ERP pada Kedai TehYan Depok
**Mata Kuliah:** Rekayasa E-Business | **Dosen Pengampu:** Dieni Mulyasari, S.T., M.M.  
**Program Studi:** Sistem Informasi — Universitas Indraprasta PGRI (UNINDRA) 2026

---

### 📂 File Pendukung yang Dihasilkan
1. **File Presentasi PowerPoint (.pptx):**  
   👉 [**`Presentasi_Kedai_TehYan_Kelompok5.pptx`**](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Presentasi_Kedai_TehYan_Kelompok5.pptx)  
   *(Sudah disusun 13 slide rapi 16:9 widescreen, palet warna brand TehYan, lengkap dengan diagram konteks, flowchart, ERD, dan mockup antarmuka)*
2. **Dokumen Laporan Lengkap (.docx):**  
   👉 [**`Laporan_Project_Kedai_TehYan_Lengkap.docx`**](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Laporan_Project_Kedai_TehYan_Lengkap.docx)

---

## 📋 PANDUAN PENYESUAIAN SLIDE-BY-SLIDE (SLIDE 1 s/d 13)

### SLIDE 1: JUDUL UTAMA
* **Teks Lama di Canva:**
  * Judul: `LAPORAN PENGERJAAN AWAL TUGAS KELOMPOK 5`
  * Subjudul: `Perancangan Platform E-Commerce Terintegrasi ERP pada UMKM Kedai TehYan Depok`
* **Rekomendasi Teks Baru (Tinggal Copas ke Canva):**
  * **Judul:**  
    `PENGEMBANGAN SISTEM PEMESANAN SELF-SERVICE BERBASIS QR CODE DAN PEMBAYARAN DIGITAL`
  * **Subjudul:**  
    `Sistem Point of Sale (POS) & Self-Ordering QR Terintegrasi ERP Inventory pada Kedai TehYan Depok`
  * **Keterangan Bawah:**  
    `Rekayasa E-Business • Program Studi Sistem Informasi • Universitas Indraprasta PGRI (UNINDRA) 2026`
* **Catatan Perubahan:** Menyelaraskan judul dengan judul resmi tugas akhir di laporan .docx; mengganti sebutan "Pengerjaan Awal" dan istilah "E-Commerce" menjadi "Self-Service & POS".

---

### SLIDE 2: ANGGOTA KELOMPOK
* **Teks Lama di Canva:**
  * `Arief Kelana — 202433500362`
  * `Muhammad Rifqi Arrahman — 202433500367`
  * `Amanda Salsabila — 202433500371` *(Koreksi: di laporan NPM Amanda adalah 202433500372)*
  * `Nela Kartika Candra — 202433500377`
* **Rekomendasi Teks Baru:**
  * **Arief Kelana — 202433500362** *(Project Manager & Full-Stack Developer)*
  * **Muhammad Rifqi Arrahman — 202433500367** *(System Analyst & Backend Developer)*
  * **Amanda Salsabila — 202433500372** *(UI/UX Designer & Frontend Developer)*
  * **Nela Kartika Candra — 202433500377** *(Database Engineer & QA Tester)*
  * **Dosen Pengampu:** `Dieni Mulyasari, S.T., M.M.`
* **Catatan Perubahan:** Koreksi NPM Amanda dari 371 menjadi 372 (sesuai cover docx), penambahan peran tim (*roles*) agar presentasi terlihat profesional, dan pencantuman nama dosen pengampu.

---

### SLIDE 3: PENDAHULUAN
* **Teks Lama di Canva:** Berupa satu blok paragraf panjang teks umum mengenai perkembangan TI.
* **Rekomendasi Teks Baru (Bentuk Poin Bernas):**
  * **Profil Mitra Usaha:** Kedai TehYan Depok merupakan UMKM kuliner racikan teh otentik yang melayani ratusan pelanggan harian di kawasan strategis kampus Margonda Depok.
  * **Urgensi Transformasi:** Jam sibuk perkuliahan menimbulkan lonjakan antrean kasir yang signifikan, menuntut kecepatan transaksi dan ketepatan peracikan pesanan.
  * **Tujuan Pengembangan:** Membangun ekosistem digital terpadu yang memadukan *Self-Ordering QR Web*, *Point of Sale (POS) Kasir*, dan *ERP Inventory* pemotong stok otomatis.

---

### SLIDE 4: WAKTU & PELAKSANAAN
* **Teks Lama di Canva:** Hanya menyebutkan tanggal 18 September 2026 dan metode umum.
* **Rekomendasi Teks Baru:**
  * **Profil Lokasi Riset:**
    * Nama UMKM: Kedai TehYan Depok
    * Pemilik (Owner): Muhammad Ryan Nur Fadillah
    * Alamat: Jl. Margonda No. 494F, Pondok Cina, Beji, Depok
    * Target Pasar: Mahasiswa UI, Gunadarma, dan komunitas lokal
  * **Tahapan Pengembangan (SDLC Waterfall Iteratif):**
    * *18 September 2026:* Observasi operasional kedai dan wawancara mendalam bersama Owner.
    * *Akhir September 2026:* Analisis kebutuhan sistem dan pemodelan diagram UML komprehensif.
    * *Oktober 2026:* Konstruksi perangkat lunak (Next.js, Vite React, Node.js, Prisma, TiDB), pengujian Black-Box, dan deployment cloud.

---

### SLIDE 5: PERMASALAHAN UMKM (PROBLEM STATEMENT)
* **Teks Lama di Canva:** Teks narasi umum tanpa data kuantitatif.
* **Rekomendasi Teks Baru (4 Masalah Konkret Lapangan):**
  1. ⏳ **Penumpukan Antrean Kasir (Bottleneck):** Antrean mengular 10–15 meter pada jam sibuk (13.00–15.00 & 18.00–21.00) dengan waktu tunggu 12–18 menit per transaksi.
  2. 👥 **Keterbatasan Staf Operasional:** Hanya ada 2 staf per shift yang harus merangkap kasir, pencatat pesanan, peracik minuman, dan penyaji meja.
  3. 📦 **Selisih Stok Bahan Baku (*Mismatch* 8–12%):** Pencatatan sisa daun teh, susu, dan sirup masih manual di buku kertas, mengakibatkan menu kehabisan stok mendadak saat dipesan.
  4. 📝 **Human Error Nota Kertas:** Nota pesanan kertas rentan hilang, basah, atau salah baca varian (suhu dingin/panas dan kadar gula) di dapur.

---

### SLIDE 6: SOLUSI YANG DIUSULKAN
* **Teks Lama di Canva:** Masih berfokus pada e-commerce umum.
* **Rekomendasi Teks Baru (4 Solusi Terintegrasi):**
  1. 📱 **Self-Ordering QR Web (Next.js):** Pelanggan memesan mandiri dari meja makan via kamera ponsel tanpa install aplikasi (*frictionless ordering*).
  2. 💻 **Aplikasi POS Kasir & Kitchen Display (Vite React):** Monitor antrean pesanan real-time dengan alur status dapur transparan (*Pending* ➔ *Preparing* ➔ *Ready* ➔ *Served*).
  3. ⚙️ **ERP-lite Inventory Otomatis:** Pemotongan saldo persediaan bahan baku secara otomatis per transaksi lunas, mengeliminasi selisih stok fisik.
  4. 💳 **Pembayaran Digital & Notifikasi WhatsApp:** Pembayaran instan Midtrans QRIS dinamis, kustomisasi format struk thermal kasir (80mm vs 58mm), dan otomasi E-Receipt via WhatsApp Fonnte.

---

### SLIDE 7: ALIRAN DATA SISTEM (WORKFLOW)
* **Teks Rekomendasi Baru:**
  * **Langkah 1 (Katalog & Meja):** Admin konfigurasi menu, opsi modifier varian, dan cetak stiker QR Code meja.
  * **Langkah 2 (Pemesanan Mandiri):** Pelanggan scan QR meja, memilih sajian, mengisi catatan khusus, nama pemesan, dan no WhatsApp.
  * **Langkah 3 (Verifikasi Pembayaran):** Pelanggan bayar via QRIS dinamis (diverifikasi instan via Webhook Midtrans) atau Tunai di meja kasir.
  * **Langkah 4 (Otomasi ERP & Notifikasi):** Stok bahan baku otomatis terpotong di basis data TiDB, dan bot WhatsApp langsung mengirimkan E-Receipt transaksi.
  * **Langkah 5 (Dapur & Pemanggilan):** Barista memperbarui status pesanan menjadi *READY*, memicu bot WhatsApp mengirim pesan notifikasi ke ponsel pelanggan bahwa pesanan siap diambil.
* **Aset Gambar untuk Slide Ini:** Pasang gambar `4_Alur_Sistem_Flowchart.jpg` di sebelah kanan teks.

---

### SLIDE 8: DIAGRAM KONTEKS SISTEM (DFD LEVEL 0)
* **Teks Rekomendasi Baru:**
  * **Pelanggan:** Mengirim data pesanan, nomor WhatsApp, & catatan khusus; menerima katalog digital, QRIS dinamis, & E-Receipt.
  * **Kasir:** Menerima antrean pesanan real-time, validasi pembayaran tunai, perbarui status dapur, dan cetak struk thermal fisik.
  * **Administrator (Owner):** Kontrol master data menu, stok bahan, akun staf, konfigurasi layout struk, serta monitor laporan omzet.
  * **Midtrans Payment Gateway:** Memproses QRIS Charge dan mengirimkan Webhook Callback Settlement instan.
  * **Fonnte WhatsApp Gateway:** Mengirim pesan otomatis (E-Receipt digital & panggilan antrean READY) ke nomor WhatsApp pelanggan.
* **Aset Gambar untuk Slide Ini:** Pasang gambar `2_Aliran_Data_DFD_Konteks_Level0.jpg` di sebelah kanan teks.

---

### SLIDE 9: TAMPILAN LAPORAN & ANALITIK
* **Teks Rekomendasi Baru:**
  * **4 Kartu Metrik Utama:** Total Pendapatan Bersih, Rata-rata Nilai Transaksi, Jumlah Pesanan Sukses, dan Statistik Pesanan Batal.
  * **Penyaring Periode Fleksibel:** Filter rentang tanggal harian, 7 hari terakhir, atau kustomisasi periode tanggal.
  * **Grafik Tren Pendapatan:** Visualisasi grafik garis/batang fluktuasi omzet untuk menganalisis puncak jam ramai kedai.
  * **Distribusi Metode Pembayaran:** Perbandingan persentase transaksi nontunai (QRIS) vs uang tunai di kasir.
  * **Rekap Menu Terlaris:** Menampilkan produk paling favorit untuk mempermudah perencanaan belanja bahan baku mingguan.
* **Aset Gambar untuk Slide Ini:** Pasang screenshot `UI_4_6_7_Laporan_Penjualan.jpg`.

---

### SLIDE 10: TAMPILAN PENGELOLA / ADMIN & KASIR POS
* **Teks Rekomendasi Baru:**
  * **Cashier Live View:** Tampilan grid menu cepat, keranjang belanja kasir, dan kalkulator kembalian otomatis.
  * **Kitchen Display Status:** Pembaruan alur dapur secara realtime (*Pending* ➔ *Preparing* ➔ *Ready* ➔ *Served*).
  * **Pengaturan Struk Kasir & Kertas Thermal (80mm vs 58mm):** Kustomisasi identitas kedai, toggle elemen struk, dan fitur live preview cetak.
  * **Pengaturan WhatsApp Gateway Fonnte:** Manajemen token API kedai, monitoring koneksi bot, dan fitur uji kirim notifikasi.
  * **Manajemen Meja & Generator QR:** Pendaftaran nomor meja dan preview cetak stiker kode QR unik meja.
* **Aset Gambar untuk Slide Ini:** Pasang screenshot `UI_4_6_2_Kasir_View.jpg`.

---

### SLIDE 11: RANCANGAN BASIS DATA (ERD)
* **Teks Rekomendasi Baru:**
  * **Kelompok Master Produk:** `Category` ➔ `Product` ➔ `ProductModifier` ➔ `ModifierOption` (mengatur katalog sajian, harga dasar, stok, dan opsi varian suhu/topping).
  * **Kelompok Fasilitas & Keamanan:** `Table` (nomor meja, URL, gambar QR) dan `User` (staf kasir & admin terintegrasi Firebase Auth).
  * **Kelompok Transaksi:** `Order` (status pesanan, no WhatsApp, catatan khusus) ➔ `OrderItem` (rincian item & subtotal) ➔ `Payment` (metode bayar, status lunas, ID transaksi Midtrans).
* **Aset Gambar untuk Slide Ini:** Pasang diagram `1_Rancangan_Basis_Data_ERD.jpg`.

---

### SLIDE 12: KESIMPULAN & HASIL IMPLEMENTASI
* **Rekomendasi Teks Baru (5 Dampak Nyata):**
  1. ⏱️ **Pangkas Durasi Antrean Kasir > 60%:** Pelanggan pesan langsung dari meja via ponsel tanpa antre di kasir.
  2. 📦 **Akurasi Persediaan Bahan Baku (0% Mismatch):** Pemotongan persediaan otomatis saat transaksi lunas, mengeliminasi selisih stok manual.
  3. ⚡ **Bebas Human Error Dapur:** Catatan khusus dan varian suhu/manis terkirim presisi ke layar dapur secara digital.
  4. 📲 **Layanan Modern & Paperless:** Pembayaran QRIS instan dan bukti transaksi E-Receipt otomatis masuk ke WhatsApp pelanggan.
  5. 📈 **Keputusan Bisnis Berbasis Data:** Owner dapat memantau pergerakan omzet harian dan performa produk terlaris secara real-time dari jarak jauh.

---

### SLIDE 13: SARAN MASA DEPAN & SESI TANYA JAWAB (PENUTUP)
* **Rekomendasi Teks Baru:**
  * **Saran & Roadmap Pengembangan Lanjutan:**
    * *Mode Offline-First (Progressive Web App):* Memastikan operasional kasir tetap berjalan lancar saat jaringan internet kedai mengalami gangguan.
    * *Arsitektur Multi-Outlet:* Mempersiapkan sentralisasi pengelolaan menu dan konsolidasi laporan untuk ekspansi cabang baru Kedai TehYan.
    * *Prediksi Pengadaan Stok (Re-Order Point):* Analitik prediktif berbasis data historis transaksi untuk rekomendasi kuantitas belanja bahan baku mingguan.
    * *Program Loyalitas Pelanggan (Loyalty Points):* Akumulasi poin reward dan kupon diskon berbasis nomor WhatsApp pelanggan mahasiswa.
  * **Penutup:**  
    `TERIMA KASIH • Sesi Tanya Jawab (Q & A)`  
    `Kelompok 5 — Rekayasa E-Business • Universitas Indraprasta PGRI (UNINDRA)`

---
"""

with open(guide_path, "w", encoding="utf-8") as f:
    f.write(md_content)

print("Saved guide to:", guide_path)
