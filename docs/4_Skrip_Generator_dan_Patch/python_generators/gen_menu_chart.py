import base64, zlib, urllib.request, os

code = """graph TD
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
"""

compressed = zlib.compress(code.encode('utf-8'), 9)
encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
url = f'https://kroki.io/mermaid/png/{encoded}'

out_paths = [
    r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\diagrams_bab4\Structure_Menu.png",
    r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\diagrams_bab4\Structure_Menu.png"
]

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=30) as r:
    data = r.read()
    for p in out_paths:
        with open(p, 'wb') as f:
            f.write(data)

print("Generated Structure_Menu.png successfully!")