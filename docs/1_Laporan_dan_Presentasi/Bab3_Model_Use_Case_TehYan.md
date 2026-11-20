# BAB III: ANALISIS SISTEM BERJALAN DAN MODEL SISTEM BARU

---

## 3.4 MODEL USE CASE BUSINESS
Model Use Case Business digunakan untuk mendefinisikan batas fungsionalitas sistem baru serta memodelkan interaksi antara pengguna luar (aktor) dengan Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan.

### 3.4.1 Definisi Aktor Use Case
Aktor yang berinteraksi dengan sistem terdiri dari 3 pihak utama:
1. **Administrator (Pemilik):** Memiliki hak akses penuh untuk mengelola master data produk, kategori, varian/modifier, registrasi meja dan cetak stiker QR Code, kustomisasi struk kasir, integrasi WhatsApp Gateway Fonnte, manajemen akun staf, serta mengevaluasi laporan rekap penjualan kedai.
2. **Kasir (Staf Operasional):** Bertugas memproses antrean pesanan masuk, memvalidasi transaksi pembayaran tunai/nontunai, mencetak struk bukti bayar thermal, memperbarui progres racikan pesanan di dapur (*preparing* -> *ready* -> *served*), dan memanggil pesanan pelanggan.
3. **Pelanggan (Customer):** Konsumen kedai yang memesan secara mandiri di meja makan melalui pemindaian stiker QR Code menggunakan kamera ponsel tanpa memerlukan registrasi akun (*frictionless order*).

---

### 3.4.2 Deskripsi Use Case
Sistem mencakup fungsionalitas inti yang dikelompokkan berdasarkan hak akses pengguna:
1. **Login Sistem:** Memverifikasi identitas pengguna (Admin dan Kasir) menggunakan Firebase Authentication.
2. **Menambah Menu / Produk:** Menambah produk sajian minuman atau makanan baru ke dalam katalog sistem.
3. **Mengubah Menu / Produk:** Mengubah harga dasar, nama produk, status ketersediaan stok, deskripsi, atau foto produk.
4. **Menghapus Menu / Produk:** Menghapus sajian yang sudah tidak dijual dari katalog menu kedai.
5. **Menambah Kategori & Modifier:** Mengelompokkan menu dan menambahkan opsi kustomisasi varian (Dingin/Panas, level manis, topping).
6. **Mengubah Kategori & Modifier:** Menyunting nama kategori menu atau konfigurasi opsi modifier varian.
7. **Mengelola Meja & Cetak QR Code:** Mendaftarkan nomor meja makan dan men-generate gambar kode QR unik untuk stiker meja.
8. **Pengaturan Struk Kasir & Ukuran Kertas Thermal:** Mengatur ukuran kertas thermal (80mm vs 58mm), identitas kedai, dan toggle elemen struk.
9. **Pengaturan WhatsApp Gateway Fonnte:** Menghubungkan nomor WhatsApp resmi kedai via Fonnte API untuk pengiriman E-Receipt dan notifikasi pesanan otomatis.
10. **Menambah Akun Pengguna / Staf:** Mendaftarkan akun kasir atau administrator baru ke Firebase Auth dan basis data.
11. **Menghapus Akun Pengguna / Staf:** Menghapus atau mencabut akses akun staf dari sistem.
12. **Pemesanan Mandiri & Catatan Khusus Pelanggan (QR-Web):** Pelanggan memilih sajian, memasukkan nama pemesan, catatan khusus, dan mengirimkan pesanan via QR Web.
13. **Pembayaran via QRIS & Tunai di Kasir:** Pelanggan membayar tagihan secara nontunai menggunakan QRIS dinamis Midtrans atau pembayaran tunai di kasir.

---

### 3.4.3 Use Case Sistem Informasi POS dan Self-Ordering QR Kedai TehYan
Berikut adalah diagram Use Case yang memetakan hubungan antara ketiga aktor dengan fungsi-fungsi sistem:

