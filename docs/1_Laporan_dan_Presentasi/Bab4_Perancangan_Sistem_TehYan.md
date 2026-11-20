# BAB IV: PERANCANGAN SISTEM (SISTEM INFORMASI POS & SELF-ORDERING QR KEDAI TEHYAN)

---

## 4.1 PERANCANGAN SISTEM
Perancangan sistem merupakan tahapan penerjemahan hasil analisis kebutuhan ke dalam representasi desain arsitektur teknis perangkat lunak sebelum tahap konstruksi kode. Sistem Informasi Point of Sale (POS) dan Pemesanan Mandiri (*Self-Ordering*) Kedai TehYan dirancang menggunakan arsitektur modern berbasis *Cloud-Native*, memisahkan antarmuka kasir (*Desktop/Mobile POS*), portal mandiri pelanggan (*QR Web Customer*), dan layanan *Backend Serverless API*.

Arsitektur sistem mengintegrasikan komponen-komponen utama sebagai berikut:
1. **Frontend Kasir (POS):** Dibangun menggunakan React.js dan Vite dengan desain antarmuka responsif (mendukung desktop kasir dan perangkat mobile kasir).
2. **Frontend Pelanggan (QR-Web):** Dibangun menggunakan Next.js (App Router) yang dioptimasi untuk perangkat seluler tanpa perlu instalasi aplikasi (*zero-install*).
3. **Backend Service:** RESTful API berbasis Node.js dan Express.js yang di-*deploy* pada infrastruktur Vercel Serverless Function.
4. **Basis Data Terdistribusi:** TiDB Serverless (MySQL-Compatible Distributed SQL Database) yang dikelola melalui Prisma ORM.
5. **Autentikasi & Keamanan:** Firebase Authentication (Client SDK & Admin SDK) untuk otentikasi berbasis token JWT terenkripsi.
6. **Payment Gateway:** Midtrans Core API untuk memfasilitasi pembayaran QRIS secara dinamis dan otomatis (*settlement webhook*).

---

## 4.2 PERANCANGAN MODUL (STRUCTURE CHART)
Perancangan modul menggambarkan hierarki pemanggilan fungsi dan modularisasi komponen perangkat lunak dari tingkat puncak hingga tingkat terendah secara *top-down*.

```mermaid
graph TD
    ROOT["0.0 SISTEM INFORMASI POS & SELF-ORDERING KEDAI TEHYAN"]
    
    M1["1.0 MODUL AKUN & AUTH"]
    M2["2.0 MODUL MASTER DATA"]
    M3["3.0 MODUL TRANSAKSI"]
    M4["4.0 MODUL PEMBAYARAN"]
    M5["5.0 MODUL LAPORAN"]
    
    ROOT --> M1
    ROOT --> M2
    ROOT --> M3
    ROOT --> M4
    ROOT --> M5
    
    M1 --> M1_1["1.1 Login Pengguna"]
    M1 --> M1_2["1.2 Kelola Data Akun"]
    M1 --> M1_3["1.3 Kelola Role Akses"]
    
    M2 --> M2_1["2.1 Kelola Kategori"]
    M2 --> M2_2["2.2 Kelola Produk & Stok"]
    M2 --> M2_3["2.3 Kelola Varian/Modifier"]
    M2 --> M2_4["2.4 Kelola Meja & QR Code"]
    
    M3 --> M3_1["3.1 Pemesanan Kasir (POS)"]
    M3 --> M3_2["3.2 Pemesanan Mandiri (QR-Web)"]
    M3 --> M3_3["3.3 Update Status Dapur/Saji"]
    
    M4 --> M4_1["4.1 Pembayaran Tunai"]
    M4 --> M4_2["4.2 Pembayaran QRIS Midtrans"]
    M4 --> M4_3["4.3 Cetak Struk Thermal"]
    
    M5 --> M5_1["5.1 Rekap Omzet Harian"]
    M5 --> M5_2["5.2 Analisis Produk Terlaris"]
    M5 --> M5_3["5.3 Riwayat Transaksi"]

    style ROOT fill:#1e293b,stroke:#0f172a,stroke-width:2px,color:#ffffff
    style M1 fill:#0284c7,stroke:#0369a1,stroke-width:2px,color:#ffffff
    style M2 fill:#0284c7,stroke:#0369a1,stroke-width:2px,color:#ffffff
    style M3 fill:#0284c7,stroke:#0369a1,stroke-width:2px,color:#ffffff
    style M4 fill:#0284c7,stroke:#0369a1,stroke-width:2px,color:#ffffff
    style M5 fill:#0284c7,stroke:#0369a1,stroke-width:2px,color:#ffffff
```
*Gambar 4.1 Structure Chart Sistem Informasi Kedai TehYan*

### Rincian Modul Sistem:
1. **Modul Akun & Autentikasi:** Bertanggung jawab atas verifikasi identitas kasir dan administrator melalui integrasi Firebase Auth dan pembatasan peran (*Role-Based Access Control*).
2. **Modul Katalog Menu & Meja:** Bertanggung jawab atas pengelolaan data master meliputi kategori produk, katalog minuman/makanan, varian (*modifiers* seperti Panas/Dingin, Level Gula), dan registrasi meja fisik beserta pembuatan QR Code unik.
3. **Modul Transaksi & Pemesanan:** Bertanggung jawab memproses alur pesanan dari sisi kasir (*on-site order*) maupun pesanan mandiri pelanggan via scan QR meja, kalkulasi subtotal otomatis, serta pelacakan siklus hidup pesanan (*Pending* -> *Paid* -> *Preparing* -> *Ready* -> *Served*).
4. **Modul Pembayaran & Gateway:** Menangani verifikasi pembayaran tunai di kasir serta pembuatan transaksi QRIS dinamis melalui API Midtrans dengan verifikasi status pembayaran otomatis melalui *webhook callback*.
5. **Modul Laporan & Analitik:** Menyediakan rekapitulasi data penjualan, grafik pendapatan harian, produk terlaris, serta ekspor ringkasan penjualan harian/bulanan.

