import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = docx.Document()

# Set standard margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

diag_dir = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\diagrams_bab4"
ui_dir = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\UI_Prototypes_JPG"

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    p.paragraph_format.space_after = Pt(14)

def add_h1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = True
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)

def add_h2(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11)
    run.font.bold = True
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)

def add_body(text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(2)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)

def add_diag(img_name, caption_text, width=Inches(5.0)):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    img_path = os.path.join(diag_dir, img_name)
    if os.path.exists(img_path):
        p_img.add_run().add_picture(img_path, width=width)
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap = p_cap.add_run(caption_text)
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(10)
    run_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

def add_ui_img(img_name, caption_text, width=Inches(5.0)):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    img_path = os.path.join(ui_dir, img_name)
    if os.path.exists(img_path):
        p_img.add_run().add_picture(img_path, width=width)
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap = p_cap.add_run(caption_text)
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(10)
    run_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

def add_ui_table(items):
    table = doc.add_table(rows=len(items) + 1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = ["Komponen Antarmuka", "Tipe Elemen", "Fungsi & Keterangan"]
    for col_idx, h in enumerate(headers):
        cell = table.rows[0].cells[col_idx]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)
        r.font.bold = True
        
    widths = [Inches(1.8), Inches(1.3), Inches(3.4)]
    for row_idx, (c1, c2, c3) in enumerate(items, start=1):
        row = table.rows[row_idx]
        for col_idx, val in enumerate([c1, c2, c3]):
            cell = row.cells[col_idx]
            cell.width = widths[col_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(4)

# --- 4.1 to 4.5 Content ---
add_title("BAB IV\nPERANCANGAN SISTEM")

add_h1("4.1 PERANCANGAN")
add_body("Perancangan sistem merupakan tahapan penerjemahan hasil analisis kebutuhan ke dalam representasi desain arsitektur teknis perangkat lunak sebelum tahap konstruksi kode. Sistem Informasi Point of Sale (POS) dan Pemesanan Mandiri (Self-Ordering) Kedai TehYan dirancang menggunakan arsitektur modern berbasis Cloud-Native, memisahkan antarmuka kasir (Desktop/Mobile POS), portal mandiri pelanggan (QR Web Customer), dan layanan Backend Serverless API.")
add_body("Arsitektur sistem mengintegrasikan komponen-komponen utama sebagai berikut:")
add_bullet(" Dibangun menggunakan React.js dan Vite dengan desain antarmuka responsif (mendukung desktop kasir dan perangkat mobile kasir).", "1. Frontend Kasir (POS):")
add_bullet(" Dibangun menggunakan Next.js (App Router) yang dioptimasi untuk perangkat seluler tanpa perlu instalasi aplikasi (zero-install).", "2. Frontend Pelanggan (QR-Web):")
add_bullet(" RESTful API berbasis Node.js dan Express.js yang di-deploy pada infrastruktur Vercel Serverless Function.", "3. Backend Service:")
add_bullet(" TiDB Serverless (MySQL-Compatible Distributed SQL Database) yang dikelola melalui Prisma ORM.", "4. Basis Data Terdistribusi:")
add_bullet(" Firebase Authentication (Client SDK & Admin SDK) untuk otentikasi berbasis token JWT terenkripsi.", "5. Autentikasi & Keamanan:")
add_bullet(" Midtrans Core API untuk memfasilitasi pembayaran QRIS secara dinamis dan otomatis (settlement webhook).", "6. Payment Gateway:")

add_h1("4.2 PERANCANGAN MODUL (STRUCTURE CHART)")
add_body("Perancangan modul menggambarkan hierarki pemanggilan fungsi dan modularisasi komponen perangkat lunak dari tingkat puncak hingga tingkat terendah secara top-down:")
add_bullet(" Bertanggung jawab atas verifikasi identitas kasir dan administrator melalui integrasi Firebase Auth dan pembatasan peran (Role-Based Access Control) meliputi fungsi login, verifikasi token, dan manajemen akun staf.", "a. Modul Akun & Autentikasi:")
add_bullet(" Bertanggung jawab atas pengelolaan data master meliputi kategori produk, katalog minuman/makanan, varian (modifiers seperti Panas/Dingin, Level Gula), serta registrasi meja fisik beserta pembuatan QR Code unik.", "b. Modul Katalog Menu & Meja:")
add_bullet(" Bertanggung jawab memproses alur pesanan dari sisi kasir (on-site order) maupun pesanan mandiri pelanggan via scan QR meja, kalkulasi subtotal otomatis, serta pelacakan siklus hidup pesanan (Pending -> Paid -> Preparing -> Ready -> Served).", "c. Modul Transaksi & Pemesanan:")
add_bullet(" Menangani verifikasi pembayaran tunai di kasir serta pembuatan transaksi QRIS dinamis melalui API Midtrans dengan verifikasi status pembayaran otomatis melalui webhook callback serta penerbitan struk thermal.", "d. Modul Pembayaran & Gateway:")
add_bullet(" Menyediakan rekapitulasi data penjualan, grafik pendapatan harian, produk terlaris, serta ekspor ringkasan penjualan harian/bulanan.", "e. Modul Laporan & Analitik:")
add_diag("Structure_Chart.png", "Gambar 4.1 Structure Chart Sistem Kedai TehYan", width=Inches(5.8))

add_h1("4.3 PERANCANGAN MENU")
add_body("Perancangan menu mendefinisikan peta navigasi antarmuka pada dua portal utama sistem:")
add_h2("4.3.1 Struktur Navigasi Aplikasi Kasir (POS Dashboard)")
add_bullet(" Navigasi utama kasir untuk memantau daftar antrean pesanan pelanggan secara realtime, menyaring status, memproses pembayaran tunai, dan mencetak struk.", "1. Menu Kasir:")
add_bullet(" Mengelola katalog produk minuman dan makanan, mengatur harga dasar, mengelola kategori, serta mengonfigurasi varian atau modifier.", "2. Menu Menu (Produk):")
add_bullet(" Mengelola daftar meja makan di kedai, memantau status meja, dan mencetak stiker QR Code masing-masing meja.", "3. Menu Meja:")
add_bullet(" Menampilkan rekapitulasi penjualan, total omzet pendapatan harian/bulanan, dan grafik tren transaksi.", "4. Menu Laporan:")
add_bullet(" Menambah staf kasir baru, memperbarui sandi/role, dan menghapus akun pengguna.", "5. Menu Akun:")

add_h2("4.3.2 Struktur Navigasi Web Pelanggan (QR-Web Self-Ordering)")
add_bullet(" Tampilan daftar menu lengkap beserta filter kategori yang langsung terbuka di browser pelanggan saat memindai QR Code meja.", "1. Halaman Menu Digital:")
add_bullet(" Jendela interaktif untuk memilih preferensi sajian (contoh: Pilihan Dingin/Panas, Level Manis).", "2. Modal Pilihan Modifier:")
add_bullet(" Menampilkan ringkasan pesanan, pengaturan jumlah (+/-), input catatan khusus, input nomor WhatsApp pelanggan, dan opsi pembayaran QRIS atau Tunai di Kasir.", "3. Modal Keranjang & Checkout:")
add_diag("Structure_Menu.png", "Gambar 4.2 Diagram Struktur Menu Sistem Kedai TehYan", width=Inches(5.8))

add_h1("4.4 MODEL PERANCANGAN USE CASE BUSINESS SISTEM BARU")
add_body("Model use case business menggambarkan fungsionalitas sistem baru dari sudut pandang interaksi aktor (Admin, Kasir, dan Pelanggan):")
add_diag("Use_Case_Diagram.png", "Gambar 4.3 Use Case Diagram Sistem Kedai TehYan", width=Inches(5.8))

add_h2("4.4.1 Class Diagram Sistem Informasi Point of Sale & Self-Ordering Kedai TehYan")
add_body("Class Diagram mendeskripsikan struktur entitas data yang diimplementasikan dalam skema database sistem:")
add_bullet(" Menyimpan kredensial dan hak akses staf kedai (id, name, email, role, createdAt).", "1. Class User:")
add_bullet(" Pengelompokan jenis produk (id, name, description).", "2. Class Category:")
add_bullet(" Informasi komprehensif produk makanan/minuman (id, name, price, stock, isStockTracked, isAvailable, categoryId).", "3. Class Product:")
add_bullet(" Relasi opsi kustomisasi produk seperti suhu penyajian atau topping tambahan.", "4. Class ProductModifier & ModifierOption:")
add_bullet(" Representasi meja fisik kedai beserta tautan kode QR unik (id, number, qrCodeUrl, status).", "5. Class Table:")
add_bullet(" Header transaksi pesanan (id, orderNumber, tableId, customerWa, totalAmount, status, notes).", "6. Class Order:")
add_bullet(" Rincian per item pesanan (id, orderId, productId, quantity, unitPrice, subtotal, modifiers, notes).", "7. Class OrderItem:")
add_bullet(" Pencatatan verifikasi finansial (id, orderId, amount, change, method, status, transactionId).", "8. Class Payment:")
add_diag("Class_Diagram.png", "Gambar 4.4 Class Diagram Sistem Kedai TehYan", width=Inches(5.8))

add_h2("4.4.2 Sequence Diagram Use Case Sistem Informasi Kedai TehYan")
add_body("Rangkaian interaksi use case diuraikan melalui sequence diagram berikut:")

add_body("Menggambarkan verifikasi email dan password kasir/admin melalui Firebase Authentication SDK dan validasi profil di database.", "a. Sequence Diagram Use Case Login: ")
add_diag("Seq_Login.png", "Gambar 4.5 Sequence Diagram Login", width=Inches(5.0))

add_body("Menggambarkan alur penambahan item minuman/makanan baru oleh Admin ke basis data melalui antarmuka MenuManager.", "b. Sequence Diagram Use Case Menambah Menu / Produk: ")
add_diag("Seq_Tambah_Menu.png", "Gambar 4.6 Sequence Diagram Menambah Menu", width=Inches(5.0))

add_body("Menggambarkan alur perbaruan informasi produk seperti perubahan harga, ketersediaan stok, dan nama produk.", "c. Sequence Diagram Use Case Mengubah Menu / Produk: ")
add_diag("Seq_Ubah_Menu.png", "Gambar 4.7 Sequence Diagram Mengubah Menu", width=Inches(5.0))

add_body("Menggambarkan penghapusan rekaman produk dari sistem katalog kasir.", "d. Sequence Diagram Use Case Menghapus Menu / Produk: ")
add_diag("Seq_Hapus_Menu.png", "Gambar 4.8 Sequence Diagram Menghapus Menu", width=Inches(5.0))

add_body("Menggambarkan konfigurasi kelompok menu dan pengaturan varian (misalnya pilihan Dingin/Panas atau opsi gula).", "e. Sequence Diagram Use Case Mengelola Kategori & Modifier: ")
add_diag("Seq_Kelola_Kategori_Modifier.png", "Gambar 4.9 Sequence Diagram Mengelola Kategori & Modifier", width=Inches(5.0))

add_body("Menggambarkan pendaftaran nomor meja fisik dan pembuatan kode QR otomatis yang mengarah pada URL pemesanan mandiri.", "f. Sequence Diagram Use Case Mengelola Meja & Generate QR Code: ")
add_diag("Seq_Kelola_Meja_QR.png", "Gambar 4.10 Sequence Diagram Mengelola Meja & QR Code", width=Inches(5.0))

add_body("Menggambarkan pengalaman pelanggan dalam memindai QR Code, memilih menu, mengisi nomor WhatsApp, dan mengirimkan pesanan ke kasir.", "g. Sequence Diagram Use Case Pemesanan Mandiri oleh Pelanggan (QR Web): ")
add_diag("Seq_Pemesanan_Mandiri_QR.png", "Gambar 4.11 Sequence Diagram Pemesanan Mandiri Pelanggan", width=Inches(5.0))

add_body("Menggambarkan pemanggilan API Midtrans untuk menghasilkan kode QRIS dinamis dan penerimaan notifikasi settlement pembayaran secara otomatis via Webhook.", "h. Sequence Diagram Use Case Pembayaran via QRIS (Midtrans Gateway): ")
add_diag("Seq_Pembayaran_QRIS.png", "Gambar 4.12 Sequence Diagram Pembayaran via QRIS", width=Inches(5.0))

add_body("Menggambarkan alur kasir menerima uang tunai dari pelanggan, mencatat transaksi lunas di sistem POS, dan mencetak struk thermal 80mm secara otomatis.", "i. Sequence Diagram Use Case Pembayaran Tunai di Kasir & Cetak Struk: ")
add_diag("Seq_Pembayaran_Tunai_Struk.png", "Gambar 4.13 Sequence Diagram Pembayaran Tunai & Cetak Struk", width=Inches(5.0))

add_body("Menggambarkan kasir mengubah progres pesanan (dari Menunggu -> Diproses -> Siap Saji -> Selesai) yang disinkronisasikan ke layar pelanggan.", "j. Sequence Diagram Use Case Pembaruan Status Pesanan: ")
add_diag("Seq_Update_Status_Pesanan.png", "Gambar 4.14 Sequence Diagram Pembaruan Status Pesanan", width=Inches(5.0))

add_body("Menggambarkan penambahan akun staf baru melalui Firebase Admin SDK dan pencatatan peran (Admin/Kasir) di database.", "k. Sequence Diagram Use Case Menambah Akun Pengguna: ")
add_diag("Seq_Tambah_User.png", "Gambar 4.15 Sequence Diagram Menambah Akun Pengguna", width=Inches(5.0))

add_body("Menggambarkan perubahan nama profil staf atau perubahan wewenang hak akses peran (Role) pengguna.", "l. Sequence Diagram Use Case Mengubah Role / Akun Pengguna: ")
add_diag("Seq_Ubah_User.png", "Gambar 4.16 Sequence Diagram Mengubah Role / Akun Pengguna", width=Inches(5.0))

add_body("Menggambarkan penghapusan akun staf dari Firebase Authentication dan tabel pengguna di database.", "m. Sequence Diagram Use Case Menghapus Akun Pengguna: ")
add_diag("Seq_Hapus_User.png", "Gambar 4.17 Sequence Diagram Menghapus Akun Pengguna", width=Inches(5.0))

add_body("Menggambarkan Admin mengakses data transaksi penjualan, perhitungan total omzet harian, dan grafik ringkasan keuangan.", "n. Sequence Diagram Use Case Melihat Laporan & Rekap Penjualan: ")
add_diag("Seq_Laporan_Penjualan.png", "Gambar 4.18 Sequence Diagram Melihat Laporan & Rekap Penjualan", width=Inches(5.0))

add_h1("4.5 LINGKUNGAN OPERASIONAL")
add_h2("4.5.1 Perangkat Lunak (Software Environment)")
add_bullet(" Web browser modern (Google Chrome, Apple Safari, Mozilla Firefox, Microsoft Edge) pada OS Android, iOS, Windows, atau macOS.", "1. Sisi Klien:")
add_bullet(" Node.js runtime (v20.x), Express.js framework, React 18, Next.js 14, Tailwind CSS 3.4, Prisma ORM 5.x.", "2. Sisi Server & Framework:")
add_bullet(" Vercel Serverless Hosting, TiDB Serverless Cloud (MySQL Protocol), Firebase Authentication, Midtrans Core API Gateway.", "3. Layanan Cloud & Database:")

add_h2("4.5.2 Perangkat Keras (Hardware Environment)")
add_bullet(" PC/Laptop/Tablet/Smartphone dengan RAM minimal 2 GB (disarankan 4 GB) dan koneksi internet stabil.", "1. Perangkat Kasir:")
add_bullet(" Printer thermal ukuran 58mm atau 80mm yang mendukung antarmuka cetak ESC-POS.", "2. Printer Kasir:")
add_bullet(" Smartphone berbasis Android atau iOS yang memiliki kamera aktif untuk memindai kode QR.", "3. Perangkat Pelanggan:")
add_bullet(" Jaringan Wi-Fi kedai atau koneksi seluler 4G/5G dengan kecepatan minimal 5 Mbps.", "4. Jaringan Internet:")

add_h2("4.5.3 Karakteristik Pengguna")
add_bullet(" Pemilik kedai yang memiliki hak akses menyeluruh atas konfigurasi harga, data master, staf, dan laporan keuangan.", "1. Administrator:")
add_bullet(" Staf operasional kedai yang bertugas memproses transaksi pembayaran di kasir, mencetak struk, dan mengubah status pemrosesan pesanan.", "2. Kasir:")
add_bullet(" Konsumen umum kedai yang mengakses web menu digital melalui pemindaian QR Code meja tanpa perlu registrasi akun.", "3. Pelanggan:")

# --- 4.6 FULL PROTOTYPE INTERFACES WITH TABLES AND IMAGES ---
add_h1("4.6 PROTOTYPE ANTARMUKA")
add_body("Perancangan antarmuka pengguna (User Interface) memvisualisasikan wujud tata letak grafis, formulir masukan, dan tombol interaksi pada setiap modul sistem:")

# 4.6.1
add_h2("4.6.1 Antarmuka Login")
add_body("Antarmuka Login berfungsi sebagai gerbang keamanan bagi staf Kasir dan Administrator untuk masuk ke sistem POS menggunakan otentikasi Firebase yang terenkripsi.")
add_ui_table([
    ("Email Input", "Text Field (Email)", "Memasukkan alamat email terdaftar staf kasir/admin"),
    ("Password Input", "Password Field", "Memasukkan kata sandi rahasia akun"),
    ("Tombol Masuk", "Button (Submit)", "Memicu proses autentikasi dan pembuatan token JWT"),
    ("Latar Belakang", "Graphic Mural", "Ilustrasi visual khas Kedai TehYan Depok")
])
add_ui_img("UI_4_6_1_Login.jpg", "Gambar 4.19 Prototype Antarmuka Login Staf POS", width=Inches(4.8))

# 4.6.2
add_h2("4.6.2 Antarmuka Kasir (Cashier View)")
add_body("Antarmuka Kasir merupakan pusat kendali operasional harian. Kasir dapat memantau pesanan masuk secara realtime, menyaring status, memproses pembayaran tunai, dan mencetak bukti struk.")
add_ui_table([
    ("Tab Filter Status", "Filter Tabs", "Menyaring kartu pesanan: Aktif, Belum Bayar, Lunas, Dapur"),
    ("Daftar Pesanan", "Card List", "Menampilkan nomor meja, ID order, total harga, dan status"),
    ("Panel Detail", "Detail View", "Rincian produk, catatan pemesan, nomor WhatsApp"),
    ("Tombol Bayar", "Action Button", "Membuka modal penerimaan uang tunai dan kembalian"),
    ("Tombol Cetak", "Action Button", "Memicu printer thermal 80mm mencetak struk kasir")
])
add_ui_img("UI_4_6_2_Kasir_View.jpg", "Gambar 4.20 Prototype Antarmuka Kasir (Cashier View)", width=Inches(5.2))

# 4.6.3
add_h2("4.6.3 Antarmuka Manajemen Menu & Modifier")
add_body("Antarmuka Manajemen Menu memungkinkan Administrator menambah, memperbarui harga, memantau stok produk, serta mengatur varian kustomisasi seperti pilihan Dingin/Panas.")
add_ui_table([
    ("Toolbar Aksi", "Button & Search", "Tombol '+ Tambah Produk', 'Kelola Kategori', dan kolom cari"),
    ("Statistik Geser", "Scrollable Badges", "Menampilkan total produk, stok tersedia, dan nonaktif"),
    ("Tabel Menu", "Data Table", "Daftar foto produk, nama, kategori, harga, stok, aksi edit/hapus"),
    ("Modal Modifier", "Modal Dialog", "Editor opsi varian (suhu panas/dingin dan harga tambahan)")
])
add_ui_img("UI_4_6_3_Manajemen_Menu.jpg", "Gambar 4.21 Prototype Antarmuka Manajemen Menu & Modifier", width=Inches(5.2))

# 4.6.4
add_h2("4.6.4 Antarmuka Manajemen Meja & Cetak QR Code")
add_body("Antarmuka Manajemen Meja menampilkan tata letak meja fisik kedai, pemantauan status ketersediaan meja, serta fasilitas pengunduhan dan pencetakan stiker QR Code meja.")
add_ui_table([
    ("Form Tambah Meja", "Input & Button", "Memasukkan nomor meja baru (contoh: Meja 05)"),
    ("Grid Kartu Meja", "Card Grid", "Warna Hijau (Tersedia) dan Kuning (Terisi oleh pelanggan)"),
    ("Modal Pratinjau QR", "Popup Modal", "Menampilkan gambar QR Code unik yang terhubung ke URL meja"),
    ("Tombol Cetak Stiker", "Button", "Mencetak stiker QR Code untuk ditempel di meja fisik")
])
add_ui_img("UI_4_6_4_Manajemen_Meja.jpg", "Gambar 4.22 Prototype Antarmuka Manajemen Meja & Cetak QR Code", width=Inches(5.2))

# 4.6.5
add_h2("4.6.5 Antarmuka Self-Ordering QR Web Pelanggan")
add_body("Antarmuka Self-Ordering terbuka di peramban ponsel pelanggan ketika memindai stiker QR Code di meja makan. Menampilkan katalog digital responsif tanpa perlu instalasi aplikasi.")
add_ui_table([
    ("Banner Meja", "Header Banner", "Menampilkan nomor meja aktif pelanggan (contoh: MEJA 02)"),
    ("Live Tracking Banner", "Status Banner", "Menampilkan status pesanan live (Menunggu / Diproses Dapur)"),
    ("Filter Kategori", "Category Chips", "Pilihan kategori cepat (Semua, Teh Spesial, Kopi, Camilan)"),
    ("Katalog Produk", "Product Cards", "Foto sajian, nama menu, harga, dan tombol '+ Tambah'"),
    ("Modal Varian Suhu", "Modal Dialog", "Pilihan sajian Dingin atau Panas beserta tambahan gula")
])
add_ui_img("UI_4_6_5_Self_Ordering_QR.jpg", "Gambar 4.23 Prototype Antarmuka Self-Ordering QR Web Pelanggan", width=Inches(4.8))

# 4.6.6
add_h2("4.6.6 Antarmuka Keranjang Belanja & Pembayaran QRIS")
add_body("Antarmuka Keranjang Belanja memungkinkan pelanggan meninjau rincian sajian, mengatur kuantitas, memasukkan instruksi khusus, nomor WhatsApp, serta memilih metode pembayaran QRIS.")
add_ui_table([
    ("Rincian Pesanan", "Item List", "Daftar menu dengan tombol pengatur jumlah (- dan +)"),
    ("Catatan Khusus", "Textarea", "Input instruksi pemesan (contoh: 'Es dipisah, sedikit manis')"),
    ("Nomor WhatsApp", "Tel Input", "Nomor WA pelanggan untuk verifikasi dan konfirmasi"),
    ("Tombol Bayar QRIS", "Button (Primary)", "Memunculkan kode QRIS dinamis Midtrans secara otomatis"),
    ("Tombol Bayar Kasir", "Button (Secondary)", "Opsi pembayaran tunai langsung di meja kasir")
])
add_ui_img("UI_4_6_6_Keranjang_QRIS.jpg", "Gambar 4.24 Prototype Antarmuka Keranjang Belanja & Pembayaran QRIS", width=Inches(4.8))

# 4.6.7
add_h2("4.6.7 Antarmuka Laporan Penjualan")
add_body("Antarmuka Laporan Penjualan menyajikan transparansi data keuangan dan statistik operasional kedai untuk membantu evaluasi bisnis pemilik kedai.")
add_ui_table([
    ("Filter Tanggal", "Date Range Picker", "Memilih rentang tanggal transaksi yang akan direkap"),
    ("Kartu Ringkasan", "Stat Cards", "Total Omzet Pendapatan, Volume Pesanan, Rata-rata Transaksi"),
    ("Grafik Penjualan", "Bar Chart", "Visualisasi tren penjualan harian"),
    ("Tabel Riwayat", "Data Table", "Rekapitulasi transaksi lengkap dengan metode bayar dan status")
])
add_ui_img("UI_4_6_7_Laporan_Penjualan.jpg", "Gambar 4.25 Prototype Antarmuka Laporan Penjualan", width=Inches(5.2))

# 4.6.8
add_h2("4.6.8 Antarmuka Manajemen Akun & Hak Akses")
add_body("Antarmuka Manajemen Akun digunakan oleh Administrator untuk mendaftarkan staf baru, mengatur wewenang peran (Role: Admin / Kasir), mengubah kata sandi, dan menonaktifkan akun.")
add_ui_table([
    ("Tombol Tambah Akun", "Button", "Membuka formulir modal pendaftaran staf baru"),
    ("Tabel Pengguna", "Data Table", "Daftar nama staf, alamat email, badge peran wewenang (Role)"),
    ("Badge Role", "Role Badges", "Warna Oranye untuk ADMIN dan Warna Biru untuk CASHIER"),
    ("Form Modal Akun", "Modal Dialog", "Input nama, email, sandi baru, dan dropdown pemilihan Role"),
    ("Aksi Baris", "Table Actions", "Tombol 'Edit' untuk ubah wewenang dan 'Hapus' untuk nonaktifkan")
])
add_ui_img("UI_4_6_8_Manajemen_Akun.jpg", "Gambar 4.26 Prototype Antarmuka Manajemen Akun & Hak Akses", width=Inches(5.2))

out_docx = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Bab4_Perancangan_Sistem_TehYan.docx"
doc.save(out_docx)
print("Updated Bab 4 DOCX with complete 4.6 Prototype Interfaces successfully!")