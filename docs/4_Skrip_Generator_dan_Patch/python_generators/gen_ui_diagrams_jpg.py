import base64, zlib, urllib.request, os
from PIL import Image
import io

ui_diagrams = [
    ("UI_4_6_1_Login", """graph TD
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
"""),

    ("UI_4_6_2_Kasir_View", """graph TD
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
"""),

    ("UI_4_6_3_Manajemen_Menu", """graph TD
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
"""),

    ("UI_4_6_4_Manajemen_Meja", """graph TD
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
"""),

    ("UI_4_6_5_Self_Ordering_QR", """graph TD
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
"""),

    ("UI_4_6_6_Keranjang_QRIS", """graph TD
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
"""),

    ("UI_4_6_7_Laporan_Penjualan", """graph TD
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
"""),

    ("UI_4_6_8_Manajemen_Akun", """graph TD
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
""")
]

out_dirs = [
    r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\UI_Prototypes_JPG",
    r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\UI_Prototypes_JPG"
]

for d in out_dirs:
    os.makedirs(d, exist_ok=True)

for name, code in ui_diagrams:
    print(f"Generating UI mockup: {name}...")
    compressed = zlib.compress(code.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    url = f'https://kroki.io/mermaid/png/{encoded}'
    
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        png_data = r.read()
    
    img = Image.open(io.BytesIO(png_data))
    if img.mode in ("RGBA", "LA", "P"):
        background = Image.new("RGB", img.size, (255, 255, 255))
        if img.mode == "P":
            img = img.convert("RGBA")
        background.paste(img, mask=img.split()[-1])
        final_img = background
    else:
        final_img = img.convert("RGB")
    
    for d in out_dirs:
        jpg_path = os.path.join(d, f"{name}.jpg")
        final_img.save(jpg_path, "JPEG", quality=95)
        print(f"  -> Saved JPG: {jpg_path}")

print("All 8 UI Mockup diagrams saved as JPG successfully!")