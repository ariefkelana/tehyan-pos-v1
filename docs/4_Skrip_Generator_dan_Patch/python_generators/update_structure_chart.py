import base64, zlib, urllib.request, os

code = """graph TD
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
"""

compressed = zlib.compress(code.encode('utf-8'), 9)
encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
url = f'https://kroki.io/mermaid/png/{encoded}'

out_paths = [
    r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\diagrams_bab4\Structure_Chart.png",
    r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\diagrams_bab4\Structure_Chart.png"
]

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=30) as r:
    data = r.read()
    for p in out_paths:
        with open(p, 'wb') as f:
            f.write(data)

print("Updated Structure_Chart.png successfully!")