```mermaid
graph LR
    subgraph Aktor
        Admin["Admin / Pemilik"]
        Kasir["Staf Kasir"]
        Pelanggan["Pelanggan Kedai"]
    end

    subgraph "SISTEM INFORMASI POS & SELF-ORDERING TEHYAN"
        UC1(["3.4.4.1 Login Sistem"])
        UC2(["3.4.4.3 Menambah Menu / Produk"])
        UC3(["3.4.4.5 Mengubah Menu / Produk"])
        UC4(["3.4.4.7 Menghapus Menu / Produk"])
        UC5(["3.4.4.9 Menambah Kategori & Modifier"])
        UC6(["3.4.4.11 Mengubah Kategori & Modifier"])
        UC7(["3.4.4.13 Mengelola Meja & Cetak QR Code"])
        UC8(["3.4.4.15 Pengaturan Struk Kasir & Ukuran Kertas"])
        UC9(["3.4.4.17 Pengaturan WhatsApp Gateway Fonnte"])
        UC10(["3.4.4.19 Menambah Akun Pengguna / Staf"])
        UC11(["3.4.4.21 Menghapus Akun Pengguna / Staf"])
        UC12(["3.4.4.23 Pemesanan Mandiri & Catatan Khusus via QR-Web"])
        UC13(["3.4.4.25 Pembayaran via QRIS & Tunai di Kasir"])
    end

    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4
    Admin --> UC5
    Admin --> UC6
    Admin --> UC7
    Admin --> UC8
    Admin --> UC9
    Admin --> UC10
    Admin --> UC11

    Kasir --> UC1
    Kasir --> UC13

    Pelanggan --> UC12
    Pelanggan --> UC13
```
*Gambar 3.1 Use Case Diagram Sistem Informasi Kedai TehYan*

---

### 3.4.4 Skenario Use Case dan Activity Diagram

#### 3.4.4.1 Skenario Use Case Login
| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Login Sistem |
| **Aktor** | Admin & Kasir |
| **Kondisi Awal** | Pengguna berada di halaman Login POS dan belum terautentikasi. |
| **Kondisi Akhir** | Pengguna berhasil masuk ke antarmuka Dashboard POS sesuai hak wewenang perannya. |
| **Skenario Normal** | 1. Pengguna memasukkan alamat email dan kata sandi.<br/>2. Pengguna menekan tombol "Masuk".<br/>3. Sistem mengirimkan kredensial autentikasi ke Firebase Auth.<br/>4. Sistem memverifikasi token dan mengambil data profil staf dari database TiDB.<br/>5. Sistem mengarahkan pengguna ke halaman Dashboard Kasir/Admin. |
| **Skenario Alternatif** | Jika email atau kata sandi tidak cocok, sistem menampilkan pesan error dan pengguna tetap di halaman login. |

#### 3.4.4.2 Activity Diagram Use Case Login
```mermaid
graph TD
    A(["Mulai"]) --> B["Pengguna Buka Halaman Login POS"]
    B --> C["Masukkan Email dan Password"]
    C --> D["Klik Tombol Masuk"]
    D --> E["Sistem Kirim Kredensial ke Firebase Auth"]
    E --> F{"Kredensial Valid?"}
    F -->|Tidak| G["Tampilkan Pesan Error / Sandi Salah"]
    G --> C
    F -->|Ya| H["Firebase Kembalikan ID Token JWT"]
    H --> I["Backend Verifikasi Token dan Ambil Role Staf"]
    I --> J["Masuk ke Halaman Utama Dashboard POS"]
    J --> K(["Selesai"])
```
*Gambar 3.2 Activity Diagram Use Case Login*

---