---

## 4.3 PERANCANGAN MENU (NAVIGASI ANTARMUKA)

### 4.3.1 Struktur Navigasi Aplikasi Kasir (POS Dashboard)
Antarmuka POS dirancang untuk dua jenis hak akses: **ADMIN** dan **CASHIER**.

```
[POS DASHBOARD]
├── Topbar / Header (Logo TehYan, Status Koneksi Server, Info Pengguna, Tombol Keluar)
├── 1. Menu Kasir (Akses: Admin & Kasir)
│   ├── Daftar Pesanan Aktif (Tab: Aktif, Belum Bayar, Lunas, Dapur)
│   ├── Detail Pesanan Terpilih (Rincian Item, Catatan, Info Pemesan/WA)
│   ├── Modal Pemrosesan Pembayaran (Tunai / QRIS / Transfer)
│   └── Dialog Cetak Struk Kasir (ESC-POS / Thermal 80mm)
├── 2. Menu Katalog & Produk (Akses: Khusus Admin)
│   ├── Statistik Menu (Total Produk, Tersedia, Nonaktif, Kategori)
│   ├── Manajemen Kategori (Tambah, Edit, Hapus Kategori)
│   ├── Manajemen Produk (Tambah/Edit Nama, Harga, Gambar, Stok)
│   └── Manajemen Modifier / Varian Produk (Panas/Dingin, Topping, Harga Tambahan)
├── 3. Menu Meja & QR Code (Akses: Admin & Kasir)
│   ├── Grid Meja & Indikator Status (Tersedia / Terisi)
│   ├── Registrasi & Edit Meja Baru
│   └── Unduh / Cetak QR Code Meja untuk Ditempel
├── 4. Menu Laporan (Akses: Khusus Admin)
│   ├── Ringkasan Kartu Statistik (Total Omzet, Total Pesanan, Rata-rata Transaksi)
│   ├── Grafik Penjualan Harian
│   └── Riwayat Transaksi & Filter Tanggal
└── 5. Menu Akun (Akses: Khusus Admin)
    ├── Daftar Pengguna & Role (Admin / Kasir)
    ├── Tambah Akun Pengguna Baru
    ├── Ubah Nama, Password, & Hak Akses
    └── Hapus Akun
```

### 4.3.2 Struktur Navigasi Web Pelanggan (QR-Web Self-Ordering)
Antarmuka pelanggan tidak memerlukan autentikasi akun (*public accessible via table QR*).

```
[QR-WEB CUSTOMER]
├── Halaman Utama Meja (https://domain/[tableId])
│   ├── Banner Header Meja (Identitas Nomor Meja)
│   ├── Banner Status Pesanan Aktif (Live Tracking Status: Menunggu / Diproses / Siap)
│   ├── Baris Filter Kategori (Semua, Teh Spesial, Kopi, Makanan Ringan)
│   └── Kartu Daftar Produk (Foto, Nama, Harga, Tombol Tambah)
├── Modal Kustomisasi Varian Produk (Product Modifier Modal)
│   ├── Pilihan Varian (Contoh: Dingin / Panas)
│   └── Pilihan Tambahan / Gula / Topping (+Harga)
└── Modal Keranjang Belanja (Checkout Modal)
    ├── Rincian Item yang Dipesan & Pengatur Jumlah (+/-)
    ├── Kolom Catatan Khusus (Contoh: "Kurang manis", "Es dipisah")
    ├── Input Nomor WhatsApp Pelanggan (Wajib untuk Verifikasi)
    ├── Tombol "Bayar via QRIS" (Muncul Popup QRIS Otomatis)
    └── Tombol "Bayar di Kasir (Tunai)"

```mermaid
graph TD
    ROOT["SISTEM NAVIGASI ANTARMUKA KEDAI TEHYAN"]
    
    POS["1.0 APLIKASI KASIR (POS DASHBOARD)"]
    QR["2.0 WEB PELANGGAN (QR-WEB SELF-ORDERING)"]
    
    ROOT --> POS
    ROOT --> QR
    
    %% POS Navigation
    POS --> P_LOG["1.1 Halaman Login Staf"]
    POS --> P_NAV["1.2 Dashboard Utama POS"]
    
    P_NAV --> P_1["1.2.1 Menu Kasir (Live Order)"]
    P_1 --> P_1A["Tab Status: Aktif, Belum Bayar, Lunas, Dapur"]
    P_1 --> P_1B["Modal Pembayaran Tunai/Kartu"]
    P_1 --> P_1C["Dialog Cetak Struk 80mm"]
    
    P_NAV --> P_2["1.2.2 Menu Produk & Katalog"]
    P_2 --> P_2A["Statistik Produk & Stok"]
    P_2 --> P_2B["Panel Manajemen Kategori"]
    P_2 --> P_2C["Modal Editor Varian / Modifier"]
    
    P_NAV --> P_3["1.2.3 Menu Meja"]
    P_3 --> P_3A["Grid Status Ketersediaan Meja"]
    P_3 --> P_3B["Unduh & Cetak Stiker QR Meja"]
    
    P_NAV --> P_4["1.2.4 Menu Laporan"]
    P_4 --> P_4A["Ringkasan Kartu Omzet Harian"]
    P_4 --> P_4B["Grafik Tren & Riwayat Penjualan"]
    
    P_NAV --> P_5["1.2.5 Menu Akun"]
    P_5 --> P_5A["Daftar Staf, Form Tambah, & Ubah Role"]
    
    %% QR Navigation
    QR --> Q_1["2.1 Scan QR Code Meja (URL: /tableId)"]
    Q_1 --> Q_2["2.2 Halaman Menu Digital Pelanggan"]
    
    Q_2 --> Q_2A["Filter Kategori & Pencarian Menu"]
    Q_2 --> Q_2B["Modal Pilihan Varian (Panas/Dingin, Gula)"]
    Q_2 --> Q_2C["Banner Pemantauan Status Pesanan Realtime"]
    
    Q_2 --> Q_3["2.3 Modal Keranjang & Checkout"]
    Q_3 --> Q_3A["Penyesuaian Kuantitas (+/-) & Catatan"]
    Q_3 --> Q_3B["Input Nomor WhatsApp Pelanggan"]
    Q_3 --> Q_3C["Opsi Pembayaran QRIS Dinamis Midtrans"]
    Q_3 --> Q_3D["Opsi Bayar di Kasir (Tunai)"]

    style ROOT fill:#0f172a,stroke:#020617,stroke-width:2px,color:#ffffff
    style POS fill:#0369a1,stroke:#075985,stroke-width:2px,color:#ffffff
    style QR fill:#059669,stroke:#047857,stroke-width:2px,color:#ffffff
    
    style P_NAV fill:#e0f2fe,stroke:#38bdf8,stroke-width:1px,color:#0369a1
    style Q_2 fill:#d1fae5,stroke:#34d399,stroke-width:1px,color:#065f46
