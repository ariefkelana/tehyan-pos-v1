import base64, zlib, urllib.request, os, time
from PIL import Image
import io

diagrams = [
    ("Use_Case_Diagram_Bab3", """graph LR
    subgraph Aktor
        Admin["Admin / Pemilik"]
        Kasir["Staf Kasir"]
        Pelanggan["Pelanggan Kedai"]
    end

    subgraph "SISTEM INFORMASI POS & SELF-ORDERING TEHYAN"
        UC1(["Login Sistem"])
        UC2(["Kelola Menu & Stok"])
        UC3(["Kelola Kategori & Modifier"])
        UC4(["Kelola Meja & Cetak QR"])
        UC5(["Kelola Akun Staf"])
        UC6(["Lihat Laporan Penjualan"])
        
        UC7(["Proses Pesanan Kasir"])
        UC8(["Proses Bayar Tunai & Cetak Struk"])
        UC9(["Pembaruan Status Pesanan"])
        
        UC10(["Pindai QR & Lihat Menu"])
        UC11(["Pemesanan Mandiri"])
        UC12(["Pembayaran via QRIS"])
        UC13(["Pantau Status Pesanan Realtime"])
    end

    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4
    Admin --> UC5
    Admin --> UC6
    
    Kasir --> UC1
    Kasir --> UC7
    Kasir --> UC8
    Kasir --> UC9
    
    Pelanggan --> UC10
    Pelanggan --> UC11
    Pelanggan --> UC12
    Pelanggan --> UC13
"""),

    ("Act_Login", """graph TD
    A(["Mulai"]) --> B["Pengguna Buka Halaman Login POS"]
    B --> C["Masukkan Email dan Password"]
    C --> D["Klik Tombol Masuk"]
    D --> E["Sistem Kirim Kredensial ke Firebase Auth"]
    E --> F{"Kredensial Valid?"}
    F -->|Tidak| G["Tampilkan Pesan Error / Sandi Salah"]
    G --> C
    F -->|Ya| H["Firebase Kembalikan ID Token JWT"]
    H --> I["Backend Verifikasi Token dan Ambil Role Staf"]
    I --> J["Masuk ke Halaman Utama Dashboard"]
    J --> K(["Selesai"])
    style A fill:#10b981,color:#fff
    style K fill:#10b981,color:#fff
    style F fill:#f59e0b,color:#fff
"""),

    ("Act_Tambah_Menu", """graph TD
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
    style A fill:#10b981,color:#fff
    style K fill:#10b981,color:#fff
    style F fill:#f59e0b,color:#fff
"""),

    ("Act_Mengubah_Menu", """graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Produk"]
    B --> C["Pilih Produk dan Klik Tombol Edit"]
    C --> D["Ubah Nama, Harga, atau Status Stok"]
    D --> E["Klik Tombol Simpan Perubahan"]
    E --> F["Backend Update Record di Database TiDB"]
    F --> G["Tampilkan Pesan Sukses Produk Diperbarui"]
    G --> H["Tampilan Tabel Menampilkan Data Terbaru"]
    H --> I(["Selesai"])
    style A fill:#10b981,color:#fff
    style I fill:#10b981,color:#fff
"""),

    ("Act_Menghapus_Menu", """graph TD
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
    style A fill:#10b981,color:#fff
    style J fill:#10b981,color:#fff
    style E fill:#f59e0b,color:#fff
"""),

    ("Act_Kelola_Kategori_Modifier", """graph TD
    A(["Mulai"]) --> B["Admin Buka Panel Kategori atau Modifier"]
    B --> C["Input Nama Kategori atau Grup Varian Suhu"]
    C --> D["Atur Pilihan Opsi Misal Panas / Dingin dan Biaya"]
    D --> E["Klik Tombol Simpan"]
    E --> F["Backend Menyimpan ke Tabel Kategori dan Modifier"]
    F --> G["Varian Muncul pada Modal Pemilihan Menu Pelanggan"]
    G --> H(["Selesai"])
    style A fill:#10b981,color:#fff
    style H fill:#10b981,color:#fff
"""),

    ("Act_Kelola_Meja_QR", """graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Meja"]
    B --> C["Input Nomor Meja Baru Misal Meja 05"]
    C --> D["Klik Simpan Meja"]
    D --> E["Backend Membuat Meja dan Generate URL QR"]
    E --> F["Sistem Mengonversi URL Menjadi Gambar QR Code"]
    F --> G["Simpan Gambar QR ke Database TiDB"]
    G --> H["Admin Klik Cetak / Unduh Stiker Meja"]
    H --> I(["Selesai"])
    style A fill:#10b981,color:#fff
    style I fill:#10b981,color:#fff
"""),

    ("Act_Pemesanan_Mandiri_QR", """graph TD
    A(["Mulai"]) --> B["Pelanggan Pindai QR Code di Meja Makan"]
    B --> C["Browser HP Membuka Menu Digital Meja Terkait"]
    C --> D["Pelanggan Memilih Item Makanan / Minuman"]
    D --> E{"Perlu Kustomisasi Suhu / Gula?"}
    E -->|Ya| F["Pilih Varian Dingin / Panas pada Modal"]
    F --> G["Masukkan Item ke Keranjang Belanja"]
    E -->|Tidak| G
    G --> H{"Tambah Item Lain?"}
    H -->|Ya| D
    H -->|Tidak| I["Buka Modal Keranjang dan Isi Nomor WhatsApp"]
    I --> J["Klik Tombol Kirim Pesanan"]
    J --> K["Backend Buat Transaksi dan Ubah Meja Jadi OCCUPIED"]
    K --> L["Pesanan Masuk Otomatis ke Layar Kasir"]
    L --> M(["Selesai"])
    style A fill:#10b981,color:#fff
    style M fill:#10b981,color:#fff
    style E fill:#f59e0b,color:#fff
    style H fill:#f59e0b,color:#fff
"""),

    ("Act_Pembayaran_QRIS", """graph TD
    A(["Mulai"]) --> B["Pelanggan Memilih Opsi Bayar via QRIS"]
    B --> C["Sistem Kirim Permintaan Charge ke Midtrans API"]
    C --> D["Midtrans Membuat Transaksi dan Return URL Gambar QRIS"]
    D --> E["Layar HP Pelanggan Menampilkan Gambar QRIS Dinamis"]
    E --> F["Pelanggan Scan QRIS via E-Wallet atau Mobile Banking"]
    F --> G["Pelanggan Menyelesaikan Pembayaran"]
    G --> H["Midtrans Mengirim Notifikasi Webhook Settlement"]
    H --> I["Backend Ubah Status Pembayaran SUCCESS dan Order PAID"]
    I --> J["Layar HP Menampilkan Status Lunas dan Menunggu Dapur"]
    J --> K(["Selesai"])
    style A fill:#10b981,color:#fff
    style K fill:#10b981,color:#fff
"""),

    ("Act_Pembayaran_Tunai_Struk", """graph TD
    A(["Mulai"]) --> B["Pelanggan Memilih Opsi Bayar Tunai di Kasir"]
    B --> C["Kasir Memilih Pesanan Pelanggan pada Layar Kasir"]
    C --> D["Kasir Membuka Modal Pembayaran"]
    D --> E["Kasir Memasukkan Jumlah Uang Tunai Diterima"]
    E --> F["Sistem Menghitung Jumlah Uang Kembalian Otomatis"]
    F --> G["Kasir Klik Tombol Selesai Bayar"]
    G --> H["Backend Mencatat Payment dan Ubah Order Jadi PAID"]
    H --> I["Sistem Memicu Printer Thermal 80mm"]
    I --> J["Printer Mengeluarkan Kertas Struk Bukti Bayar"]
    J --> K(["Selesai"])
    style A fill:#10b981,color:#fff
    style K fill:#10b981,color:#fff
"""),

    ("Act_Update_Status_Pesanan", """graph TD
    A(["Mulai"]) --> B["Pesanan Lunas Masuk ke Tab Antrean Dapur"]
    B --> C["Barista Memproses Racikan Minuman dan Makanan"]
    C --> D["Kasir Mengubah Status Menjadi READY"]
    D --> E["Sistem Memperbarui Status Pesanan Siap Saji"]
    E --> F["Staf Mengantarkan Sajian ke Meja Pelanggan"]
    F --> G["Kasir Mengubah Status Menjadi SERVED"]
    G --> H["Sistem Menutup Siklus Pesanan Transaksi"]
    H --> I(["Selesai"])
    style A fill:#10b981,color:#fff
    style I fill:#10b981,color:#fff
"""),

    ("Act_Tambah_User", """graph TD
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
    style A fill:#10b981,color:#fff
    style K fill:#10b981,color:#fff
"""),

    ("Act_Ubah_User", """graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Manajemen Akun"]
    B --> C["Pilih Akun Staf dan Klik Edit"]
    C --> D["Ubah Nama atau Ganti Hak Akses Role Misal Kasir"]
    D --> E["Klik Tombol Simpan"]
    E --> F["Backend Update Data dan Role di Database TiDB"]
    F --> G["Tampilkan Notifikasi Akun Berhasil Diubah"]
    G --> H["Badge Role Akun di Tabel Berubah"]
    H --> I(["Selesai"])
    style A fill:#10b981,color:#fff
    style I fill:#10b981,color:#fff
"""),

    ("Act_Hapus_User", """graph TD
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
    style A fill:#10b981,color:#fff
    style K fill:#10b981,color:#fff
    style E fill:#f59e0b,color:#fff
"""),

    ("Act_Laporan_Penjualan", """graph TD
    A(["Mulai"]) --> B["Admin Buka Menu Laporan Penjualan"]
    B --> C["Pilih Rentang Filter Tanggal Transaksi"]
    C --> D["Sistem Mengambil Data Agregasi Penjualan dari DB"]
    D --> E["Sistem Menghitung Total Omzet dan Frekuensi Pesanan"]
    E --> F["Sistem Merender Grafik Batang Penjualan Harian"]
    F --> G["Sistem Menampilkan Tabel Detail Riwayat Transaksi"]
    G --> H(["Selesai"])
    style A fill:#10b981,color:#fff
    style H fill:#10b981,color:#fff
""")
]

out_dirs = [
    r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Activity_Diagrams_JPG",
    r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Activity_Diagrams_JPG"
]

for d in out_dirs:
    os.makedirs(d, exist_ok=True)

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

success_count = 0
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
        print(f"  -> Saved JPG: {jpg_path}")
    success_count += 1

print(f"Completed! {success_count}/{len(diagrams)} Activity Diagrams saved as JPG.")