#### 3.4.4.3 Skenario Use Case Menambah Menu / Produk
*(Disesuaikan dari Template: Menambah Page)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menambah Menu / Produk |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin telah login dan membuka tab menu Manajemen Produk. |
| **Kondisi Akhir** | Produk sajian baru tersimpan di database dan langsung tampil pada katalog kasir dan pelanggan. |
| **Skenario Normal** | 1. Admin menekan tombol "+ Tambah Produk".<br/>2. Admin mengisi form formulir (Nama Produk, Harga Dasar, Kategori, Foto Produk, dan Jumlah Stok).<br/>3. Admin menekan tombol "Simpan".<br/>4. Sistem memvalidasi kelengkapan data masukan.<br/>5. Backend menyimpan data produk baru ke basis data TiDB.<br/>6. Sistem menampilkan notifikasi sukses dan tabel katalog produk me-refresh otomatis. |
| **Skenario Alternatif** | Jika kolom wajib kosong, sistem memunculkan indikator peringatan dan penyimpanan ditangguhkan. |

#### 3.4.4.4 Activity Diagram Use Case Menambah Menu / Produk
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Produk"]
    B --> C["Klik Tombol + Tambah Produk"]
    C --> D["Isi Nama, Harga Dasar, Kategori, Foto, dan Stok"]
    D --> E["Klik Tombol Simpan"]
    E --> F{"Validasi Data Input?"}
    F -->|Tidak Lengkap| G["Tampilkan Peringatan Field Wajib Diisi"]
    G --> D
    F -->|Lengkap| H["Backend Simpan Data ke Database TiDB"]
    H --> I["Tampilkan Notifikasi Toast Produk Berhasil Ditambah"]
    I --> J["Katalog Produk Me-refresh Otomatis"]
    J --> K(["Selesai"])
```
*Gambar 3.3 Activity Diagram Use Case Menambah Menu / Produk*

---

#### 3.4.4.5 Skenario Use Case Mengubah Menu / Produk
*(Disesuaikan dari Template: Mengubah Page)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Mengubah Menu / Produk |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih salah satu sajian produk pada tabel daftar menu. |
| **Kondisi Akhir** | Perubahan data sajian berhasil diperbarui di basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol "Edit" pada baris produk terpilih.<br/>2. Admin memperbarui informasi produk (misal: penyesuaian harga atau ketersediaan stok).<br/>3. Admin menekan tombol "Simpan Perubahan".<br/>4. Backend memperbarui data rekaman di database TiDB.<br/>5. Sistem menampilkan pesan sukses dan daftar menu memuat data terbaru. |
| **Skenario Alternatif** | Admin dapat menekan tombol "Batal" untuk membatalkan proses penyuntingan produk. |

#### 3.4.4.6 Activity Diagram Use Case Mengubah Menu / Produk
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Produk"]
    B --> C["Pilih Produk dan Klik Tombol Edit"]
    C --> D["Ubah Nama, Harga, atau Status Stok"]
    D --> E["Klik Tombol Simpan Perubahan"]
    E --> F["Backend Update Record di Database TiDB"]
    F --> G["Tampilkan Pesan Sukses Produk Diperbarui"]
    G --> H["Tampilan Tabel Menampilkan Data Terbaru"]
    H --> I(["Selesai"])
```
*Gambar 3.4 Activity Diagram Use Case Mengubah Menu / Produk*

---

#### 3.4.4.7 Skenario Use Case Menghapus Menu / Produk
*(Disesuaikan dari Template: Menghapus Page)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menghapus Menu / Produk |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih produk sajian yang ingin dihapus dari katalog. |
| **Kondisi Akhir** | Produk sajian terhapus permanen dari basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol "Hapus" pada produk yang ditargetkan.<br/>2. Sistem memunculkan jendela dialog konfirmasi penghapusan.<br/>3. Admin menyetujui konfirmasi penghapusan.<br/>4. Backend menghapus data produk dari basis data TiDB.<br/>5. Sistem memperbarui antarmuka katalog menu. |
| **Skenario Alternatif** | Jika Admin menekan "Batal" pada kotak konfirmasi, produk tidak dihapus. |

