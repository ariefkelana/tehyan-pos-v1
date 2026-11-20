import base64, zlib, urllib.request, os, time
from PIL import Image
import io

diagrams = [
    ("2_Aliran_Data_DFD_Konteks_Level0", """graph LR
    P["PELANGGAN"]
    K["KASIR"]
    A["ADMINISTRATOR"]
    M["MIDTRANS GATEWAY"]

    SYS(("0.0 SISTEM POS DAN SELF-ORDERING TEHYAN"))

    P -->|"Data Pesanan & WhatsApp"| SYS
    SYS -->|"Menu & QRIS Dinamis"| P

    SYS -->|"Order Baru Masuk"| K
    K -->|"Konfirmasi Tunai & Status"| SYS

    A -->|"Kelola Produk & Staf"| SYS
    SYS -->|"Laporan Omzet Penjualan"| A

    SYS -->|"Request QRIS Charge"| M
    M -->|"Webhook Settlement"| SYS

    style SYS fill:#0284c7,stroke:#0369a1,stroke-width:2px,color:#ffffff
"""),

    ("3_Aliran_Data_DFD_Level1", """graph TD
    P["PELANGGAN"]
    K["KASIR"]
    A["ADMINISTRATOR"]
    M["MIDTRANS GATEWAY"]

    P1(("1.0 Autentikasi Staf"))
    P2(("2.0 Master Data & Menu"))
    P3(("3.0 Transaksi Pesanan"))
    P4(("4.0 Pembayaran & Gateway"))
    P5(("5.0 Laporan Keuangan"))

    D1[("D1 Data Pengguna")]
    D2[("D2 Produk & Modifier")]
    D3[("D3 Data Meja")]
    D4[("D4 Data Pesanan")]
    D5[("D5 Riwayat Pembayaran")]

    %% 1.0
    A -->|"Input Staf Baru"| P1
    K -->|"Login Kasir"| P1
    P1 <-->|"Validasi Role"| D1

    %% 2.0
    A -->|"CRUD Menu & Meja"| P2
    P2 <-->|"Simpan Produk"| D2
    P2 <-->|"Generate QR Meja"| D3

    %% 3.0
    D2 -->|"Katalog Menu"| P3
    D3 -->|"Status Meja"| P3
    P -->|"Pesan via QR Web"| P3
    K -->|"Input Order Kasir"| P3
    P3 -->|"Simpan Order & Item"| D4
    P3 -->|"Set Meja Terisi"| D3
    P3 -->|"Live Tracking"| P

    %% 4.0
    D4 -->|"Data Tagihan"| P4
    P -->|"Pilih QRIS"| P4
    P4 -->|"Charge QRIS"| M
    M -->|"Notif Lunas"| P4
    K -->|"Terima Uang Tunai"| P4
    P4 -->|"Simpan Status Lunas"| D5
    P4 -->|"Update Order PAID"| D4
    P4 -->|"Cetak Struk 80mm"| K

    %% 5.0
    D4 -->|"Rekap Transaksi"| P5
    D5 -->|"Rekap Pendapatan"| P5
    P5 -->|"Grafik & Omzet"| A

    style P1 fill:#0284c7,color:#ffffff
    style P2 fill:#0284c7,color:#ffffff
    style P3 fill:#0284c7,color:#ffffff
    style P4 fill:#0284c7,color:#ffffff
    style P5 fill:#0284c7,color:#ffffff
"""),

    ("4_Alur_Sistem_Flowchart", """graph TD
    START(["Mulai"]) --> SCAN["Pelanggan Pindai QR Code Meja"]
    SCAN --> MENU["Buka Menu Digital di Browser HP"]
    MENU --> PILIH["Pilih Menu Minuman / Makanan"]
    PILIH --> CUSTOM{"Ada Varian / Suhu?"}
    CUSTOM -->|Ya| MOD["Pilih Dingin/Panas, Level Gula"]
    CUSTOM -->|Tidak| CART["Masukkan ke Keranjang"]
    MOD --> CART
    CART --> MORE{"Tambah Menu Lain?"}
    MORE -->|Ya| PILIH
    MORE -->|Tidak| CHECKOUT["Buka Keranjang & Isi Nomor WhatsApp"]
    CHECKOUT --> METODE{"Pilih Metode Pembayaran"}

    %% QRIS
    METODE -->|QRIS| QRIS_REQ["Request QRIS ke Midtrans API"]
    QRIS_REQ --> QRIS_SHOW["Tampilkan QRIS Dinamis di Layar HP"]
    QRIS_SHOW --> QRIS_PAY["Pelanggan Bayar via E-Wallet / BCA"]
    QRIS_PAY --> WEBHOOK["Midtrans Kirim Webhook Settlement"]
    WEBHOOK --> DB_PAID["Update Status Pesanan Jadi PAID"]

    %% Tunai
    METODE -->|Tunai di Kasir| ORDER_SUBMIT["Kirim Pesanan ke Kasir status PENDING"]
    ORDER_SUBMIT --> KASIR_PAY["Pelanggan Bayar Tunai di Kasir"]
    KASIR_PAY --> KASIR_CONFIRM["Kasir Input Uang & Klik Selesai"]
    KASIR_CONFIRM --> DB_PAID
    DB_PAID --> STRUK["Printer Kasir Cetak Struk 80mm"]

    %% Dapur
    DB_PAID --> KITCHEN["Pesanan Masuk Tab Dapur status PREPARING"]
    KITCHEN --> COOK["Barista Meracik Minuman"]
    COOK --> READY["Kasir Ubah Status Jadi READY"]
    READY --> SERVE["Staf Antar Pesanan ke Meja"]
    SERVE --> DONE["Kasir Ubah Status Jadi SERVED"]
    DONE --> FINISH(["Selesai"])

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

def fetch_image_with_retry(name, code, retries=3):
    compressed = zlib.compress(code.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    url = f'https://kroki.io/mermaid/png/{encoded}'
    for attempt in range(1, retries + 1):
        try:
            print(f"Fetching {name} (Attempt {attempt})...")
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read()
        except Exception as e:
            print(f"  Attempt {attempt} failed: {e}")
            time.sleep(2)
    return None

for name, code in diagrams:
    png_data = fetch_image_with_retry(name, code)
    if not png_data:
        print(f"FAILED to fetch {name}")
        continue
    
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
        print(f"  -> Successfully saved: {jpg_path}")

print("Batch JPG generation complete!")