```
*Gambar 4.2 Diagram Struktur Menu Sistem Kedai TehYan*
```

---

## 4.4 MODEL PERANCANGAN USE CASE BUSINESS SISTEM BARU

### 4.4.1 Class Diagram Sistem Informasi POS & Self-Ordering Kedai TehYan
Class diagram mendefinisikan struktur objek, atribut, tipe data, visibilitas, dan relasi relasional antar entitas di dalam database:

```mermaid
classDiagram
    class User {
        +String id
        +String name
        +String email
        +Role role
        +DateTime createdAt
        +DateTime updatedAt
    }

    class Category {
        +Int id
        +String name
        +String description
        +DateTime createdAt
    }

    class Product {
        +Int id
        +String name
        +Decimal price
        +String imageUrl
        +Boolean isStockTracked
        +Int stock
        +Boolean isAvailable
        +Int categoryId
        +DateTime createdAt
    }

    class ProductModifier {
        +Int id
        +Int productId
        +String name
        +Boolean isRequired
        +Boolean allowMultiple
    }

    class ModifierOption {
        +Int id
        +Int modifierId
        +String name
        +Decimal additionalPrice
    }

    class Table {
        +Int id
        +String number
        +String qrCodeUrl
        +TableStatus status
        +DateTime createdAt
    }

    class Order {
        +Int id
        +String orderNumber
        +Int tableId
        +String customerWa
        +Decimal totalAmount
        +OrderStatus status
        +String notes
        +DateTime createdAt
        +DateTime updatedAt
    }

    class OrderItem {
        +Int id
        +Int orderId
        +Int productId
        +Int quantity
        +Decimal unitPrice
        +Decimal subtotal
        +String notes
        +String modifiers
    }

    class Payment {
        +Int id
        +Int orderId
        +Decimal amount
        +Decimal change
        +PaymentMethod method
        +PaymentStatus status
        +String transactionId
        +DateTime createdAt
    }

    User "1" --> "*" Order : diproses
    Category "1" --> "*" Product : mengelompokkan
    Product "1" --> "*" ProductModifier : memiliki
    ProductModifier "1" --> "*" ModifierOption : memiliki opsi
    Table "1" --> "*" Order : memesan di
    Order "1" --> "*" OrderItem : berisi
    Product "1" --> "*" OrderItem : direferensikan
    Order "1" --> "1" Payment : dibayar melalui
```

---

### 4.4.2 Sequence Diagram Use Case Sistem Informasi Kedai TehYan

#### a. Sequence Diagram Use Case Login
Menggambarkan proses autentikasi pengguna (Admin/Kasir) menggunakan Firebase Authentication SDK.
```mermaid
sequenceDiagram
    actor Pengguna as Kasir / Admin
    participant UI as LoginPage (POS)
    participant Auth as Firebase Auth SDK
    participant API as Backend (/api/auth/me)
    participant DB as TiDB Database

    Pengguna->>UI: Input Email & Password, klik "Masuk"
    UI->>Auth: signInWithEmailAndPassword(email, password)
    Auth-->>UI: Return UserCredential & ID Token (JWT)
    UI->>API: GET /api/auth/me (Header: Bearer Token)
    API->>Auth: verifyIdToken(token)
    Auth-->>API: Decoded Token (UID)
    API->>DB: prisma.user.findUnique({ id: uid })
    DB-->>API: Return User Data (Role, Name)
    API-->>UI: Response JSON 200 (Success, Role)
    UI-->>Pengguna: Redirect ke Halaman Utama Dashboard
```

#### b. Sequence Diagram Use Case Menambah Menu / Produk
```mermaid
sequenceDiagram
    actor Admin
    participant UI as MenuManager
    participant API as Backend (/api/products)
    participant DB as TiDB Database

    Admin->>UI: Isi Form Tambah Produk & Simpan
    UI->>API: POST /api/products (Data Produk & Kategori)
    API->>DB: prisma.product.create({ data })
    DB-->>API: Data Produk Berhasil Dibuat
    API-->>UI: Response 201 Created
    UI-->>Admin: Notifikasi Toast "Produk Berhasil Ditambahkan" & Refresh Grid
```

#### c. Sequence Diagram Use Case Mengubah Menu / Produk
```mermaid
sequenceDiagram
    actor Admin
    participant UI as MenuManager (Modal Edit)
    participant API as Backend (/api/products/:id)
    participant DB as TiDB Database

    Admin->>UI: Ubah Harga / Nama / Stok & klik Simpan
    UI->>API: PUT /api/products/:id (Data Perubahan)
    API->>DB: prisma.product.update({ where: { id }, data })
    DB-->>API: Data Terupdate
    API-->>UI: Response 200 OK
    UI-->>Admin: Notifikasi "Produk Berhasil Diperbarui"
```

#### d. Sequence Diagram Use Case Menghapus Menu / Produk
```mermaid
sequenceDiagram
    actor Admin
    participant UI as MenuManager
    participant API as Backend (/api/products/:id)
    participant DB as TiDB Database

    Admin->>UI: Klik Tombol "Hapus Produk" & Konfirmasi
    UI->>API: DELETE /api/products/:id
    API->>DB: prisma.product.delete({ where: { id } })
    DB-->>API: Record Terhapus
    API-->>UI: Response 200 OK
    UI-->>Admin: Notifikasi "Produk Berhasil Dihapus"
```