#### 3.4.4.8 Activity Diagram Use Case Menghapus Menu / Produk
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Produk"]
    B --> C["Pilih Produk dan Klik Tombol Hapus"]
    C --> D["Muncul Dialog Konfirmasi Hapus"]
    D --> E{"Konfirmasi Hapus?"}
    E -->|Batal| F["Tutup Dialog Konfirmasi"]
    F --> B
    E -->|Ya| G["Backend Menghapus Produk dari Database"]
    G --> H["Tampilkan Notifikasi Produk Berhasil Dihapus"]
    H --> I["Produk Hilang dari Tabel Katalog"]
    I --> J(["Selesai"])
```
*Gambar 3.5 Activity Diagram Use Case Menghapus Menu / Produk*

---

#### 3.4.4.9 Skenario Use Case Menambah Kategori & Modifier
*(Disesuaikan dari Template: Menambah Link)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menambah Kategori & Modifier |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada di panel pengaturan Kategori atau Modifier Varian. |
| **Kondisi Akhir** | Kategori menu atau grup opsi varian (suhu/topping) tersimpan dan aktif. |
| **Skenario Normal** | 1. Admin membuka panel Kategori atau Modifier Editor.<br/>2. Admin menginput nama grup varian (misal: PILIHAN SUHU) dan opsi varian (Panas / Dingin).<br/>3. Admin menentukan biaya tambahan (jika ada).<br/>4. Admin menekan tombol "Simpan".<br/>5. Sistem menyimpan ke database dan opsi varian siap dipilih pelanggan di QR Web. |
| **Skenario Alternatif** | Tidak ada skenario alternatif. |

#### 3.4.4.10 Activity Diagram Use Case Menambah Kategori & Modifier
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Panel Kategori atau Modifier"]
    B --> C["Input Nama Kategori atau Grup Varian Suhu"]
    C --> D["Atur Pilihan Opsi Misal Panas / Dingin dan Biaya"]
    D --> E["Klik Tombol Simpan"]
    E --> F["Backend Menyimpan ke Tabel Kategori dan Modifier"]
    F --> G["Varian Muncul pada Modal Pemilihan Menu Pelanggan"]
    G --> H(["Selesai"])
```
*Gambar 3.6 Activity Diagram Use Case Menambah Kategori & Modifier*

---

#### 3.4.4.11 Skenario Use Case Mengubah Kategori & Modifier
*(Disesuaikan dari Template: Mengubah / Menghapus Link)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Mengubah Kategori & Modifier |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih kategori menu atau grup varian yang ingin disesuaikan. |
| **Kondisi Akhir** | Perubahan nama kategori atau opsi varian tersimpan di basis data. |
| **Skenario Normal** | 1. Admin memilih kategori atau modifier pada daftar master data.<br/>2. Admin mengedit nama kategori atau mengubah harga opsi varian.<br/>3. Admin menekan tombol "Simpan".<br/>4. Backend memperbarui data di database TiDB.<br/>5. Sistem menampilkan notifikasi sukses pembaruan kategori/modifier. |
| **Skenario Alternatif** | Admin dapat membatalkan perubahan sebelum menekan tombol simpan. |

#### 3.4.4.12 Activity Diagram Use Case Mengubah Kategori & Modifier
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Panel Kategori / Modifier"]
    B --> C["Pilih Kategori atau Modifier yang Akan Diedit"]
    C --> D["Ubah Nama Kategori atau Pilihan Opsi Varian"]
    D --> E["Klik Tombol Simpan Perubahan"]
    E --> F["Backend Memperbarui Rekaman di Database"]
    F --> G["Tampilkan Notifikasi Perubahan Berhasil"]
    G --> H(["Selesai"])
