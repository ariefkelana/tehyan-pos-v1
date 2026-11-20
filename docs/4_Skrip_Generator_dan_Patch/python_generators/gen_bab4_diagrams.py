import base64, zlib, urllib.request, os

diagrams = [
    ("Structure_Chart", """graph TD
    SYS[Sistem POS & Self-Ordering TehYan] --> M1[Modul Akun & Auth]
    SYS --> M2[Modul Katalog & Meja]
    SYS --> M3[Modul Transaksi & Order]
    SYS --> M4[Modul Pembayaran & Gateway]
    SYS --> M5[Modul Laporan & Analisis]
    
    M1 --> M1_1[Login Firebase]
    M1 --> M1_2[Manajemen User]
    
    M2 --> M2_1[Katalog Produk]
    M2 --> M2_2[Kategori & Modifier]
    M2 --> M2_3[Generate QR Meja]
    
    M3 --> M3_1[POS Kasir]
    M3 --> M3_2[Self-Order QR Web]
    M3 --> M3_3[Pelacakan Status]
    
    M4 --> M4_1[Tunai & Cetak Struk]
    M4 --> M4_2[QRIS Midtrans]
    M4 --> M4_3[Webhook Callback]
    
    M5 --> M5_1[Rekap Omzet Harian]
    M5 --> M5_2[Top Selling Menu]"""),

    ("Use_Case_Diagram", """flowchart LR
    Admin([Admin / Pemilik])
    Kasir([Kasir])
    Pelanggan([Pelanggan])

    subgraph SYS[Sistem Informasi Kedai TehYan]
        UC_LOG(Login Sistem)
        UC_MENU(Kelola Menu & Modifier)
        UC_MEJA(Kelola Meja & QR Code)
        UC_USER(Kelola Akun Staf)
        UC_LAP(Lihat Laporan Penjualan)
        
        UC_POS(Proses Pesanan POS)
        UC_CASH(Proses Bayar Tunai & Cetak Struk)
        UC_STAT(Update Status Pesanan)
        
        UC_QR(Pindai QR & Lihat Menu)
        UC_ORD(Pemesanan Mandiri)
        UC_QRIS(Pembayaran via QRIS)
        UC_TRACK(Pantau Status Pesanan)
    end

    Admin --> UC_LOG & UC_MENU & UC_MEJA & UC_USER & UC_LAP
    Kasir --> UC_LOG & UC_POS & UC_CASH & UC_STAT
    Pelanggan --> UC_QR & UC_ORD & UC_QRIS & UC_TRACK"""),

    ("Class_Diagram", """classDiagram
    class User {
        +String id
        +String name
        +String email
        +String role
    }
    class Category {
        +Int id
        +String name
    }
    class Product {
        +Int id
        +String name
        +Decimal price
        +Int stock
        +Boolean isAvailable
    }
    class ProductModifier {
        +Int id
        +String name
    }
    class ModifierOption {
        +Int id
        +String name
        +Decimal additionalPrice
    }
    class Table {
        +Int id
        +String number
        +String qrCodeUrl
        +String status
    }
    class Order {
        +Int id
        +String orderNumber
        +String customerWa
        +Decimal totalAmount
        +String status
    }
    class OrderItem {
        +Int id
        +Int quantity
        +Decimal unitPrice
        +Decimal subtotal
    }
    class Payment {
        +Int id
        +Decimal amount
        +String method
        +String status
    }

    Category "1" --> "*" Product : mengelompokkan
    Product "1" --> "*" ProductModifier : memiliki
    ProductModifier "1" --> "*" ModifierOption : memiliki opsi
    Table "1" --> "*" Order : memesan di
    Order "1" --> "*" OrderItem : berisi
    Product "1" --> "*" OrderItem : direferensikan
    Order "1" --> "1" Payment : dibayar melalui
    User "1" --> "*" Order : diproses"""),

    ("Seq_Login", """sequenceDiagram
    actor U as Staf Kasir / Admin
    participant UI as LoginPage
    participant FA as Firebase Auth
    participant BE as Backend API
    participant DB as TiDB Database
    U->>UI: Input Email & Password
    UI->>FA: signInWithEmailAndPassword()
    FA-->>UI: Return ID Token (JWT)
    UI->>BE: GET /api/auth/me (Bearer Token)
    BE->>FA: verifyIdToken()
    BE->>DB: Query User Role & Info
    DB-->>BE: User Record
    BE-->>UI: 200 OK (Role: ADMIN/CASHIER)
    UI-->>U: Masuk ke Dashboard POS"""),

    ("Seq_Tambah_Menu", """sequenceDiagram
    actor A as Admin
    participant UI as MenuManager
    participant BE as Backend API
    participant DB as TiDB Database
    A->>UI: Isi Form Tambah Produk & Klik Simpan
    UI->>BE: POST /api/products
    BE->>DB: prisma.product.create()
    DB-->>BE: Data Produk Tersimpan
    BE-->>UI: 201 Created
    UI-->>A: Notifikasi Sukses & Produk Tampil"""),

    ("Seq_Ubah_Menu", """sequenceDiagram
    actor A as Admin
    participant UI as MenuManager
    participant BE as Backend API
    participant DB as TiDB Database
    A->>UI: Edit Nama / Harga / Stok & Klik Simpan
    UI->>BE: PUT /api/products/:id
    BE->>DB: prisma.product.update()
    DB-->>BE: Data Terupdate
    BE-->>UI: 200 OK
    UI-->>A: Notifikasi Produk Diperbarui"""),

    ("Seq_Hapus_Menu", """sequenceDiagram
    actor A as Admin
    participant UI as MenuManager
    participant BE as Backend API
    participant DB as TiDB Database
    A->>UI: Klik Hapus Produk & Konfirmasi
    UI->>BE: DELETE /api/products/:id
    BE->>DB: prisma.product.delete()
    DB-->>BE: Data Terhapus
    BE-->>UI: 200 OK
    UI-->>A: Produk Hilang dari Daftar Katalog"""),

    ("Seq_Kelola_Kategori_Modifier", """sequenceDiagram
    actor A as Admin
    participant UI as Category & Modifier UI
    participant BE as Backend API
    participant DB as TiDB Database
    A->>UI: Atur Kategori / Opsi Suhu Dingin & Panas
    UI->>BE: POST /api/categories atau /api/modifiers
    BE->>DB: Simpan Kategori & Modifier
    DB-->>BE: Tersimpan
    BE-->>UI: 201 Created
    UI-->>A: Tampilan Pilihan Kategori & Varian Baru"""),

    ("Seq_Kelola_Meja_QR", """sequenceDiagram
    actor A as Admin
    participant UI as TableManager
    participant BE as Backend API
    participant QR as QR Generator
    participant DB as TiDB Database
    A->>UI: Tambah Meja (Contoh: Meja 05)
    UI->>BE: POST /api/tables
    BE->>QR: Generate QR Code Image URL
    QR-->>BE: QR Code Image Data
    BE->>DB: Simpan Meja & URL QR
    DB-->>BE: Tersimpan
    BE-->>UI: 201 Created
    UI-->>A: Meja Tampil & Stiker QR Siap Dicetak"""),

    ("Seq_Pemesanan_Mandiri_QR", """sequenceDiagram
    actor P as Pelanggan
    participant Web as QR-Web Client
    participant BE as Backend API
    participant DB as TiDB Database
    participant POS as Layar Kasir
    P->>Web: Scan QR, Pilih Menu & Kustomisasi
    P->>Web: Isi No WA & Klik Submit Order
    Web->>BE: POST /api/orders
    BE->>DB: Simpan Order & Set Meja OCCUPIED
    DB-->>BE: Order Terbuat
    BE-->>Web: 201 Created
    Web-->>P: Tampilkan Ringkasan Pesanan
    POS->>BE: Polling Pesanan Baru
    BE-->>POS: Notifikasi Order Baru Masuk"""),

    ("Seq_Pembayaran_QRIS", """sequenceDiagram
    actor P as Pelanggan
    participant Web as QR-Web
    participant BE as Backend API
    participant Mid as Midtrans Gateway
    participant DB as TiDB Database
    P->>Web: Klik Bayar via QRIS
    Web->>BE: POST /api/payments/qris
    BE->>Mid: Charge QRIS Request
    Mid-->>BE: Return QRIS Image URL
    BE-->>Web: Tampilkan Gambar QRIS
    Web-->>P: Scan & Bayar via E-Wallet/BCA
    Mid->>BE: Webhook Notif (Settlement)
    BE->>DB: Update Payment SUCCESS & Order PAID
    DB-->>BE: Updated
    BE-->>Mid: 200 OK
    Web-->>P: Status Berubah Jadi 'Lunas'"""),

    ("Seq_Pembayaran_Tunai_Struk", """sequenceDiagram
    actor K as Kasir
    participant POS as CashierView
    participant Modal as Modal Bayar
    participant Print as Printer Thermal
    participant BE as Backend API
    participant DB as TiDB Database
    K->>POS: Pilih Order -> Klik Bayar
    POS->>Modal: Buka Form Tunai
    K->>Modal: Masukkan Uang Diterima & Klik Selesai
    Modal->>BE: POST /api/payments (CASH)
    BE->>DB: Simpan Payment & Update Order PAID
    DB-->>BE: Updated
    BE-->>Modal: 200 OK
    Modal->>Print: window.print() (Thermal 80mm)
    Print-->>K: Struk Keluar dari Printer"""),

    ("Seq_Update_Status_Pesanan", """sequenceDiagram
    actor K as Kasir
    participant POS as CashierView
    participant BE as Backend API
    participant DB as TiDB Database
    K->>POS: Klik 'Proses Dapur' atau 'Siap Saji'
    POS->>BE: PATCH /api/orders/:id/status
    BE->>DB: prisma.order.update({ status })
    DB-->>BE: Status Terupdate
    BE-->>POS: 200 OK
    POS-->>K: Kartu Pesanan Berpindah Tab"""),

    ("Seq_Tambah_User", """sequenceDiagram
    actor A as Admin
    participant UI as UserManager
    participant BE as Backend API
    participant FA as Firebase Admin
    participant DB as TiDB Database
    A->>UI: Input Nama, Email, Password, Role
    UI->>BE: POST /api/users
    BE->>FA: createUser({ email, password })
    FA-->>BE: Return User UID
    BE->>DB: Simpan User di Database
    DB-->>BE: Record Tersimpan
    BE-->>UI: 201 Created
    UI-->>A: Notifikasi Staf Baru Berhasil Dibuat"""),

    ("Seq_Ubah_User", """sequenceDiagram
    actor A as Admin
    participant UI as UserManager
    participant BE as Backend API
    participant DB as TiDB Database
    A->>UI: Ubah Role (Admin/Kasir) & Simpan
    UI->>BE: PATCH /api/users/:id { role }
    BE->>DB: prisma.user.update({ where: { id }, data: { role } })
    DB-->>BE: Role Terupdate
    BE-->>UI: 200 OK
    UI-->>A: Role Staf Berhasil Diperbarui"""),

    ("Seq_Hapus_User", """sequenceDiagram
    actor A as Admin
    participant UI as UserManager
    participant BE as Backend API
    participant FA as Firebase Admin
    participant DB as TiDB Database
    A->>UI: Klik Hapus User & Konfirmasi
    UI->>BE: DELETE /api/users/:id
    BE->>FA: deleteUser(id)
    BE->>DB: prisma.user.delete()
    DB-->>BE: Data Terhapus
    BE-->>UI: 200 OK
    UI-->>A: Staf Terhapus dari Daftar"""),

    ("Seq_Laporan_Penjualan", """sequenceDiagram
    actor A as Admin
    participant UI as ReportsDashboard
    participant BE as Backend API
    participant DB as TiDB Database
    A->>UI: Buka Tab Laporan & Filter Tanggal
    UI->>BE: GET /api/reports/sales
    BE->>DB: Query Omzet & Rekap Produk
    DB-->>BE: Hasil Agregasi
    BE-->>UI: 200 OK
    UI-->>A: Render Grafik Omzet & Tabel Transaksi""")
]

out_dir = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\diagrams_bab4"
os.makedirs(out_dir, exist_ok=True)

success_count = 0
for name, code in diagrams:
    print(f"Generating image: {name}...")
    compressed = zlib.compress(code.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    url = f'https://kroki.io/mermaid/png/{encoded}'
    
    file_path = os.path.join(out_dir, f"{name}.png")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            with open(file_path, 'wb') as f:
                f.write(r.read())
        print(f"  -> SUCCESS: {name}.png")
        success_count += 1
    except Exception as e:
        print(f"  -> FAILED: {name} ({e})")

print(f"Done! {success_count}/{len(diagrams)} diagrams generated successfully.")