#### e. Sequence Diagram Use Case Mengelola Kategori & Modifier Produk
```mermaid
sequenceDiagram
    actor Admin
    participant UI as CategoryManager / ModifierEditor
    participant API as Backend (/api/categories / /api/modifiers)
    participant DB as TiDB Database

    Admin->>UI: Buat Kategori Baru / Atur Varian (Misal: Panas/Dingin)
    UI->>API: POST /api/categories atau /api/modifiers
    API->>DB: Simpan Kategori / Opsi Modifier
    DB-->>API: Berhasil Disimpan
    API-->>UI: Response 201 Created
    UI-->>Admin: Tampilan Kategori & Pilihan Modifier Terupdate
```

#### f. Sequence Diagram Use Case Mengelola Meja & Generate QR Code
```mermaid
sequenceDiagram
    actor Admin
    participant UI as TableManager
    participant API as Backend (/api/tables)
    participant QR as QR Generator Service
    participant DB as TiDB Database

    Admin->>UI: Input Nomor Meja Baru (Contoh: "Meja 05")
    UI->>API: POST /api/tables { number: "05" }
    API->>QR: Generate URL QR (https://domain/5) & Convert Data URL
    QR-->>API: QR Code Image Data
    API->>DB: prisma.table.create({ number, qrCodeUrl })
    DB-->>API: Record Meja Berhasil Disimpan
    API-->>UI: Response 201 Created
    UI-->>Admin: Meja Muncul di Grid & Siap Dicetak/Unduh Stiker QR
```

#### g. Sequence Diagram Use Case Pemesanan Mandiri oleh Pelanggan (QR Web)
```mermaid
sequenceDiagram
    actor Pelanggan
    participant Web as QR-Web Client (Next.js)
    participant API as Backend (/api/orders)
    participant DB as TiDB Database
    participant POS as POS Kasir (Realtime Polling)

    Pelanggan->>Web: Scan QR Meja, Pilih Item & Varian
    Pelanggan->>Web: Buka Keranjang, Isi No WA, Klik "Bayar"
    Web->>API: POST /api/orders (tableId, customerWa, items, notes)
    API->>DB: Interactive Transaction: Buat Order & Update Status Meja 'OCCUPIED'
    DB-->>API: Order Created (ID, OrderNumber)
    API-->>Web: Response 201 Created
    Web-->>Pelanggan: Tampilkan Ringkasan Pesanan & Instruksi Bayar
    POS->>API: Polling Deteksi Order Baru
    API-->>POS: Order Masuk (Badge Notifikasi Pesanan Baru)
```

#### h. Sequence Diagram Use Case Pembayaran via QRIS (Midtrans Gateway)
```mermaid
sequenceDiagram
    actor Pelanggan
    participant Web as CheckoutModal (QR-Web)
    participant API as Backend (/api/payments/qris)
    participant Midtrans as Midtrans Core API Engine
    participant DB as TiDB Database

    Pelanggan->>Web: Klik "Bayar via QRIS"
    Web->>API: POST /api/payments/qris { orderId, amount }
    API->>Midtrans: Request Charge QRIS Transaction
    Midtrans-->>API: Return QR String & QR Code Image URL
    API-->>Web: Response QR Image
    Web-->>Pelanggan: Tampilkan Gambar QRIS di Layar HP
    Pelanggan->>Midtrans: Pelanggan Scan & Bayar via BCA/GoPay/Dana
    Midtrans->>API: Webhook Notification (Transaction Status: Settlement)
    API->>DB: Update Payment 'SUCCESS' & Order 'PAID'
    DB-->>API: Updated
    API-->>Midtrans: Response 200 OK
    Web-->>Pelanggan: Tampilan Berubah: "Pembayaran Berhasil! Pesanan Sedang Disiapkan"
```

#### i. Sequence Diagram Use Case Pembayaran Tunai di Kasir & Cetak Struk
```mermaid
sequenceDiagram
    actor Kasir
    participant POS as CashierView (POS)
    participant Modal as PaymentModal
    participant Print as PrintReceipt (Thermal)
    participant API as Backend (/api/payments)
    participant DB as TiDB Database

    Kasir->>POS: Pilih Pesanan Pelanggan -> Klik "Bayar"
    POS->>Modal: Buka Modal Pembayaran Tunai
    Kasir->>Modal: Masukkan Nominal Uang Diterima & Klik Selesai
    Modal->>API: POST /api/payments { orderId, amount, method: 'CASH', change }
    API->>DB: Simpan Payment & Update Order 'PAID'
    DB-->>API: Status Terupdate
    API-->>Modal: Response 200 OK
    Modal->>Print: Trigger window.print() (Cetak Struk ESC-POS)
    Print-->>Kasir: Printer Mengeluarkan Kertas Struk 80mm
```

#### j. Sequence Diagram Use Case Pembaruan Status Pesanan (Kitchen & Serving)
```mermaid
sequenceDiagram
    actor Kasir
    participant UI as CashierView
    participant API as Backend (/api/orders/:id/status)
    participant DB as TiDB Database

    Kasir->>UI: Klik Tombol "Proses ke Dapur" (PREPARING) atau "Siap Saji" (READY)
    UI->>API: PATCH /api/orders/:id/status { status: 'READY' }
    API->>DB: prisma.order.update({ status: 'READY' })
    DB-->>API: Record Berhasil Diperbarui
    API-->>UI: Response 200 OK
    UI-->>Kasir: Status Kartu Berubah Warna & Pelanggan Melihat Update di Web
```