```
*Gambar 3.7 Activity Diagram Use Case Mengubah Kategori & Modifier*

---

#### 3.4.4.13 Skenario Use Case Mengelola Meja & Cetak QR Code
*(Disesuaikan dari Template: Mengubah Link Meja)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Mengelola Meja & Cetak QR Code |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada pada menu Manajemen Meja di dashboard POS. |
| **Kondisi Akhir** | Meja baru terdaftar dan stiker QR Code unik siap diunduh/dicetak. |
| **Skenario Normal** | 1. Admin memasukkan nomor meja makan baru (misal: Meja 02).<br/>2. Admin menekan tombol "Simpan Meja".<br/>3. Backend mencatat nomor meja dan men-generate URL unik pemesanan mandiri.<br/>4. Sistem mengonversi URL menjadi citra gambar QR Code beresolusi tinggi.<br/>5. Admin mencetak atau mengunduh stiker QR Code meja untuk ditempel di meja fisik. |
| **Skenario Alternatif** | Jika nomor meja yang dimasukkan sudah terdaftar, sistem menampilkan pesan duplikasi meja. |

#### 3.4.4.14 Activity Diagram Use Case Mengelola Meja & Cetak QR Code
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Meja"]
    B --> C["Input Nomor Meja Baru Misal Meja 02"]
    C --> D["Klik Simpan Meja"]
    D --> E["Backend Membuat Meja dan Generate URL QR"]
    E --> F["Sistem Mengonversi URL Menjadi Gambar QR Code"]
    F --> G["Simpan Gambar QR ke Database TiDB"]
    G --> H["Admin Klik Cetak / Unduh Stiker Meja"]
    H --> I(["Selesai"])
```
*Gambar 3.8 Activity Diagram Use Case Mengelola Meja & Cetak QR Code*

---

#### 3.4.4.15 Skenario Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal
*(Disesuaikan dari Template: Mengganti Tema)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pengaturan Struk Kasir & Ukuran Kertas Thermal |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada di menu pengaturan 'Struk' pada dashboard POS. |
| **Kondisi Akhir** | Konfigurasi layout struk dan ukuran kertas thermal tersimpan secara persisten. |
| **Skenario Normal** | 1. Admin memilih ukuran kertas printer thermal (80mm Desktop POS vs 58mm Mini Bluetooth).<br/>2. Admin menyesuaikan identitas kedai (nama kedai, slogan, alamat, dan nomor kontak).<br/>3. Admin mengatur toggle elemen struk (nama pemesan, nomor meja, kasir, rincian varian, catatan item).<br/>4. Admin mengedit pesan footer ucapan terima kasih.<br/>5. Admin melihat live preview struk yang langsung menyesuaikan di layar.<br/>6. Admin menekan tombol 'Simpan Pengaturan' atau 'Test Cetak' untuk uji printer fisik. |
| **Skenario Alternatif** | Admin dapat menekan tombol 'Reset Default' untuk mengembalikan format struk standar kedai. |

#### 3.4.4.16 Activity Diagram Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Struk di Dashboard POS"]
    B --> C["Pilih Ukuran Kertas: 80mm atau 58mm"]
    C --> D["Sesuaikan Identitas Toko, Logo, dan Kontak"]
    D --> E["Atur Toggle Elemen Transaksi yang Ingin Dicetak"]
    E --> F["Periksa Live Preview Thermal di Sisi Kanan"]
    F --> G["Klik Tombol Simpan Pengaturan / Test Cetak"]
    G --> H["Pengaturan Struk Tersimpan di Perangkat"]
    H --> I(["Selesai"])
