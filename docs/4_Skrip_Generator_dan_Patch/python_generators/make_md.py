import os

target_md = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Laporan_Project_Kedai_TehYan_Lengkap.md"

content = """# LAPORAN REKAYASA E-BUSINESS
## PENGEMBANGAN SISTEM PEMESANAN SELF-SERVICE BERBASIS QR CODE DAN PEMBAYARAN DIGITAL PADA KEDAI TEHYAN

**Program Studi Teknik Informatika - Fakultas Teknik dan Ilmu Komputer**  
**Universitas Indraprasta PGRI (UNINDRA) 2026**

---

### Identitas Proyek & Tim Penyusun (Kelompok 5)
* **Mata Kuliah:** Rekayasa E-Business
* **Mitra Studi Kasus:** Kedai TehYan Depok (Owner: Muhammad Ryan Nur Fadillah)
* **Alamat Mitra:** Jl. Margonda No. 494F, Pondok Cina, Beji, Kota Depok, Jawa Barat 16424
* **Tim Penyusun:**
  1. Dimas Rizky (Ketua / Lead Developer)
  2. Bintang Nur Pradana (System Analyst)
  3. Fajar Triyana (UI/UX Designer)
  4. M. Hanief Naufal (Backend Developer)
  5. Satria Pratama (QA & Tester)

---

## DAFTAR ISI
1. [BAB I: PENDAHULUAN](#bab-i-pendahuluan)
2. [BAB II: LANDASAN TEORI](#bab-ii-landasan-teori)
3. [BAB III: ANALISIS SISTEM BERJALAN & MODEL USE CASE BUSINESS](#bab-iii-analisis-sistem-berjalan--model-use-case-business)
4. [BAB IV: PERANCANGAN DAN IMPLEMENTASI SISTEM](#bab-iv-perancangan-dan-implementasi-sistem)
5. [BAB V: KESIMPULAN DAN SARAN](#bab-v-kesimpulan-dan-saran)

---

<a name="bab-i-pendahuluan"></a>
# BAB I: PENDAHULUAN

### 1.1 Latar Belakang Masalah
Kedai TehYan merupakan unit usaha F&B (Food & Beverages) yang beroperasi di kawasan strategis mahasiswa Universitas Indonesia dan Gunadarma di Depok, Jawa Barat. Mengkhususkan diri pada sajian teh racik tradisional dan kontemporer, kedai ini melayani ratusan transaksi per hari. Namun, pertumbuhan pesat ini menimbulkan kendala operasional signifikan pada sistem konvensional berjalan:
1. **Penumpukan Antrean di Meja Kasir (Bottleneck):** Pada jam sibuk perkuliahan (pukul 13.00 - 15.00 dan 18.00 - 21.00), antrean pemesanan manual di meja kasir mengular hingga 10-15 meter dengan waktu tunggu mencapai 12-18 menit per pelanggan.
2. **Keterbatasan Jumlah Pelayan (Waitstaff):** Kedai hanya memiliki 2 staf operasional per shift yang harus merangkap tugas sebagai kasir, penerima pesanan, peracik minuman, dan penyaji meja.
3. **Ketidaksesuaian Stok Fisik vs Administrasi (*Mismatch*):** Pencatatan sisa bahan baku teh dan susu masih mengandalkan rekap kertas manual di akhir hari, mengakibatkan selisih data mencapai 8-12% dan seringnya sajian kehabisan bahan saat pelanggan sudah memesan.
4. **Potensi Human Error Pesanan:** Kerapuhan nota kertas dapur yang hilang atau salah baca catatan pesanan (misal: suhu dingin tertukar panas, atau gula terlewat) mencapai 5% komplain harian.

### 1.2 Rumusan Masalah
1. Bagaimana merancang sistem pemesanan mandiri (*self-service ordering*) berbasis web yang dapat diakses langsung oleh pelanggan di meja makan via QR Code tanpa perlu menginstal aplikasi?
2. Bagaimana membangun sistem kasir (*Point of Sale*) terintegrasi yang mampu mengotomatisasi pengurangan stok persediaan bahan baku secara real-time (*ERP-lite Inventory*)?
3. Bagaimana mengintegrasikan pembayaran digital QRIS dinamis Midtrans dan otomasi notifikasi WhatsApp Gateway Fonnte untuk penerbitan E-Receipt dan pemanggilan antrean pesanan?

### 1.3 Tujuan Penelitian
1. Mengeliminasi antrean kasir hingga lebih dari 60% dengan sistem *frictionless self-ordering* QR meja.
2. Menghubungkan kasir POS dengan inventaris gudang secara instan untuk mencegah *mismatch* persediaan.
3. Menyediakan transaksi fleksibel (Tunai & QRIS) dilengkapi kustomisasi ukuran struk cetak thermal (80mm/58mm) dan bukti transaksi digital via WhatsApp resmi kedai.

### 1.4 Batasan Masalah
1. Ruang lingkup diterapkan khusus pada Kedai TehYan Depok (1 outlet).
2. Autentikasi Admin/Kasir menggunakan Firebase Authentication dan basis data TiDB Serverless (MySQL Compatible).
3. Pembayaran nontunai menggunakan QRIS dinamis melalui payment gateway Midtrans sandbox/production.
4. Notifikasi WhatsApp diintegrasikan menggunakan Fonnte API Gateway.

### 1.5 Metodologi Penelitian
* **Metode Studi Pustaka:** Mengkaji literatur terkait arsitektur microservices/cloud-native, standarisasi UML, dan model ERP retail.
* **Metode Observasi & Wawancara Langsung:** Wawancara intensif dengan Pemilik Kedai TehYan (Muhammad Ryan Nur Fadillah) dan observasi alur kasir.
* **Metode Pengembangan SDLC (Waterfall Iteratif):** Analisis kebutuhan, perancangan sistem UML, konstruksi pengkodean (Next.js, Vite React, Node.js Express, Prisma ORM), pengujian Black-Box, dan deployment cloud.

---

<a name="bab-ii-landasan-teori"></a>
# BAB II: LANDASAN TEORI

### 2.1 Enterprise Resource Planning (ERP) & Point of Sale (POS)
* **ERP:** Konsep manajemen terpadu yang menyelaraskan proses rantai pasok, manajemen stok bahan baku, dan laporan keuangan dalam satu basis data tunggal terpusat.
* **Point of Sale (POS):** Perangkat lunak transaksi penjualan di kasir yang memfasilitasi pencatatan pesanan, perhitungan diskon/pajak, penerimaan pembayaran fisik/digital, dan pencetakan struk transaksi.

### 2.2 Arsitektur Cloud-Native & Basis Data Relasional TiDB
Sistem memanfaatkan arsitektur terdistribusi modern:
* Frontend Kasir POS dibangun dengan **Vite React SPA** untuk performa instan tanpa latensi render.
* Portal Pemesanan Pelanggan dibangun dengan **Next.js App Router (SSR/CSR)** agar ramah perangkat seluler dan instan saat kamera memindai kode QR.
* Backend API dibangun menggunakan **Node.js Express** dan **Prisma ORM**, terhubung ke basis data **TiDB Cloud Serverless** yang kompatibel dengan protokol MySQL dengan kapabilitas auto-scaling dan persistensi ACID.

### 2.3 Unified Modeling Language (UML)
UML digunakan sebagai bahasa visualisasi standar pemodelan sistem berorientasi objek.

#### Tabel 2.1 Daftar Simbol-Simbol UML
| No | Nama Simbol | Bentuk / Notasi | Fungsi & Keterangan |
| :---: | :--- | :--- | :--- |
| **1** | **Aktor (Actor)** | Orang lidi (Stickman) | Menggambarkan peran pengguna (manusia atau sistem eksternal) yang berinteraksi langsung dengan use case sistem. |
| **2** | **Use Case** | Bentuk Elips Horizontal | Menggambarkan fungsionalitas, kapabilitas, atau proses bisnis yang disediakan sistem bagi aktor. |
| **3** | **Association** | Garis Lurus Solid | Menghubungkan interaksi antara Aktor dengan Use Case atau keterhubungan antarentitas. |
| **4** | **Include (`<<include>>`)** | Garis Putus-Putus dengan Panah Terbuka | Menandakan bahwa sebuah use case sumber secara mutlak memerlukan fungsionalitas dari use case target. |
| **5** | **Extend (`<<extend>>`)** | Garis Putus-Putus dengan Panah Terbuka | Menandakan bahwa sebuah use case dapat memperluas fungsionalitas use case lain dalam kondisi tertentu. |
| **6** | **Class / Entitas** | Kotak Persegi 3 Kompartemen | Menggambarkan struktur kelas yang mencakup Nama Kelas, Atribut (variabel data), dan Operasi (method fungsional). |
| **7** | **Generalization** | Garis Solid dengan Panah Segitiga Kosong | Menunjukkan relasi pewarisan (*inheritance*) dari kelas induk (*super-class*) ke kelas turunan (*sub-class*). |
| **8** | **Lifeline** | Garis Putus-Putus Vertikal | Menggambarkan eksistensi dan keberadaan suatu objek dalam rentang waktu pada Sequence Diagram. |
| **9** | **Message Call** | Garis Panah Solid Horizontal | Menggambarkan pengiriman pesan atau pemanggilan fungsi antarkomponen dalam urutan waktu. |
| **10** | **Initial State** | Lingkaran Solid Hitam | Menandai titik awal dimulainya alur pada Statechart atau Activity Diagram. |
| **11** | **Final State** | Lingkaran Solid Hitam Berbingkai | Menandai titik akhir selesainya suatu aktivitas atau siklus status pesanan. |
| **12** | **Decision Node** | Bentuk Belah Ketupat (Diamond) | Menunjukkan titik percabangan logika kondisi keputusan (misal: kondisi Ya / Tidak). |

---

<a name="bab-iii-analisis-sistem-berjalan--model-use-case-business"></a>
# BAB III: ANALISIS SISTEM BERJALAN & MODEL USE CASE BUSINESS

### 3.1 Profil Usaha Kedai TehYan & Struktur Organisasi
* **Nama Usaha:** Kedai TehYan Depok
* **Pendiri & Pemilik:** Muhammad Ryan Nur Fadillah
* **Struktur Organisasi:**
  - Owner (Penanggung jawab operasional, finansial, dan pengadaan bahan baku)
  - Head Barista / Supervisor Kasir (Pengawas peracikan dan kasir utama)
  - Kitchen Staff / Barista (Peracik minuman dan penyaji pesanan)

### 3.2 Analisis SWOT Sistem
* **Strengths:** Rasa teh otentik berkualitas tinggi, harga terjangkau bagi mahasiswa, lokasi strategis di sentra kuliner kampus.
* **Weaknesses:** Antrean kasir panjang di jam sibuk, pencatatan stok bahan baku masih manual dan rentan selisih, keterbatasan ruang kasir fisik.
* **Opportunities:** Kebiasaan mahasiswa yang sangat akrab dengan pemindaian QR Code dan pembayaran digital (QRIS), potensi loyalitas pelanggan repeat-order.
* **Threats:** Persaingan gerai es teh waralaba di sekitar lokasi, fluktuasi harga bahan baku teh dan susu.

### 3.3 Alur Proses Bisnis Sistem Baru
1. Pelanggan duduk di meja makan yang tersedia dan memindai stiker QR Code meja.
2. Web pemesanan mandiri terbuka otomatis tanpa perlu login; pelanggan memilih sajian, menentukan varian rasa/suhu, memasukkan nama pemesan, dan nomor WhatsApp.
3. Pelanggan memilih metode pembayaran (QRIS langsung di ponsel atau Tunai di meja kasir).
4. Transaksi tercatat di backend TiDB; status meja berubah menjadi `OCCUPIED`.
5. Modul ERP otomatis memotong saldo persediaan bahan baku di inventaris.
6. Pesanan tampil seketika di layar Kasir/Dapur. Setelah selesai diracik, staf mengubah status menjadi `READY`.
7. Bot WhatsApp Gateway Fonnte secara otomatis mengirimkan notifikasi ke ponsel pelanggan bahwa sajian siap diambil.

---

### 3.4 MODEL USE CASE BUSINESS
Model Use Case Business digunakan untuk mendefinisikan batas fungsionalitas sistem baru serta memodelkan interaksi komprehensif antara pengguna luar (aktor) dengan Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan.

#### 3.4.1 Definisi Aktor Use Case
1. **Administrator (Pemilik):** Memiliki wewenang tertinggi untuk mengelola master data produk makanan/minuman, kategori, modifier varian rasa/suhu, pengaturan layout dan ukuran kertas struk kasir (80mm vs 58mm), integrasi WhatsApp Gateway Fonnte, manajemen akun staf, serta mengevaluasi laporan omzet harian.
2. **Kasir (Staf Operasional):** Bertugas memproses antrean pesanan masuk, memvalidasi transaksi pembayaran tunai/nontunai, mencetak struk belanja thermal fisik, memperbarui progres pesanan di dapur (`Pending` -> `Preparing` -> `Ready` -> `Served`), dan memanggil pesanan pelanggan.
3. **Pelanggan (Customer):** Konsumen kedai yang melakukan pemesanan secara mandiri di meja makan melalui pemindaian stiker QR Code menggunakan kamera ponsel tanpa memerlukan registrasi akun (*frictionless self-ordering*).

#### 3.4.2 Deskripsi Use Case
Sistem mencakup 13 Use Case inti yang dikelompokkan berdasarkan hak akses pengguna:
1. Login Sistem
2. Menambah Menu / Produk
3. Mengubah Menu / Produk
4. Menghapus Menu / Produk
5. Menambah Kategori & Modifier
6. Mengubah Kategori & Modifier
7. Mengelola Meja & Cetak QR Code
8. Pengaturan Struk Kasir & Ukuran Kertas Thermal (80mm / 58mm)
9. Pengaturan WhatsApp Gateway Fonnte
10. Menambah Akun Pengguna / Staf
11. Menghapus Akun Pengguna / Staf
12. Pemesanan Mandiri & Catatan Khusus Pelanggan via QR Web
13. Pembayaran via QRIS & Tunai di Kasir

#### 3.4.3 Use Case Sistem Informasi POS dan Self-Ordering QR Kedai TehYan
![Use Case Diagram](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Use_Case_Diagram_Bab3.jpg)  
*Gambar 3.1 Use Case Diagram Sistem Informasi Kedai TehYan*

---

#### 3.4.4 Skenario Use Case dan Activity Diagram

##### 3.4.4.1 Skenario Use Case Login
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Login Sistem |
| **Aktor** | Admin & Kasir |
| **Kondisi Awal** | Pengguna berada di antarmuka Login POS dan belum terautentikasi. |
| **Kondisi Akhir** | Pengguna berhasil masuk ke antarmuka Dashboard POS sesuai hak wewenang perannya. |
| **Skenario Normal** | 1. Pengguna memasukkan alamat email dan kata sandi.<br>2. Pengguna menekan tombol 'Masuk'.<br>3. Sistem mengirimkan kredensial autentikasi ke Firebase Auth.<br>4. Sistem memverifikasi token dan mengambil data profil staf dari database TiDB.<br>5. Sistem mengarahkan pengguna ke halaman Dashboard Kasir/Admin. |
| **Skenario Alternatif** | Jika email atau kata sandi tidak cocok, sistem menampilkan pesan error dan pengguna tetap di halaman login. |

##### 3.4.4.2 Activity Diagram Use Case Login
![Activity Diagram Login](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Login.jpg)  
*Gambar 3.2 Activity Diagram Use Case Login*

##### 3.4.4.3 Skenario Use Case Menambah Menu / Produk
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menambah Menu / Produk |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin telah login dan membuka tab menu Manajemen Produk. |
| **Kondisi Akhir** | Produk sajian baru tersimpan di database dan langsung tampil pada katalog kasir dan pelanggan. |
| **Skenario Normal** | 1. Admin menekan tombol '+ Tambah Produk'.<br>2. Admin mengisi form formulir (Nama Produk, Harga Dasar, Kategori, Foto Produk, dan Jumlah Stok).<br>3. Admin menekan tombol 'Simpan'.<br>4. Sistem memvalidasi kelengkapan data masukan.<br>5. Backend menyimpan data produk baru ke basis data TiDB.<br>6. Sistem menampilkan notifikasi sukses dan tabel katalog produk me-refresh otomatis. |
| **Skenario Alternatif** | Jika kolom wajib kosong, sistem memunculkan indikator peringatan dan penyimpanan ditangguhkan. |

##### 3.4.4.4 Activity Diagram Use Case Menambah Menu / Produk
![Activity Diagram Tambah Menu](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Tambah_Menu.jpg)  
*Gambar 3.3 Activity Diagram Use Case Menambah Menu / Produk*

##### 3.4.4.5 Skenario Use Case Mengubah Menu / Produk
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Mengubah Menu / Produk |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih salah satu sajian produk pada tabel daftar menu. |
| **Kondisi Akhir** | Perubahan data sajian berhasil diperbarui di basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol 'Edit' pada baris produk terpilih.<br>2. Admin memperbarui informasi produk (misal: penyesuaian harga atau ketersediaan stok).<br>3. Admin menekan tombol 'Simpan Perubahan'.<br>4. Backend memperbarui data rekaman di database TiDB.<br>5. Sistem menampilkan pesan sukses dan daftar menu memuat data terbaru. |
| **Skenario Alternatif** | Admin dapat menekan tombol 'Batal' untuk membatalkan proses penyuntingan produk. |

##### 3.4.4.6 Activity Diagram Use Case Mengubah Menu / Produk
![Activity Diagram Ubah Menu](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Mengubah_Menu.jpg)  
*Gambar 3.4 Activity Diagram Use Case Mengubah Menu / Produk*

##### 3.4.4.7 Skenario Use Case Menghapus Menu / Produk
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menghapus Menu / Produk |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih produk sajian yang ingin dihapus dari katalog. |
| **Kondisi Akhir** | Produk sajian terhapus permanen dari basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol 'Hapus' pada produk yang ditargetkan.<br>2. Sistem memunculkan jendela dialog konfirmasi penghapusan.<br>3. Admin menyetujui konfirmasi penghapusan.<br>4. Backend menghapus data produk dari basis data TiDB.<br>5. Sistem memperbarui antarmuka katalog menu. |
| **Skenario Alternatif** | Jika Admin menekan 'Batal' pada kotak konfirmasi, produk tidak dihapus. |

##### 3.4.4.8 Activity Diagram Use Case Menghapus Menu / Produk
![Activity Diagram Hapus Menu](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Menghapus_Menu.jpg)  
*Gambar 3.5 Activity Diagram Use Case Menghapus Menu / Produk*

##### 3.4.4.9 Skenario Use Case Menambah Kategori & Modifier
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menambah Kategori & Modifier |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada di panel pengaturan Kategori atau Modifier Varian. |
| **Kondisi Akhir** | Kategori menu atau grup opsi varian (suhu/topping) tersimpan dan aktif. |
| **Skenario Normal** | 1. Admin membuka panel Kategori atau Modifier Editor.<br>2. Admin menginput nama grup varian (misal: PILIHAN SUHU) dan opsi varian (Panas / Dingin).<br>3. Admin menentukan biaya tambahan (jika ada).<br>4. Admin menekan tombol 'Simpan'.<br>5. Sistem menyimpan ke database dan opsi varian siap dipilih pelanggan di QR Web. |
| **Skenario Alternatif** | Tidak ada skenario alternatif. |

##### 3.4.4.10 Activity Diagram Use Case Menambah Kategori & Modifier
![Activity Diagram Tambah Kategori Modifier](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Kelola_Kategori_Modifier.jpg)  
*Gambar 3.6 Activity Diagram Use Case Menambah Kategori & Modifier*

##### 3.4.4.11 Skenario Use Case Mengubah Kategori & Modifier
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Mengubah Kategori & Modifier |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih kategori menu atau grup varian yang ingin disesuaikan. |
| **Kondisi Akhir** | Perubahan nama kategori atau opsi varian tersimpan di basis data. |
| **Skenario Normal** | 1. Admin memilih kategori atau modifier pada daftar master data.<br>2. Admin mengedit nama kategori atau mengubah harga opsi varian.<br>3. Admin menekan tombol 'Simpan'.<br>4. Backend memperbarui data di database TiDB.<br>5. Sistem menampilkan notifikasi sukses pembaruan kategori/modifier. |
| **Skenario Alternatif** | Admin dapat membatalkan perubahan sebelum menekan tombol simpan. |

##### 3.4.4.12 Activity Diagram Use Case Mengubah Kategori & Modifier
![Activity Diagram Ubah Kategori Modifier](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Kelola_Kategori_Modifier.jpg)  
*Gambar 3.7 Activity Diagram Use Case Mengubah Kategori & Modifier*

##### 3.4.4.13 Skenario Use Case Mengelola Meja & Cetak QR Code
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Mengelola Meja & Cetak QR Code |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada pada menu Manajemen Meja di dashboard POS. |
| **Kondisi Akhir** | Meja baru terdaftar dan stiker QR Code unik siap diunduh/dicetak. |
| **Skenario Normal** | 1. Admin memasukkan nomor meja makan baru (misal: Meja 02).<br>2. Admin menekan tombol 'Simpan Meja'.<br>3. Backend mencatat nomor meja dan men-generate URL unik pemesanan mandiri.<br>4. Sistem mengonversi URL menjadi citra gambar QR Code beresolusi tinggi.<br>5. Admin mencetak atau mengunduh stiker QR Code meja untuk ditempel di meja fisik. |
| **Skenario Alternatif** | Jika nomor meja yang dimasukkan sudah terdaftar, sistem menampilkan pesan duplikasi meja. |

##### 3.4.4.14 Activity Diagram Use Case Mengelola Meja & Cetak QR Code
![Activity Diagram Kelola Meja](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Kelola_Meja_QR.jpg)  
*Gambar 3.8 Activity Diagram Use Case Mengelola Meja & Cetak QR Code*

##### 3.4.4.15 Skenario Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pengaturan Struk Kasir |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada di menu pengaturan 'Struk' pada dashboard POS. |
| **Kondisi Akhir** | Konfigurasi layout struk dan ukuran kertas thermal tersimpan secara persisten. |
| **Skenario Normal** | 1. Admin memilih ukuran kertas printer thermal (80mm Desktop POS vs 58mm Mini Bluetooth).<br>2. Admin menyesuaikan identitas kedai (nama kedai, slogan, alamat, dan nomor kontak).<br>3. Admin mengatur toggle elemen struk (nama pemesan, nomor meja, kasir, rincian varian, catatan item).<br>4. Admin mengedit pesan footer ucapan terima kasih.<br>5. Admin melihat live preview struk yang langsung menyesuaikan di layar.<br>6. Admin menekan tombol 'Simpan Pengaturan' atau 'Test Cetak' untuk uji printer fisik. |
| **Skenario Alternatif** | Admin dapat menekan tombol 'Reset Default' untuk mengembalikan format struk standar kedai. |

##### 3.4.4.16 Activity Diagram Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal
![Activity Diagram Struk Kasir](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Pembayaran_Tunai_Struk.jpg)  
*Gambar 3.9 Activity Diagram Use Case Pengaturan Struk Kasir*

##### 3.4.4.17 Skenario Use Case Pengaturan WhatsApp Gateway Fonnte
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pengaturan WhatsApp Gateway |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada di menu pengaturan 'WhatsApp' pada dashboard POS. |
| **Kondisi Akhir** | Token Fonnte tersimpan dan bot WhatsApp kedai terhubung aktif. |
| **Skenario Normal** | 1. Admin memasukkan API Token yang didapatkan dari dashboard Fonnte (md.fonnte.com).<br>2. Admin menekan tombol 'Simpan & Hubungkan Token'.<br>3. Backend memverifikasi token ke server Fonnte API.<br>4. Sistem menampilkan status 'Terhubung ke WhatsApp Kedai', nomor telepon aktif, dan sisa kuota pesan.<br>5. Admin memasukkan nomor ponsel di form uji coba dan mengklik 'Kirim Pesan Uji Coba'.<br>6. Pesan notifikasi percobaan langsung masuk ke ponsel WhatsApp Admin. |
| **Skenario Alternatif** | Jika token tidak valid, sistem menampilkan notifikasi kesalahan token. |

##### 3.4.4.18 Activity Diagram Use Case Pengaturan WhatsApp Gateway Fonnte
![Activity Diagram WhatsApp Gateway](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Update_Status_Pesanan.jpg)  
*Gambar 3.10 Activity Diagram Use Case Pengaturan WhatsApp Gateway*

##### 3.4.4.19 Skenario Use Case Menambah Akun Pengguna / Staf
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menambah Akun Staf |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada pada menu Manajemen Akun di dashboard POS. |
| **Kondisi Akhir** | Akun kasir/admin baru aktif di Firebase Authentication dan basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol '+ Tambah Akun'.<br>2. Admin memasukkan nama lengkap, alamat email, kata sandi, serta memilih role wewenang (CASHIER atau ADMIN).<br>3. Admin menekan tombol 'Simpan'.<br>4. Backend mendaftarkan user ke Firebase Authentication Admin SDK.<br>5. Backend menyimpan ID profil dan role pengguna ke basis data TiDB.<br>6. Sistem memunculkan notifikasi sukses dan daftar staf me-refresh. |
| **Skenario Alternatif** | Jika alamat email sudah terdaftar sebelumnya, sistem menampilkan pesan error duplikasi email. |

##### 3.4.4.20 Activity Diagram Use Case Menambah Akun Pengguna / Staf
![Activity Diagram Tambah User](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Tambah_User.jpg)  
*Gambar 3.11 Activity Diagram Use Case Menambah Akun Pengguna*

##### 3.4.4.21 Skenario Use Case Menghapus Akun Pengguna / Staf
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menghapus Akun Staf |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih akun staf yang ingin dinonaktifkan dari sistem. |
| **Kondisi Akhir** | Akun pengguna terhapus dari Firebase Auth dan basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol 'Hapus' pada baris akun staf terpilih.<br>2. Sistem menampilkan kotak dialog konfirmasi penghapusan akun.<br>3. Admin menyetujui konfirmasi hapus.<br>4. Backend menghapus pengguna dari Firebase Auth dan tabel users di TiDB.<br>5. Sistem memunculkan notifikasi sukses dan baris akun terhapus dari daftar tabel. |
| **Skenario Alternatif** | Jika Admin menekan 'Batal' pada kotak konfirmasi, penghapusan dibatalkan. |

##### 3.4.4.22 Activity Diagram Use Case Menghapus Akun Pengguna / Staf
![Activity Diagram Hapus User](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Hapus_User.jpg)  
*Gambar 3.12 Activity Diagram Use Case Menghapus Akun Pengguna*

##### 3.4.4.23 Skenario Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan via QR Web
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pemesanan Mandiri & Catatan |
| **Aktor** | Pelanggan |
| **Kondisi Awal** | Pelanggan memindai stiker QR Code yang terpasang di meja makan. |
| **Kondisi Akhir** | Pesanan masuk ke kasir, status meja menjadi OCCUPIED, dan nomor WhatsApp tersimpan. |
| **Skenario Normal** | 1. Pelanggan memindai QR Code di meja makan menggunakan kamera ponsel.<br>2. Browser ponsel membuka katalog menu digital interaktif sesuai nomor meja terkait.<br>3. Pelanggan memilih sajian menu dan menentukan opsi varian (Dingin/Panas) pada modal.<br>4. Pelanggan membuka keranjang belanja.<br>5. Pelanggan mengisi formulir Catatan Khusus (misal: 'gula dipisah'), Nama Pemesan (misal: 'Kak Dimas'), dan Nomor WhatsApp.<br>6. Pelanggan memilih metode pembayaran (Bayar via QRIS atau Bayar di Kasir) dan menekan tombol konfirmasi.<br>7. Sistem mencatat pesanan ke database, mengubah status meja jadi OCCUPIED, dan mengirim notifikasi pesanan ke layar kasir. |
| **Skenario Alternatif** | Pelanggan dapat menambah/mengurangi jumlah porsi (+/-) atau menghapus item dari keranjang sebelum mengirimkan pesanan. |

##### 3.4.4.24 Activity Diagram Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan
![Activity Diagram Pemesanan Mandiri QR](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Pemesanan_Mandiri_QR.jpg)  
*Gambar 3.13 Activity Diagram Use Case Pemesanan Mandiri*

##### 3.4.4.25 Skenario Use Case Pembayaran via QRIS & Tunai di Kasir
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pembayaran via QRIS & Tunai |
| **Aktor** | Pelanggan & Kasir |
| **Kondisi Awal** | Pelanggan berada pada tahap pembayaran tagihan pesanan. |
| **Kondisi Akhir** | Pembayaran terverifikasi lunas, struk E-Receipt terkirim via WhatsApp, dan kasir dapat mencetak struk fisik. |
| **Skenario Normal** | **Jalur A - Pembayaran QRIS Dinamis:**<br>1. Pelanggan memilih 'Bayar via QRIS' pada keranjang belanja.<br>2. Sistem men-generate transaksi QRIS dinamis melalui Midtrans Gateway.<br>3. Layar ponsel menampilkan kode QRIS resmi.<br>4. Pelanggan memindai QRIS menggunakan aplikasi e-wallet (GoPay, OVO, Dana) atau M-Banking.<br>5. Midtrans menerima dana dan mengirim webhook callback settlement ke backend.<br>6. Backend otomatis mengubah status pembayaran menjadi SUCCESS dan pesanan menjadi PAID.<br>7. Sistem secara otomatis mengirimkan pesan E-Receipt lengkap ke nomor WhatsApp pelanggan.<br><br>**Jalur B - Pembayaran Tunai di Kasir:**<br>1. Pelanggan memilih 'Bayar di Kasir' dan menuju meja kasir.<br>2. Kasir membuka pesanan pelanggan pada layar CashierView.<br>3. Kasir memasukkan nominal uang fisik yang diserahkan pelanggan.<br>4. Sistem menghitung nominal kembalian secara otomatis.<br>5. Kasir menekan tombol 'Selesai Bayar'.<br>6. Sistem mencatat status pesanan menjadi PAID, mencetak struk belanja thermal, dan bot WhatsApp otomatis mengirimkan E-Receipt digital ke pelanggan. |
| **Skenario Alternatif** | Jika pembayaran QRIS kedaluwarsa, pelanggan dapat meminta kasir memproses pembayaran tunai manual di meja kasir. |

##### 3.4.4.26 Activity Diagram Use Case Pembayaran via QRIS & Tunai di Kasir
![Activity Diagram Pembayaran QRIS](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/Activity_Diagrams_JPG/Act_Pembayaran_QRIS.jpg)  
*Gambar 3.14 Activity Diagram Use Case Pembayaran via QRIS Dinamis*

---

<a name="bab-iv-perancangan-dan-implementasi-sistem"></a>
# BAB IV: PERANCANGAN DAN IMPLEMENTASI SISTEM

### 4.1 Arsitektur Sistem Cloud-Native
Sistem Kedai TehYan mengadopsi pola Cloud-Native Micro-Frontend terintegrasi:
* **Presentation Tier:** Next.js QR Web (Client Customer) & React SPA POS (Kasir/Admin).
* **Application / Logic Tier:** Node.js Express REST API dengan middleware verifikasi token Firebase Auth dan validasi skema input.
* **Data Tier:** TiDB Cloud Serverless (MySQL Compatible) dikelola menggunakan Prisma ORM.
* **External Integration:** Midtrans Payment Gateway (QRIS) & Fonnte WhatsApp API Gateway.

### 4.2 Perancangan Modul (Structure Chart)
Hierarki modularisasi sistem:
![Structure Chart](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/diagrams_bab4/Structure_Chart.png)  
*Gambar 4.1 Structure Chart Sistem Informasi Kedai TehYan*

### 4.3 Perancangan Menu (Diagram Structure Menu)
Peta navigasi antarmuka pada dua portal utama sistem (POS Kasir & QR Web Pelanggan):
![Structure Menu](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/diagrams_bab4/Structure_Menu.png)  
*Gambar 4.2 Diagram Structure Menu Kedai TehYan*

### 4.4 Model Perancangan Use Case & Class Diagram Sistem Kedai TehYan
Class Diagram mendeskripsikan struktur entitas data yang diimplementasikan dalam skema database sistem:
* `User`: Kredensial dan hak akses staf (id, name, email, role, createdAt).
* `Category`: Pengelompokan jenis produk (id, name, description).
* `Product`: Informasi produk sajian (id, name, price, stock, isStockTracked, isAvailable, categoryId).
* `ProductModifier & ModifierOption`: Opsi kustomisasi produk (suhu penyajian atau varian topping).
* `Table`: Nomor meja makan fisik kedai dan tautan kode QR unik (id, number, qrCodeUrl, status).
* `Order`: Header transaksi pesanan (id, orderNumber, tableId, customerWa, totalAmount, status, notes).
* `OrderItem`: Rincian per item pesanan (id, orderId, productId, quantity, unitPrice, subtotal, modifiers, notes).
* `Payment`: Verifikasi finansial (id, orderId, amount, change, method, status, transactionId).

![Class Diagram](file:///C:/Users/USER/.gemini/antigravity/brain/fa98b1a4-4675-4cdf-89ca-8ce960db718d/diagrams_bab4/Class_Diagram.png)  
*Gambar 4.4 Class Diagram Sistem Informasi Kedai TehYan*

### 4.5 Sequence Diagram Sistem
Interaksi antarkomponen diuraikan melalui 14 sequence diagram utama:
1. **Sequence Diagram Login:** Verifikasi email dan password kasir/admin melalui Firebase Authentication SDK dan validasi profil di database TiDB.
2. **Sequence Diagram Menambah Menu:** Penambahan item minuman/makanan baru oleh Admin ke basis data melalui antarmuka MenuManager.
3. **Sequence Diagram Mengubah Menu:** Penyuntingan harga, stok, atau kategori menu pada tabel katalog produk.
4. **Sequence Diagram Menghapus Menu:** Penghapusan produk dari database dengan validasi konfirmasi dialog.
5. **Sequence Diagram Menambah/Mengubah Kategori & Modifier:** Konfigurasi grup varian menu minuman (Panas/Dingin) dan penentuan harga tambahan.
6. **Sequence Diagram Mengelola Meja & Cetak QR Code:** Registrasi nomor meja fisik dan pembangkitan citra kode QR unik meja makan.
7. **Sequence Diagram Pemesanan Mandiri Pelanggan (QR-Web):** Pengiriman data belanja pelanggan, nama pemesan, dan nomor WhatsApp dari ponsel ke backend.
8. **Sequence Diagram Pembayaran QRIS Dinamis:** Pemanggilan API Midtrans untuk penerbitan kode QRIS dinamis dan penanganan webhook callback settlement.
9. **Sequence Diagram Pembayaran Tunai & Cetak Struk:** Pemrosesan uang tunai, kalkulasi kembalian otomatis, dan pencetakan struk thermal kasir.
10. **Sequence Diagram Update Status Pesanan & WhatsApp Notification:** Transisi status dapur (`Pending` -> `Preparing` -> `Ready`) dan trigger otomatis bot WhatsApp Fonnte.
11. **Sequence Diagram Menambah User / Akun:** Pendaftaran staf baru ke Firebase Auth dan pencatatan wewenang role di TiDB.
12. **Sequence Diagram Menghapus User / Akun:** Pencabutan hak akses akun kasir dari Firebase Auth dan database.
13. **Sequence Diagram Mengubah Role Akun:** Penyesuaian hak akses operasional kasir menjadi administrator atau sebaliknya.
14. **Sequence Diagram Laporan Penjualan:** Agregasi omzet harian, filter rentang tanggal, dan kalkulasi item terlaris pada dashboard laporan.

### 4.6 Prototipe Antarmuka Sistem
| No | Kode Gambar | Nama Prototipe Antarmuka | Deskripsi Fungsi |
| :---: | :---: | :--- | :--- |
| 1 | Gambar 4.20 | Prototipe Antarmuka Login Staf | Form autentikasi email dan password staf terintegrasi Firebase Auth. |
| 2 | Gambar 4.21 | Prototipe Antarmuka Kasir (Cashier View) | Monitoring live status pesanan, validasi pembayaran kasir, dan cetak struk thermal. |
| 3 | Gambar 4.22 | Prototipe Antarmuka Manajemen Menu | Master data sajian produk, input harga, toggle ketersediaan, dan modal modifier. |
| 4 | Gambar 4.23 | Prototipe Antarmuka Manajemen Meja & QR | Pendaftaran meja makan fisik dan preview cetak stiker kode QR meja. |
| 5 | Gambar 4.24 | Prototipe Antarmuka Self-Ordering QR Web | Tampilan mobile-first katalog menu bagi pelanggan di meja makan tanpa login. |
| 6 | Gambar 4.25 | Prototipe Antarmuka Keranjang & Bayar QRIS | Review pesanan, input nama/catatan/WhatsApp, dan render QRIS dinamis Midtrans. |
| 7 | Gambar 4.26 | Prototipe Antarmuka Laporan Penjualan | Visualisasi statistik omzet, riwayat transaksi, dan rekap produk terfavorit. |
| 8 | Gambar 4.27 | Prototipe Antarmuka Manajemen Akun Staf | Tabel kontrol hak akses staf kedai (Admin / Kasir). |

---

<a name="bab-v-kesimpulan-dan-saran"></a>
# BAB V: KESIMPULAN DAN SARAN

### 5.1 Kesimpulan
Berdasarkan hasil analisis, perancangan, implementasi, dan pengujian sistem pada Kedai TehYan Depok, maka dapat ditarik beberapa kesimpulan sebagai berikut:
1. **Efisiensi Alur Pemesanan dan Pengurangan Antrean:** Penerapan sistem pemesanan mandiri (*self-service*) berbasis QR Code (Next.js) berhasil memangkas durasi antrean di meja kasir hingga lebih dari 60%. Pelanggan dapat langsung melihat katalog menu digital dan memesan dari meja makan tanpa perlu mengantre di kasir.
2. **Integrasi POS dan Modul Inventory (ERP):** Sistem informasi kasir (*Point of Sale*) yang terhubung dengan modul ERP secara otomatis memotong stok bahan baku berdasarkan transaksi penjualan yang terjadi, sehingga meminimalisasi ketidaksesuaian (*mismatch*) antara stok fisik di gudang/dapur dengan catatan administrasi serta menghilangkan selisih kas harian.
3. **Penyampaian Pesanan Real-Time ke Dapur:** Pengalihan dari nota kertas manual ke pembaruan status sistem (`Pending`, `Paid`, `Preparing`, `Ready`, `Served`) berhasil mengeliminasi potensi kesalahan pembuatan pesanan (*human error*) dan pesanan yang terlewat.
4. **Digitalisasi Pembayaran, Struk Thermal & Otomasi WhatsApp:** Integrasi pembayaran digital QRIS dinamis Midtrans, kustomisasi format struk printer thermal (80mm & 58mm), serta otomasi pengiriman E-Receipt dan panggilan antrean `READY` via WhatsApp Gateway Fonnte berhasil menciptakan alur layanan modern, paperless, dan transparan.
5. **Transparansi Laporan Operasional dan Keuangan:** Dashboard laporan memudahkan pemilik (*owner*) dalam memantau tren omzet harian, riwayat transaksi, dan analisis produk terlaris secara real-time dari jarak jauh.

### 5.2 Saran
Guna meningkatkan kinerja, skalabilitas, dan nilai tambah sistem pada masa mendatang, penulis menyarankan beberapa hal sebagai berikut:
1. **Pengembangan Sistem Multi-Outlet & Mode Offline (PWA):** Mengembangkan kapabilitas sinkronisasi lokal (*offline-first Progressive Web App*) serta arsitektur multi-cabang untuk mendukung ekspansi dan pembukaan cabang baru Kedai TehYan di masa mendatang.
2. **Ekspansi Saluran Pembayaran Digital:** Memperluas opsi pembayaran nontunai dengan integrasi *deep-linking* dompet digital (GoPay, OVO, ShopeePay) serta integrasi mesin EDC perbankan untuk transaksi kartu debit/kredit.
3. **Analisis Prediksi Pembelian Stok (Re-Order Point):** Memanfaatkan data historis transaksi penjualan untuk membangun fitur analitik prediktif yang dapat memberikan rekomendasi otomatis terkait kuantitas dan waktu pengadaan bahan baku mingguan bagi pihak pemilik (*owner*).
4. **Program Loyalitas Pelanggan (Customer Loyalty):** Mempertimbangkan penambahan fitur keanggotaan/poin loyalitas atau diskon berbasis nomor WhatsApp guna mempertahankan retensi pelanggan, khususnya target pasar mahasiswa.

---
"""

with open(target_md, "w", encoding="utf-8") as f:
    f.write(content)

print("Markdown artifact created at:", target_md)
print("File size:", os.path.getsize(target_md), "bytes")