#### k. Sequence Diagram Use Case Menambah Akun Pengguna (Kasir/Admin)
```mermaid
sequenceDiagram
    actor Admin
    participant UI as UserManager
    participant API as Backend (/api/users)
    participant FireAdmin as Firebase Admin SDK
    participant DB as TiDB Database

    Admin->>UI: Input Nama, Email, Password, Role (CASHIER/ADMIN)
    UI->>API: POST /api/users
    API->>FireAdmin: admin.auth().createUser({ email, password, name })
    FireAdmin-->>API: Return UserRecord (UID)
    API->>DB: prisma.user.create({ id: uid, name, email, role })
    DB-->>API: Record Akun Disimpan
    API-->>UI: Response 201 Created
    UI-->>Admin: Notifikasi "Akun Baru Berhasil Dibuat"
```

#### l. Sequence Diagram Use Case Mengubah Role & Data Akun Pengguna
```mermaid
sequenceDiagram
    actor Admin
    participant UI as UserManager (Modal Edit)
    participant API as Backend (/api/users/:id)
    participant FireAdmin as Firebase Admin SDK
    participant DB as TiDB Database

    Admin->>UI: Ubah Nama atau Role (Contoh: Admin -> Cashier) & Simpan
    UI->>API: PATCH /api/users/:id { name, role }
    API->>FireAdmin: Update Display Name (jika ada)
    API->>DB: prisma.user.update({ where: { id }, data: { name, role } })
    DB-->>API: Role Terupdate
    API-->>UI: Response 200 OK
    UI-->>Admin: Badge Role di Tabel Langsung Berubah
```

#### m. Sequence Diagram Use Case Menghapus Akun Pengguna
```mermaid
sequenceDiagram
    actor Admin
    participant UI as UserManager
    participant API as Backend (/api/users/:id)
    participant FireAdmin as Firebase Admin SDK
    participant DB as TiDB Database

    Admin->>UI: Klik "Hapus" pada Akun Terpilih & Konfirmasi
    UI->>API: DELETE /api/users/:id
    API->>FireAdmin: admin.auth().deleteUser(id)
    API->>DB: prisma.user.delete({ where: { id } })
    DB-->>API: Akun Terhapus
    API-->>UI: Response 200 OK
    UI-->>Admin: Baris Akun Dihapus dari Tampilan
```

#### n. Sequence Diagram Use Case Melihat Laporan & Rekap Penjualan
```mermaid
sequenceDiagram
    actor Admin
    participant UI as ReportsDashboard
    participant API as Backend (/api/reports)
    participant DB as TiDB Database

    Admin->>UI: Buka Menu Laporan & Pilih Filter Rentang Tanggal
    UI->>API: GET /api/reports/sales?startDate=...&endDate=...
    API->>DB: Query Aggregasi Total Omzet, Volume Transaksi, & Top 5 Menu
    DB-->>API: Data Hasil Agregasi
    API-->>UI: Response 200 OK (Ringkasan & Time-Series Data)
    UI-->>Admin: Render Grafik Penjualan & Kartu Omzet
```

---

## 4.5 LINGKUNGAN OPERASIONAL

### 4.5.1 Perangkat Lunak (Software Environment)
1. **Sisi Klien (Client Side):**
   - Peramban Web (*Web Browser*): Google Chrome (v110+), Apple Safari (iOS 15+), Mozilla Firefox, atau Microsoft Edge.
   - Sistem Operasi: Android 10+, iOS 14+, Windows 10/11, atau macOS.
2. **Sisi Pengembangan & Server (Server Side):**
   - Lingkungan Eksekusi: Node.js (v20.x LTS) & npm.
   - Framework & Library POS: React 18, Vite 5, Tailwind CSS 3.4.
   - Framework & Library Pelanggan: Next.js 14 (App Router).
   - Backend Framework: Express.js 4.
   - Object-Relational Mapping: Prisma ORM (v5.x).
   - Layanan Cloud & Hosting: Vercel Cloud Platform (Serverless Compute).
   - Basis Data: TiDB Serverless Cloud (MySQL 8.0 Protocol Compatible).
   - Layanan Pihak Ketiga: Firebase Authentication & Midtrans Payment Gateway.

### 4.5.2 Perangkat Keras (Hardware Environment)
1. **Perangkat Kasir (POS Terminal):**
   - Komputer / Laptop / Tablet / Smartphone (Layar min. 6 inci untuk smartphone, ideal 10-15 inci untuk tablet/PC).
   - Memori (RAM): Minimal 2 GB (Disarankan 4 GB atau lebih).
   - Penyimpanan: Ruang kosong minimal 1 GB.
   - Printer Kasir: Printer thermal ukuran 58mm atau 80mm dengan dukungan ESC/POS (koneksi USB/Bluetooth/Jaringan).
2. **Perangkat Pelanggan (Customer Device):**
   - Smartphone berbasis Android atau iOS.
   - Kamera ponsel aktif yang mampu memindai QR Code standar.
   - Layar sentuh (*touchscreen*) responsif.
3. **Infrastruktur Jaringan:**
   - Akses Internet stabil (WiFi Kedai atau Paket Data 4G/5G) dengan kecepatan unduh/unggah minimal 5 Mbps.

### 4.5.3 Karakteristik Pengguna
1. **Administrator (Pemilik Kedai):**
   - Memiliki pemahaman operasional komputer/smartphone tingkat menengah.
   - Memegang wewenang penuh atas konfigurasi harga menu, penambahan akun staf kasir, penghapusan data, dan evaluasi laporan omzet harian/bulanan.
2. **Kasir (Staf Operasional):**
   - Memiliki kemampuan dasar pengoperasian gawai dan peramban web.
   - Bertanggung jawab menerima pesanan, menerima uang tunai, menerbitkan struk fisik, serta mengubah status pesanan dari proses dapur hingga disajikan ke meja.
3. **Pelanggan (Konsumen Kedai TehYan):**
   - Pengguna umum dari berbagai latar belakang usia (remaja hingga dewasa).
   - Membutuhkan sistem yang ramah pengguna (*user-friendly*), cepat, informatif, dan tidak merepotkan (tidak perlu mengunduh aplikasi tambahan atau melakukan registrasi akun yang rumit).

---