```
*Gambar 3.9 Activity Diagram Use Case Pengaturan Struk Kasir*

---

#### 3.4.4.17 Skenario Use Case Pengaturan WhatsApp Gateway Fonnte
*(Disesuaikan dari Template: Mengganti Background)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pengaturan WhatsApp Gateway Fonnte |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada di menu pengaturan 'WhatsApp' pada dashboard POS. |
| **Kondisi Akhir** | Token Fonnte tersimpan dan bot WhatsApp kedai terhubung aktif. |
| **Skenario Normal** | 1. Admin memasukkan API Token yang didapatkan dari dashboard Fonnte (md.fonnte.com).<br/>2. Admin menekan tombol 'Simpan & Hubungkan Token'.<br/>3. Backend memverifikasi token ke server Fonnte API.<br/>4. Sistem menampilkan status 'Terhubung ke WhatsApp Kedai', nomor telepon aktif, dan sisa kuota pesan.<br/>5. Admin memasukkan nomor ponsel di form uji coba dan mengklik 'Kirim Pesan Uji Coba'.<br/>6. Pesan notifikasi percobaan langsung masuk ke ponsel WhatsApp Admin. |
| **Skenario Alternatif** | Jika token tidak valid, sistem menampilkan notifikasi kesalahan token. |

#### 3.4.4.18 Activity Diagram Use Case Pengaturan WhatsApp Gateway Fonnte
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu WhatsApp di POS"]
    B --> C["Masukkan API Token Fonnte dari Dashboard Fonnte"]
    C --> D["Klik Simpan & Hubungkan Token"]
    D --> E["Backend Kirim Validasi ke Fonnte API"]
    E --> F{"Token Valid & Terhubung?"}
    F -->|Tidak| G["Tampilkan Peringatan Token Salah / Device Putus"]
    G --> C
    F -->|Ya| H["Tampilkan Status Hijau Terhubung dan Sisa Kuota"]
    H --> I["Coba Kirim Pesan Uji Coba ke Nomor Ponsel"]
    I --> J["Pesan Tes Masuk ke WhatsApp"]
    J --> K(["Selesai"])
```
*Gambar 3.10 Activity Diagram Use Case Pengaturan WhatsApp Gateway Fonnte*

---

#### 3.4.4.19 Skenario Use Case Menambah Akun Pengguna / Staf
*(Disesuaikan dari Template: Menambah User)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menambah Akun Pengguna / Staf |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin berada pada menu Manajemen Akun di dashboard POS. |
| **Kondisi Akhir** | Akun kasir/admin baru aktif di Firebase Authentication dan basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol '+ Tambah Akun'.<br/>2. Admin memasukkan nama lengkap, alamat email, kata sandi, serta memilih role wewenang (CASHIER atau ADMIN).<br/>3. Admin menekan tombol 'Simpan'.<br/>4. Backend mendaftarkan user ke Firebase Authentication Admin SDK.<br/>5. Backend menyimpan ID profil dan role pengguna ke basis data TiDB.<br/>6. Sistem memunculkan notifikasi sukses dan daftar staf me-refresh. |
| **Skenario Alternatif** | Jika alamat email sudah terdaftar sebelumnya, sistem menampilkan pesan error duplikasi email. |

#### 3.4.4.20 Activity Diagram Use Case Menambah Akun Pengguna / Staf
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Akun"]
    B --> C["Klik Tombol + Tambah Akun"]
    C --> D["Input Nama, Email, Sandi, dan Pilih Role"]
    D --> E["Klik Tombol Simpan"]
    E --> F["Backend Mendaftarkan Akun ke Firebase Auth Admin"]
    F --> G["Firebase Mengembalikan UID Pengguna"]
    G --> H["Backend Menyimpan Data Akun dan Role ke Database TiDB"]
    H --> I["Tampilkan Notifikasi Akun Baru Berhasil Dibuat"]
    I --> J["Daftar Akun Me-refresh Otomatis"]
    J --> K(["Selesai"])
