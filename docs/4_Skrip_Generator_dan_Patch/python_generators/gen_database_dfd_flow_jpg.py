import base64, zlib, urllib.request, os
from PIL import Image
import io

diagrams = [
    ("1_Rancangan_Basis_Data_ERD", """erDiagram
    USER ||--o{ ORDER : "memproses / input"
    CATEGORY ||--|{ PRODUCT : "mengelompokkan"
    PRODUCT ||--o{ PRODUCT_MODIFIER : "memiliki"
    PRODUCT_MODIFIER ||--|{ MODIFIER_OPTION : "berisi opsi"
    TABLE_SEAT ||--o{ ORDER : "tempat memesan"
    ORDER ||--|{ ORDER_ITEM : "memuat rincian"
    PRODUCT ||--o{ ORDER_ITEM : "dipesan dalam"
    ORDER ||--|| PAYMENT : "diselesaikan dengan"

    USER {
        string id PK "Firebase UID"
        string name "Nama Lengkap"
        string email "Email Unik"
        string role "ADMIN / CASHIER"
        datetime createdAt "Waktu Dibuat"
    }

    CATEGORY {
        int id PK "Auto Increment"
        string name "Nama Kategori"
        string description "Keterangan"
    }

    PRODUCT {
        int id PK "Auto Increment"
        string name "Nama Produk"
        decimal price "Harga Dasar"
        string imageUrl "URL Foto"
        boolean isStockTracked "Kelola Stok"
        int stock "Sisa Stok"
        boolean isAvailable "Status Jual"
        int categoryId FK "Relasi Kategori"
    }

    PRODUCT_MODIFIER {
        int id PK "Auto Increment"
        int productId FK "Relasi Produk"
        string name "Grup (PILIHAN SUHU / GULA)"
        boolean isRequired "Wajib Dipilih"
        boolean allowMultiple "Bisa Multi Opsi"
    }

    MODIFIER_OPTION {
        int id PK "Auto Increment"
        int modifierId FK "Relasi Modifier"
        string name "Opsi (Panas / Dingin / Normal)"
        decimal additionalPrice "Biaya Tambahan (+Rp)"
    }

    TABLE_SEAT {
        int id PK "Auto Increment"
        string number "Nomor Meja (01, 02)"
        string qrCodeUrl "Tautan QR Gambar"
        string status "AVAILABLE / OCCUPIED"
    }

    ORDER {
        int id PK "Auto Increment"
        string orderNumber "No Struk Unik (ORD-xxx)"
        int tableId FK "Nomor Meja"
        string customerWa "WhatsApp Pemesan"
        decimal totalAmount "Total Pembayaran"
        string status "PENDING/PAID/PREPARING/READY/SERVED"
        string notes "Catatan Khusus"
        datetime createdAt "Waktu Transaksi"
    }

    ORDER_ITEM {
        int id PK "Auto Increment"
        int orderId FK "Relasi Order"
        int productId FK "Relasi Produk"
        int quantity "Jumlah Item"
        decimal unitPrice "Harga Satuan + Modifier"
        decimal subtotal "Subtotal (Qty x Harga)"
        string modifiers "JSON Rincian Varian"
        string notes "Catatan Item"
    }

    PAYMENT {
        int id PK "Auto Increment"
        int orderId FK "Relasi Order"
        decimal amount "Uang Diterima / QRIS"
        decimal change "Uang Kembalian"
        string method "CASH / QRIS / TRANSFER / CARD"
        string status "SUCCESS / PENDING / FAILED"
        string transactionId "ID Transaksi Midtrans"
        datetime createdAt "Waktu Lunas"
    }
"""),

    ("2_Aliran_Data_DFD_Konteks_Level0", """flowchart LR
    P[PELANGGAN]
    K[KASIR]
    A[ADMINISTRATOR]
    M[MIDTRANS PAYMENT GATEWAY]

    SYS((0.0<br/>SISTEM INFORMASI POS<br/>DAN SELF-ORDERING QR<br/>KEDAI TEHYAN))

    P -->|Data Pesanan, Opsi Varian dan No WA| SYS
    SYS -->|Menu Digital, Total Tagihan, QRIS, Status Order| P

    SYS -->|Status Transaksi, Data Order Baru| K
    K -->|Konfirmasi Bayar Tunai, Update Status Dapur/Saji| SYS

    A -->|Kelola Menu, Kategori, Meja, Akun Staf| SYS
    SYS -->|Laporan Omzet, Data Penjualan, Rekap Transaksi| A

    SYS -->|Request QRIS Charge (Amount, OrderID)| M
    M -->|Webhook Notification (Settlement Sukses)| SYS

    style SYS fill:#0284c7,stroke:#0369a1,stroke-width:3px,color:#ffffff
    style P fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#0f172a
    style K fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#0f172a
    style A fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#0f172a
    style M fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#0f172a
"""),

    ("3_Aliran_Data_DFD_Level1", """flowchart TD
    P[PELANGGAN]
    K[KASIR]
    A[ADMINISTRATOR]
    M[MIDTRANS GATEWAY]

    P1((1.0<br/>Autentikasi dan<br/>Kelola Akun))
    P2((2.0<br/>Manajemen<br/>Master Data))
    P3((3.0<br/>Pemesanan dan<br/>Transaksi))
    P4((4.0<br/>Pembayaran dan<br/>Settlement))
    P5((5.0<br/>Laporan dan<br/>Analitik))

    D1[(D1 Pengguna)]
    D2[(D2 Produk dan Modifier)]
    D3[(D3 Meja)]
    D4[(D4 Pesanan)]
    D5[(D5 Pembayaran)]

    %% 1.0 Auth
    A -->|Input Data Staf| P1
    K -->|Kredensial Login| P1
    P1 <-->|Validasi Role dan Akun| D1
    P1 -->|Hak Akses Dashboard| K
    P1 -->|Hak Akses Admin| A

    %% 2.0 Master Data
    A -->|CRUD Produk, Kategori, Meja| P2
    P2 <-->|Simpan dan Update Produk| D2
    P2 <-->|Simpan dan Generate QR| D3

    %% 3.0 Pemesanan
    D2 -->|Daftar Katalog Menu| P3
    D3 -->|Nomor Meja dan Status| P3
    P -->|Pilih Item, Varian, Submit Order| P3
    K -->|Input Order Manual Kasir| P3
    P3 -->|Simpan Record Order dan Item| D4
    P3 -->|Update Meja Jadi OCCUPIED| D3
    P3 -->|Notif Pesanan Baru| K
    K -->|Update Status PREPARING/READY/SERVED| P3
    P3 -->|Live Status Pesanan| P

    %% 4.0 Pembayaran
    D4 -->|Data Tagihan Pesanan| P4
    P -->|Pilih Bayar QRIS| P4
    P4 -->|Request Charge QRIS| M
    M -->|Notifikasi Settlement| P4
    K -->|Input Uang Tunai Kasir| P4
    P4 -->|Simpan Bukti Pembayaran| D5
    P4 -->|Update Status Order 'PAID'| D4
    P4 -->|Cetak Struk Transaksi| K
    P4 -->|Konfirmasi Lunas| P

    %% 5.0 Laporan
    D4 -->|Rekap Data Transaksi| P5
    D5 -->|Rekap Arus Kas Masuk| P5
    P5 -->|Grafik Omzet dan Laporan Penjualan| A

    style P1 fill:#0284c7,color:#ffffff
    style P2 fill:#0284c7,color:#ffffff
    style P3 fill:#0284c7,color:#ffffff
    style P4 fill:#0284c7,color:#ffffff
    style P5 fill:#0284c7,color:#ffffff
"""),

    ("4_Alur_Sistem_Flowchart", """flowchart TD
    START([Mulai]) --> SCAN[Pelanggan Pindai QR Code Meja]
    SCAN --> MENU[Buka Menu Digital di Browser HP]
    MENU --> PILIH[Pilih Menu Makanan / Minuman]
    PILIH --> CUSTOM{Ada Varian / Modifier?}
    CUSTOM -->|Ya| MOD[Pilih Dingin/Panas, Gula, Topping]
    CUSTOM -->|Tidak| CART[Masukkan ke Keranjang]
    MOD --> CART
    CART --> MORE{Tambah Menu Lain?}
    MORE -->|Ya| PILIH
    MORE -->|Tidak| CHECKOUT[Buka Keranjang dan Isi Nomor WhatsApp]
    CHECKOUT --> METODE{Pilih Metode Pembayaran}

    %% Cabang QRIS
    METODE -->|QRIS| QRIS_REQ[Backend Request QRIS ke Midtrans API]
    QRIS_REQ --> QRIS_SHOW[Tampilkan Gambar QRIS di Layar HP Pelanggan]
    QRIS_SHOW --> QRIS_PAY[Pelanggan Scan dan Bayar via E-Wallet/BCA]
    QRIS_PAY --> WEBHOOK[Midtrans Kirim Webhook Settlement ke Backend]
    WEBHOOK --> DB_PAID[Update Status Database Jadi PAID]

    %% Cabang Kasir
    METODE -->|Tunai di Kasir| ORDER_SUBMIT[Kirim Pesanan ke Kasir status PENDING]
    ORDER_SUBMIT --> KASIR_PAY[Pelanggan Membayar Tunai di Kasir]
    KASIR_PAY --> KASIR_CONFIRM[Kasir Input Nominal dan Klik Lunas]
    KASIR_CONFIRM --> DB_PAID
    DB_PAID --> STRUK[Printer Kasir Cetak Struk Thermal 80mm]

    %% Alur Dapur dan Saji
    DB_PAID --> KITCHEN[Pesanan Masuk Tab Dapur status PREPARING]
    KITCHEN --> COOK[Barista / Dapur Meracik Minuman dan Makanan]
    COOK --> READY[Kasir Ubah Status Jadi READY]
    READY --> SERVE[Staf Sajikan Pesanan ke Meja Pelanggan]
    SERVE --> DONE[Kasir Ubah Status Jadi SERVED]
    DONE --> FINISH([Selesai])

    style START fill:#10b981,color:#ffffff
    style FINISH fill:#10b981,color:#ffffff
    style DB_PAID fill:#0284c7,color:#ffffff
    style STRUK fill:#f59e0b,color:#ffffff
""")
]

out_dirs = [
    r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Rancangan_Sistem_JPG",
    r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Rancangan_Sistem_JPG"
]

for d in out_dirs:
    os.makedirs(d, exist_ok=True)

for name, code in diagrams:
    print(f"Generating diagram: {name}...")
    compressed = zlib.compress(code.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    url = f'https://kroki.io/mermaid/png/{encoded}'
    
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        png_data = r.read()
    
    # Convert PNG to JPG with pure white background
    img = Image.open(io.BytesIO(png_data))
    if img.mode in ("RGBA", "LA", "P"):
        background = Image.new("RGB", img.size, (255, 255, 255))
        if img.mode == "P":
            img = img.convert("RGBA")
        background.paste(img, mask=img.split()[-1]) # use alpha mask
        final_img = background
    else:
        final_img = img.convert("RGB")
    
    for d in out_dirs:
        jpg_path = os.path.join(d, f"{name}.jpg")
        final_img.save(jpg_path, "JPEG", quality=95)
        print(f"  -> Saved JPG: {jpg_path}")

print("All diagrams generated and saved as high-quality JPG successfully!")