## 4.6 PROTOTYPE ANTARMUKA (USER INTERFACE)
Perancangan antarmuka pengguna (*User Interface*) memvisualisasikan wujud tata letak grafis, formulir masukan, dan tombol interaksi pada setiap modul sistem:

### 4.6.1 Antarmuka Login
Antarmuka Login berfungsi sebagai gerbang keamanan bagi staf Kasir dan Administrator untuk masuk ke sistem POS menggunakan otentikasi Firebase yang terenkripsi.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Email Input** | Text Field (Email) | Memasukkan alamat email terdaftar staf kasir/admin |
| **Password Input** | Password Field | Memasukkan kata sandi rahasia akun |
| **Tombol Masuk** | Button (Submit) | Memicu proses autentikasi dan pembuatan token JWT |
| **Latar Belakang** | Graphic Mural | Ilustrasi visual khas Kedai TehYan Depok |

```mermaid
graph TD
    subgraph UI["PROTOTYPE ANTARMUKA LOGIN (POS)"]
        TOP["Header: Logo TehYan & Identitas Kedai"]
        BOX["Card Form Login"]
        F1["Input: Alamat Email (staf@tehyan.com)"]
        F2["Input: Kata Sandi (Password Field)"]
        BTN["Tombol Aksi: 'Masuk ke POS'"]
        FOOT["Info Sistem: Cloud POS v1.0 • Kedai TehYan Depok"]
        
        TOP --> BOX
        BOX --> F1
        BOX --> F2
        BOX --> BTN
        BOX --> FOOT
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style TOP fill:#0284c7,color:#ffffff
    style BTN fill:#10b981,color:#ffffff
```
*Gambar 4.19 Prototype Antarmuka Login Staf POS*

---

### 4.6.2 Antarmuka Kasir (Cashier View)
Antarmuka Kasir merupakan pusat kendali operasional harian. Kasir dapat memantau pesanan masuk secara realtime, menyaring status, memproses pembayaran tunai, dan mencetak bukti struk.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Tab Filter Status** | Filter Tabs | Menyaring kartu pesanan: Aktif, Belum Bayar, Lunas, Dapur |
| **Daftar Pesanan** | Card List | Menampilkan nomor meja, ID order, total harga, dan status |
| **Panel Detail** | Detail View | Rincian produk, catatan pemesan, nomor WhatsApp |
| **Tombol Bayar** | Action Button | Membuka modal penerimaan uang tunai dan kembalian |
| **Tombol Cetak** | Action Button | Memicu printer thermal 80mm mencetak struk kasir |

```mermaid
graph TD
    subgraph UI["PROTOTYPE ANTARMUKA KASIR (CASHIER VIEW)"]
        HEAD["Header: Logo TehYan • Nama Kasir • Tombol Keluar"]
        subgraph BODY["Panel Antarmuka Utama"]
            subgraph LEFT["Panel Kiri: Antrean Pesanan"]
                TAB["Tab Filter: [Semua] [Belum Bayar] [Lunas] [Dapur]"]
                O1["Card Order #ORD-101 (Meja 02) • Rp 27.000 • [Belum Bayar]"]
                O2["Card Order #ORD-102 (Meja 05) • Rp 15.000 • [Dapur]"]
                TAB --> O1
                TAB --> O2
            end
            subgraph RIGHT["Panel Kanan: Detail Pesanan & Aksi"]
                DET["Rincian Item: Good Day (Dingin) x3 = Rp 27.000<br/>Catatan: Es dipisah • WA: 08123456789"]
                B_PAY["Tombol: 'Proses Bayar (Tunai)'"]
                B_PRINT["Tombol: 'Cetak Struk Thermal'"]
                B_STAT["Tombol: 'Update Status (Siap Saji)'"]
                DET --> B_PAY
                DET --> B_PRINT
                DET --> B_STAT
            end
        end
        HEAD --> BODY
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style HEAD fill:#0284c7,color:#ffffff
    style B_PAY fill:#10b981,color:#ffffff
    style B_PRINT fill:#f59e0b,color:#ffffff
```
*Gambar 4.20 Prototype Antarmuka Kasir (Cashier View)*

---

### 4.6.3 Antarmuka Manajemen Menu & Modifier
Antarmuka Manajemen Menu memungkinkan Administrator menambah, memperbarui harga, memantau stok produk, serta mengatur varian kustomisasi seperti pilihan Dingin/Panas.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Toolbar Aksi** | Button & Search | Tombol '+ Tambah Produk', 'Kelola Kategori', dan kolom cari |
| **Statistik Geser** | Scrollable Badges | Menampilkan total produk, stok tersedia, dan nonaktif |
| **Tabel Menu** | Data Table | Daftar foto produk, nama, kategori, harga, stok, aksi edit/hapus |
| **Modal Modifier** | Modal Dialog | Editor opsi varian (suhu panas/dingin dan harga tambahan) |

```mermaid
graph TD
    subgraph UI["PROTOTYPE MANAJEMEN MENU & MODIFIER"]
        TOP["Toolbar: [+ Tambah Produk] [Kelola Kategori] [Cari Menu...]"]
        STATS["Statistik Geser: [12 Total Produk] [10 Tersedia] [2 Nonaktif] [4 Kategori]"]
        
        subgraph TABEL["Tabel Katalog Produk"]
            H["Header: Foto | Nama Produk | Kategori | Stok | Harga | Aksi"]
            R1["Foto | Teh Tarik Jelly | Minuman | 25 | Rp 12.000 | [Edit] [Hapus]"]
            R2["Foto | Liong Gula Panas| Minuman | 40 | Rp 6.000  | [Edit] [Hapus]"]
            H --> R1
            H --> R2
        end

        subgraph MODAL["Modal Modifier Varian"]
            M1["Grup: PILIHAN SUHU (Radio: Panas / Dingin)"]
            M2["Grup: LEVEL GULA (Radio: Normal / Sedang / Less Sugar)"]
        end

        TOP --> STATS
        STATS --> TABEL
        TABEL -.-> MODAL
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style TOP fill:#0284c7,color:#ffffff
    style STATS fill:#e2e8f0,stroke:#64748b
```
*Gambar 4.21 Prototype Antarmuka Manajemen Menu & Modifier*