```
*Gambar 3.11 Activity Diagram Use Case Menambah Akun Pengguna / Staf*

---

#### 3.4.4.21 Skenario Use Case Menghapus Akun Pengguna / Staf
*(Disesuaikan dari Template: Menghapus User)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Menghapus Akun Pengguna / Staf |
| **Aktor** | Admin |
| **Kondisi Awal** | Admin memilih akun staf yang ingin dinonaktifkan dari sistem. |
| **Kondisi Akhir** | Akun pengguna terhapus dari Firebase Auth dan basis data TiDB. |
| **Skenario Normal** | 1. Admin menekan tombol 'Hapus' pada baris akun staf terpilih.<br/>2. Sistem menampilkan kotak dialog konfirmasi penghapusan akun.<br/>3. Admin menyetujui konfirmasi hapus.<br/>4. Backend menghapus pengguna dari Firebase Auth dan tabel users di TiDB.<br/>5. Sistem memunculkan notifikasi sukses dan baris akun terhapus dari daftar tabel. |
| **Skenario Alternatif** | Jika Admin menekan 'Batal' pada kotak konfirmasi, penghapusan dibatalkan. |

#### 3.4.4.22 Activity Diagram Use Case Menghapus Akun Pengguna / Staf
```mermaid
graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Akun"]
    B --> C["Pilih Akun dan Klik Tombol Hapus"]
    C --> D["Konfirmasi Dialog Penghapusan Akun"]
    D --> E{"Yakin Hapus?"}
    E -->|Batal| F["Batal dan Tutup Dialog"]
    F --> B
    E -->|Ya| G["Backend Hapus Pengguna dari Firebase Auth"]
    G --> H["Backend Hapus Data Pengguna dari Database TiDB"]
    H --> I["Tampilkan Notifikasi Akun Dihapus"]
    I --> J["Baris Akun Terhapus dari Daftar"]
    J --> K(["Selesai"])
```
*Gambar 3.12 Activity Diagram Use Case Menghapus Akun Pengguna / Staf*

---

#### 3.4.4.23 Skenario Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan via QR Web
*(Disesuaikan dari Template: Input Komentar)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pemesanan Mandiri & Catatan Khusus Pelanggan via QR Web |
| **Aktor** | Pelanggan |
| **Kondisi Awal** | Pelanggan memindai stiker QR Code yang terpasang di meja makan. |
| **Kondisi Akhir** | Pesanan masuk ke kasir, status meja menjadi OCCUPIED, dan nomor WhatsApp tersimpan. |
| **Skenario Normal** | 1. Pelanggan memindai QR Code di meja makan menggunakan kamera ponsel.<br/>2. Browser ponsel membuka katalog menu digital interaktif sesuai nomor meja terkait.<br/>3. Pelanggan memilih sajian menu dan menentukan opsi varian (Dingin/Panas) pada modal.<br/>4. Pelanggan membuka keranjang belanja.<br/>5. Pelanggan mengisi formulir Catatan Khusus (misal: 'gula dipisah'), Nama Pemesan (misal: 'Kak Dimas'), dan Nomor WhatsApp.<br/>6. Pelanggan memilih metode pembayaran (Bayar via QRIS atau Bayar di Kasir) dan menekan tombol konfirmasi.<br/>7. Sistem mencatat pesanan ke database, mengubah status meja jadi OCCUPIED, dan mengirim notifikasi pesanan ke layar kasir. |
| **Skenario Alternatif** | Pelanggan dapat menambah/mengurangi jumlah porsi (+/-) atau menghapus item dari keranjang sebelum mengirimkan pesanan. |

#### 3.4.4.24 Activity Diagram Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan
```mermaid
graph TD
    A(["Mulai"]) --> B["Pelanggan Pindai QR Code di Meja Makan"]
    B --> C["Browser HP Membuka Menu Digital Meja Terkait"]
    C --> D["Pelanggan Memilih Item Makanan / Minuman"]
    D --> E{"Perlu Kustomisasi Suhu / Gula?"}
    E -->|Ya| F["Pilih Varian Dingin / Panas pada Modal"]
    F --> G["Masukkan Item ke Keranjang Belanja"]
    E -->|Tidak| G
    G --> H{"Tambah Item Lain?"}
    H -->|Ya| D
    H -->|Tidak| I["Buka Keranjang: Isi Catatan, Nama, dan No WA"]
    I --> J["Klik Tombol Kirim Pesanan / Bayar"]
    J --> K["Backend Buat Transaksi dan Ubah Meja Jadi OCCUPIED"]
    K --> L["Pesanan Masuk Otomatis ke Layar Kasir"]
    L --> M(["Selesai"])