---

### 4.6.4 Antarmuka Manajemen Meja & Cetak QR Code
Antarmuka Manajemen Meja menampilkan tata letak meja fisik kedai, pemantauan status ketersediaan meja, serta fasilitas pengunduhan dan pencetakan stiker QR Code meja.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Form Tambah Meja** | Input & Button | Memasukkan nomor meja baru (contoh: Meja 05) |
| **Grid Kartu Meja** | Card Grid | Warna Hijau (Tersedia) dan Kuning (Terisi oleh pelanggan) |
| **Modal Pratinjau QR** | Popup Modal | Menampilkan gambar QR Code unik yang terhubung ke URL meja |
| **Tombol Cetak Stiker** | Button | Mencetak stiker QR Code untuk ditempel di meja fisik |

```mermaid
graph TD
    subgraph UI["PROTOTYPE MANAJEMEN MEJA & CETAK QR CODE"]
        TOP["Bar Atas: Input Nomor Meja Baru • Tombol [+ Tambah Meja]"]
        subgraph GRID["Grid Daftar Meja Makan"]
            T1["Card MEJA 01<br/>Status: TERSEDIA (Hijau)<br/>[Pratinjau QR] [Cetak Stiker]"]
            T2["Card MEJA 02<br/>Status: TERISI (Kuning)<br/>[Pratinjau QR] [Cetak Struk]"]
            T3["Card MEJA 03<br/>Status: TERSEDIA (Hijau)<br/>[Pratinjau QR] [Cetak Stiker]"]
        end
        subgraph PREVIEW["Modal Pratinjau & Cetak Stiker QR"]
            QR["Gambar QR Code Unik (Tautan: /2)<br/>Format: Siap Cetak Kertas Stiker Meja"]
        end
        TOP --> GRID
        GRID -.-> PREVIEW
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style TOP fill:#0284c7,color:#ffffff
    style T1 fill:#dcfce7,stroke:#22c55e
    style T2 fill:#fef9c3,stroke:#eab308
```
*Gambar 4.22 Prototype Antarmuka Manajemen Meja & Cetak QR Code*

---

### 4.6.5 Antarmuka Self-Ordering QR Web Pelanggan
Antarmuka Self-Ordering terbuka di peramban ponsel pelanggan ketika memindai stiker QR Code di meja makan. Menampilkan katalog digital responsif tanpa perlu instalasi aplikasi.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Banner Meja** | Header Banner | Menampilkan nomor meja aktif pelanggan (contoh: MEJA 02) |
| **Live Tracking Banner** | Status Banner | Menampilkan status pesanan live (Menunggu / Diproses Dapur) |
| **Filter Kategori** | Category Chips | Pilihan kategori cepat (Semua, Teh Spesial, Kopi, Camilan) |
| **Katalog Produk** | Product Cards | Foto sajian, nama menu, harga, dan tombol '+ Tambah' |
| **Modal Varian Suhu** | Modal Dialog | Pilihan sajian Dingin atau Panas beserta tambahan gula |

```mermaid
graph TD
    subgraph UI["PROTOTYPE SELF-ORDERING QR WEB PELANGGAN (MOBILE)"]
        BANNER["Header Banner: Identitas MEJA 02 • Kedai TehYan"]
        TRACK["Banner Live: 'Pesanan Anda #ORD-101 Sedang Dirawat Dapur'"]
        CHIPS["Chip Filter Kategori: [Semua] [Teh Spesial] [Kopi] [Camilan]"]
        
        subgraph MENU_LIST["Daftar Kartu Produk (Scroll Vertikal)"]
            P1["Foto • Teh Manis Dingin • Rp 5.000 • [Tombol +]"]
            P2["Foto • Good Day Mocacinno • Rp 9.000 • [Tombol +]"]
            P3["Foto • Cireng Bumbu Rujak • Rp 12.000 • [Tombol +]"]
        end
        
        subgraph MOD_MODAL["Modal Kustomisasi Varian"]
            MV1["Pilihan: (o) Dingin (+Rp 0) | ( ) Panas (+Rp 0)"]
            MV2["Tombol: 'Tambah ke Keranjang'"]
            MV1 --> MV2
        end

        FLOAT["Floating Bottom Bar: 🛒 3 Item • Rp 26.000 • [Buka Keranjang]"]

        BANNER --> TRACK
        TRACK --> CHIPS
        CHIPS --> MENU_LIST
        MENU_LIST -.-> MOD_MODAL
        MENU_LIST --> FLOAT
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style BANNER fill:#0f172a,color:#ffffff
    style TRACK fill:#e0f2fe,stroke:#0284c7
    style FLOAT fill:#10b981,color:#ffffff
```
*Gambar 4.23 Prototype Antarmuka Self-Ordering QR Web Pelanggan*

---

### 4.6.6 Antarmuka Keranjang Belanja & Pembayaran QRIS
Antarmuka Keranjang Belanja memungkinkan pelanggan meninjau rincian sajian, mengatur kuantitas, memasukkan instruksi khusus, nomor WhatsApp, serta memilih metode pembayaran QRIS.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Rincian Pesanan** | Item List | Daftar menu dengan tombol pengatur jumlah (- dan +) |
| **Catatan Khusus** | Textarea | Input instruksi pemesan (contoh: 'Es dipisah, sedikit manis') |
| **Nomor WhatsApp** | Tel Input | Nomor WA pelanggan untuk verifikasi dan konfirmasi |
| **Tombol Bayar QRIS** | Button (Primary) | Memunculkan kode QRIS dinamis Midtrans secara otomatis |
| **Tombol Bayar Kasir** | Button (Secondary) | Opsi pembayaran tunai langsung di meja kasir |