```
*Gambar 3.13 Activity Diagram Use Case Pemesanan Mandiri & Catatan Khusus*

---

#### 3.4.4.25 Skenario Use Case Pembayaran via QRIS & Tunai di Kasir
*(Disesuaikan dari Template: Akses Link Blogroll)*

| Elemen | Keterangan |
| :--- | :--- |
| **Nama Use Case** | Pembayaran via QRIS & Tunai di Kasir |
| **Aktor** | Pelanggan & Kasir |
| **Kondisi Awal** | Pelanggan berada pada tahap pembayaran tagihan pesanan. |
| **Kondisi Akhir** | Pembayaran terverifikasi lunas, struk E-Receipt terkirim via WhatsApp, dan kasir dapat mencetak struk fisik. |
| **Skenario Normal** | **Jalur A - Pembayaran QRIS Dinamis:**<br/>1. Pelanggan memilih 'Bayar via QRIS' pada keranjang belanja.<br/>2. Sistem men-generate transaksi QRIS dinamis melalui Midtrans Gateway.<br/>3. Layar ponsel menampilkan kode QRIS resmi.<br/>4. Pelanggan memindai QRIS menggunakan aplikasi e-wallet (GoPay, OVO, Dana) atau M-Banking.<br/>5. Midtrans menerima dana dan mengirim webhook callback settlement ke backend.<br/>6. Backend otomatis mengubah status pembayaran menjadi SUCCESS dan pesanan menjadi PAID.<br/>7. Sistem secara otomatis mengirimkan pesan E-Receipt lengkap ke nomor WhatsApp pelanggan.<br/><br/>**Jalur B - Pembayaran Tunai di Kasir:**<br/>1. Pelanggan memilih 'Bayar di Kasir' dan menuju meja kasir.<br/>2. Kasir membuka pesanan pelanggan pada layar CashierView.<br/>3. Kasir memasukkan nominal uang fisik yang diserahkan pelanggan.<br/>4. Sistem menghitung nominal kembalian secara otomatis.<br/>5. Kasir menekan tombol 'Selesai Bayar'.<br/>6. Sistem mencatat status pesanan menjadi PAID, mencetak struk belanja thermal, dan bot WhatsApp otomatis mengirimkan E-Receipt digital ke pelanggan. |
| **Skenario Alternatif** | Jika pembayaran QRIS kedaluwarsa, pelanggan dapat meminta kasir memproses pembayaran tunai manual di meja kasir. |

#### 3.4.4.26 Activity Diagram Use Case Pembayaran via QRIS & Tunai di Kasir
```mermaid
graph TD
    A(["Mulai"]) --> B{"Pilih Metode Pembayaran"}
    
    B -->|QRIS Dinamis| C["Sistem Generate QRIS Midtrans API"]
    C --> D["Pelanggan Scan QRIS via E-Wallet / M-Banking"]
    D --> E["Midtrans Kirim Webhook Settlement"]
    E --> F["Status Order Otomatis Menjadi PAID"]
    
    B -->|Tunai di Kasir| G["Pelanggan Datang ke Meja Kasir"]
    G --> H["Kasir Input Nominal Uang Tunai Diterima"]
    H --> I["Sistem Hitung Kembalian Otomatis"]
    I --> J["Kasir Klik Selesai Bayar, Status Menjadi PAID"]
    J --> K["Printer Thermal Kasir Cetak Struk Fisik"]
    
    F --> L["Bot WhatsApp Fonnte Otomatis Kirim E-Receipt ke HP Pelanggan"]
    K --> L
    L --> M(["Selesai"])
```
*Gambar 3.14 Activity Diagram Use Case Pembayaran via QRIS & Tunai di Kasir*