```mermaid
graph TD
    subgraph UI["PROTOTYPE KERANJANG BELANJA & PEMBAYARAN QRIS"]
        HEAD["Header Modal: Keranjang Belanja • MEJA 02 • (x)"]
        
        subgraph ITEMS["Daftar Pesanan & Qty"]
            I1["Good Day Mocacinno (Dingin) • Rp 9.000 • [-] [3] [+]"]
            I2["Cireng Bumbu Rujak • Rp 12.000 • [-] [1] [+]"]
        end
        
        subgraph FORM["Formulir Tambahan"]
            NOTE["Input Textarea: Catatan Khusus (Contoh: Es dipisah)"]
            WA["Input Nomor WhatsApp*: (081234567890)"]
        end
        
        subgraph BTNS["Opsi Metode Pembayaran"]
            B_QRIS["Tombol Hijau: 'Bayar via QRIS ⚡ Rp 39.000'"]
            B_CASH["Tombol Putih: 'Bayar di Kasir (Tunai / Kartu)'"]
        end

        subgraph POP_QRIS["Popup QRIS Dinamis Midtrans"]
            QR_IMG["Gambar Kode QRIS Otomatis<br/>Scan via BCA / GoPay / OVO / Dana<br/>Batas Waktu: 15 Menit"]
        end

        HEAD --> ITEMS
        ITEMS --> FORM
        FORM --> BTNS
        B_QRIS -.-> POP_QRIS
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style B_QRIS fill:#10b981,color:#ffffff
    style POP_QRIS fill:#fef3c7,stroke:#f59e0b
```
*Gambar 4.24 Prototype Antarmuka Keranjang Belanja & Pembayaran QRIS*

---

### 4.6.7 Antarmuka Laporan Penjualan
Antarmuka Laporan Penjualan menyajikan transparansi data keuangan dan statistik operasional kedai untuk membantu evaluasi bisnis pemilik kedai.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Filter Tanggal** | Date Range Picker | Memilih rentang tanggal transaksi yang akan direkap |
| **Kartu Ringkasan** | Stat Cards | Total Omzet Pendapatan, Volume Pesanan, Rata-rata Transaksi |
| **Grafik Penjualan** | Bar Chart | Visualisasi tren penjualan harian |
| **Tabel Riwayat** | Data Table | Rekapitulasi transaksi lengkap dengan metode bayar dan status |

```mermaid
graph TD
    subgraph UI["PROTOTYPE ANTARMUKA LAPORAN PENJUALAN"]
        TOP["Filter Rentang Waktu: [Tanggal Mulai] s/d [Tanggal Selesai] • [Terapkan]"]
        
        subgraph CARDS["Kartu Ringkasan Finansial"]
            C1["Total Omzet: Rp 2.450.000"]
            C2["Total Transaksi: 85 Pesanan"]
            C3["Rata-rata Order: Rp 28.800"]
        end
        
        subgraph CHART["Visualisasi Grafik Penjualan"]
            GRAFIK["Diagram Batang: Tren Penjualan Harian (Senin s/d Minggu)"]
        end
        
        subgraph TABEL["Tabel Rekapitulasi Riwayat Transaksi"]
            T_HEAD["Waktu | No. Order | Meja | Metode | Status | Total"]
            T_R1["14:20 | ORD-101 | 02 | QRIS  | LUNAS  | Rp 27.000"]
            T_R2["14:35 | ORD-102 | 05 | TUNAI | LUNAS  | Rp 15.000"]
            T_HEAD --> T_R1
            T_HEAD --> T_R2
        end

        TOP --> CARDS
        CARDS --> CHART
        CHART --> TABEL
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style TOP fill:#0284c7,color:#ffffff
    style C1 fill:#dcfce7,stroke:#16a34a
```
*Gambar 4.25 Prototype Antarmuka Laporan Penjualan*

---

### 4.6.8 Antarmuka Manajemen Akun & Hak Akses
Antarmuka Manajemen Akun digunakan oleh Administrator untuk mendaftarkan staf baru, mengatur wewenang peran (Role: Admin / Kasir), mengubah kata sandi, dan menonaktifkan akun.

| Komponen Antarmuka | Tipe Elemen | Fungsi & Keterangan |
| :--- | :--- | :--- |
| **Tombol Tambah Akun** | Button | Membuka formulir modal pendaftaran staf baru |
| **Tabel Pengguna** | Data Table | Daftar nama staf, alamat email, badge peran wewenang (Role) |
| **Badge Role** | Role Badges | Warna Oranye untuk ADMIN dan Warna Biru untuk CASHIER |
| **Form Modal Akun** | Modal Dialog | Input nama, email, sandi baru, dan dropdown pemilihan Role |
| **Aksi Baris** | Table Actions | Tombol 'Edit' untuk ubah wewenang dan 'Hapus' untuk nonaktifkan |

```mermaid
graph TD
    subgraph UI["PROTOTYPE MANAJEMEN AKUN & HAK AKSES"]
        TOP["Bar Judul: Manajemen Akun Staf • Tombol [+ Tambah Akun]"]
        
        subgraph TABEL["Tabel Daftar Pengguna Sistem"]
            H["Nama | Email | Role (Wewenang) | Aksi"]
            U1["Arief Kelana | arief@tehyan.com | [ADMIN (Oranye)]  | [Edit] [Hapus]"]
            U2["Siti Kasir   | kasir@tehyan.com | [CASHIER (Biru)] | [Edit] [Hapus]"]
            H --> U1
            H --> U2
        end

        subgraph MODAL["Modal Tambah / Edit Akun"]
            M1["Input: Nama Lengkap"]
            M2["Input: Email Login"]
            M3["Input: Kata Sandi Baru"]
            M4["Dropdown Role: [CASHIER (Kasir) / ADMIN (Pemilik)]"]
            M5["Tombol: [Batal] [Simpan Akun]"]
            M1 --> M2 --> M3 --> M4 --> M5
        end

        TOP --> TABEL
        TABEL -.-> MODAL
    end
    style UI fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style TOP fill:#0284c7,color:#ffffff
    style M5 fill:#10b981,color:#ffffff
```
*Gambar 4.26 Prototype Antarmuka Manajemen Akun & Hak Akses*
