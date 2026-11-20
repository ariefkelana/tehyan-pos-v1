import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

doc = docx.Document()

# Set standard margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

img_dir = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\diagrams_bab4"

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    p.paragraph_format.space_after = Pt(14)

def add_heading1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = True
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)

def add_heading2(text):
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

def add_image_with_caption(img_name, caption_text, width=Inches(5.5)):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(2)
    img_path = os.path.join(img_dir, img_name)
    if os.path.exists(img_path):
        p_img.add_run().add_picture(img_path, width=width)
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap = p_cap.add_run(caption_text)
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(10)
    run_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

# --- Document Building ---
add_title("BAB IV\nPERANCANGAN SISTEM")

add_heading1("4.1 PERANCANGAN")
add_body("Perancangan sistem merupakan tahapan penerjemahan hasil analisis kebutuhan ke dalam representasi desain arsitektur teknis perangkat lunak sebelum tahap konstruksi kode. Sistem Informasi Point of Sale (POS) dan Pemesanan Mandiri (Self-Ordering) Kedai TehYan dirancang menggunakan arsitektur modern berbasis Cloud-Native, memisahkan antarmuka kasir (Desktop/Mobile POS), portal mandiri pelanggan (QR Web Customer), dan layanan Backend Serverless API.")
add_body("Arsitektur sistem mengintegrasikan komponen-komponen utama sebagai berikut:")
add_bullet(" Dibangun menggunakan React.js dan Vite dengan desain antarmuka responsif (mendukung desktop kasir dan perangkat mobile kasir).", "1. Frontend Kasir (POS):")
add_bullet(" Dibangun menggunakan Next.js (App Router) yang dioptimasi untuk perangkat seluler tanpa perlu instalasi aplikasi (zero-install).", "2. Frontend Pelanggan (QR-Web):")
add_bullet(" RESTful API berbasis Node.js dan Express.js yang di-deploy pada infrastruktur Vercel Serverless Function.", "3. Backend Service:")
add_bullet(" TiDB Serverless (MySQL-Compatible Distributed SQL Database) yang dikelola melalui Prisma ORM.", "4. Basis Data Terdistribusi:")
add_bullet(" Firebase Authentication (Client SDK & Admin SDK) untuk otentikasi berbasis token JWT terenkripsi.", "5. Autentikasi & Keamanan:")
add_bullet(" Midtrans Core API untuk memfasilitasi pembayaran QRIS secara dinamis dan otomatis (settlement webhook).", "6. Payment Gateway:")

add_heading1("4.2 PERANCANGAN MODUL (STRUCTURE CHART)")
add_body("Perancangan modul menggambarkan hierarki pemanggilan fungsi dan modularisasi komponen perangkat lunak dari tingkat puncak hingga tingkat terendah. Struktur chart sistem membagi arsitektur menjadi 5 sub-modul fungsional utama:")
add_bullet(" Bertanggung jawab atas verifikasi identitas kasir dan administrator melalui integrasi Firebase Auth dan pembatasan peran (Role-Based Access Control) meliputi fungsi login, verifikasi token, dan manajemen akun staf.", "a. Modul Akun & Autentikasi:")
add_bullet(" Bertanggung jawab atas pengelolaan data master meliputi kategori produk, katalog minuman/makanan, varian (modifiers seperti Panas/Dingin, Level Gula), serta registrasi meja fisik beserta pembuatan QR Code unik.", "b. Modul Katalog Menu & Meja:")
add_bullet(" Bertanggung jawab memproses alur pesanan dari sisi kasir (on-site order) maupun pesanan mandiri pelanggan via scan QR meja, kalkulasi subtotal otomatis, serta pelacakan siklus hidup pesanan (Pending -> Paid -> Preparing -> Ready -> Served).", "c. Modul Transaksi & Pemesanan:")
add_bullet(" Menangani verifikasi pembayaran tunai di kasir serta pembuatan transaksi QRIS dinamis melalui API Midtrans dengan verifikasi status pembayaran otomatis melalui webhook callback serta penerbitan struk thermal.", "d. Modul Pembayaran & Gateway:")
add_bullet(" Menyediakan rekapitulasi data penjualan, grafik pendapatan harian, produk terlaris, serta ekspor ringkasan penjualan harian/bulanan.", "e. Modul Laporan & Analitik:")
add_image_with_caption("Structure_Chart.png", "Gambar 4.1 Structure Chart Sistem Kedai TehYan", width=Inches(5.8))

add_heading1("4.3 PERANCANGAN MENU")
add_body("Perancangan menu mendefinisikan peta navigasi antarmuka pada dua portal utama sistem:")
add_heading2("4.3.1 Struktur Navigasi Aplikasi Kasir (POS Dashboard)")
add_bullet(" Navigasi utama kasir untuk memantau daftar antrean pesanan pelanggan secara realtime, menyaring status (Aktif, Belum Bayar, Lunas, Dapur), memproses pembayaran tunai, dan mencetak struk.", "1. Menu Kasir:")
add_bullet(" Mengelola katalog produk minuman dan makanan, mengatur harga dasar, mengelola kategori, serta mengonfigurasi varian atau modifier.", "2. Menu Menu (Produk):")
add_bullet(" Mengelola daftar meja makan di kedai, memantau status meja (Tersedia/Terisi), dan mencetak stiker QR Code masing-masing meja.", "3. Menu Meja:")
add_bullet(" Menampilkan rekapitulasi penjualan, total omzet pendapatan harian/bulanan, dan grafik tren transaksi.", "4. Menu Laporan:")
add_bullet(" Menambah staf kasir baru, memperbarui sandi/role, dan menghapus akun pengguna.", "5. Menu Akun:")

add_heading2("4.3.2 Struktur Navigasi Web Pelanggan (QR-Web Self-Ordering)")
add_bullet(" Tampilan daftar menu lengkap beserta filter kategori yang langsung terbuka di browser pelanggan saat memindai QR Code meja.", "1. Halaman Menu Digital:")
add_bullet(" Jendela interaktif untuk memilih preferensi sajian (contoh: Pilihan Dingin/Panas, Level Manis).", "2. Modal Pilihan Modifier:")
add_bullet(" Menampilkan ringkasan pesanan, pengaturan jumlah (+/-), input catatan khusus, input nomor WhatsApp pelanggan, dan opsi pembayaran QRIS atau Tunai di Kasir.", "3. Modal Keranjang & Checkout:")
add_image_with_caption("Structure_Menu.png", "Gambar 4.2 Diagram Struktur Menu Sistem Kedai TehYan", width=Inches(5.8))

add_heading1("4.4 MODEL PERANCANGAN USE CASE BUSINESS SISTEM BARU")
add_body("Model use case business menggambarkan fungsionalitas sistem baru dari sudut pandang interaksi aktor (Admin, Kasir, dan Pelanggan):")
add_image_with_caption("Use_Case_Diagram.png", "Gambar 4.3 Use Case Diagram Sistem Kedai TehYan", width=Inches(5.8))

add_heading2("4.4.1 Class Diagram Sistem Informasi Point of Sale & Self-Ordering Kedai TehYan")
add_body("Class Diagram mendeskripsikan struktur entitas data yang diimplementasikan dalam skema database sistem:")
add_bullet(" Menyimpan kredensial dan hak akses staf kedai (id, name, email, role, createdAt).", "1. Class User:")
add_bullet(" Pengelompokan jenis produk (id, name, description).", "2. Class Category:")
add_bullet(" Informasi komprehensif produk makanan/minuman (id, name, price, stock, isStockTracked, isAvailable, categoryId).", "3. Class Product:")
add_bullet(" Relasi opsi kustomisasi produk seperti suhu penyajian atau topping tambahan.", "4. Class ProductModifier & ModifierOption:")
add_bullet(" Representasi meja fisik kedai beserta tautan kode QR unik (id, number, qrCodeUrl, status).", "5. Class Table:")
add_bullet(" Header transaksi pesanan (id, orderNumber, tableId, customerWa, totalAmount, status, notes).", "6. Class Order:")
add_bullet(" Rincian per item pesanan (id, orderId, productId, quantity, unitPrice, subtotal, modifiers, notes).", "7. Class OrderItem:")
add_bullet(" Pencatatan verifikasi finansial (id, orderId, amount, change, method, status, transactionId).", "8. Class Payment:")
add_image_with_caption("Class_Diagram.png", "Gambar 4.4 Class Diagram Sistem Kedai TehYan", width=Inches(5.8))

add_heading2("4.4.2 Sequence Diagram Use Case Sistem Informasi Kedai TehYan")
add_body("Rangkaian interaksi use case diuraikan melalui sequence diagram berikut:")

add_body("Menggambarkan verifikasi email dan password kasir/admin melalui Firebase Authentication SDK dan validasi profil di database.", "a. Sequence Diagram Use Case Login: ")
add_image_with_caption("Seq_Login.png", "Gambar 4.5 Sequence Diagram Login", width=Inches(5.0))

add_body("Menggambarkan alur penambahan item minuman/makanan baru oleh Admin ke basis data melalui antarmuka MenuManager.", "b. Sequence Diagram Use Case Menambah Menu / Produk: ")
add_image_with_caption("Seq_Tambah_Menu.png", "Gambar 4.6 Sequence Diagram Menambah Menu", width=Inches(5.0))

add_body("Menggambarkan alur perbaruan informasi produk seperti perubahan harga, ketersediaan stok, dan nama produk.", "c. Sequence Diagram Use Case Mengubah Menu / Produk: ")
add_image_with_caption("Seq_Ubah_Menu.png", "Gambar 4.7 Sequence Diagram Mengubah Menu", width=Inches(5.0))

add_body("Menggambarkan penghapusan rekaman produk dari sistem katalog kasir.", "d. Sequence Diagram Use Case Menghapus Menu / Produk: ")
add_image_with_caption("Seq_Hapus_Menu.png", "Gambar 4.8 Sequence Diagram Menghapus Menu", width=Inches(5.0))

add_body("Menggambarkan konfigurasi kelompok menu dan pengaturan varian (misalnya pilihan Dingin/Panas atau opsi gula).", "e. Sequence Diagram Use Case Mengelola Kategori & Modifier: ")
add_image_with_caption("Seq_Kelola_Kategori_Modifier.png", "Gambar 4.9 Sequence Diagram Mengelola Kategori & Modifier", width=Inches(5.0))

add_body("Menggambarkan pendaftaran nomor meja fisik dan pembuatan kode QR otomatis yang mengarah pada URL pemesanan mandiri.", "f. Sequence Diagram Use Case Mengelola Meja & Generate QR Code: ")
add_image_with_caption("Seq_Kelola_Meja_QR.png", "Gambar 4.10 Sequence Diagram Mengelola Meja & QR Code", width=Inches(5.0))

add_body("Menggambarkan pengalaman pelanggan dalam memindai QR Code, memilih menu, mengisi nomor WhatsApp, dan mengirimkan pesanan ke kasir.", "g. Sequence Diagram Use Case Pemesanan Mandiri oleh Pelanggan (QR Web): ")
add_image_with_caption("Seq_Pemesanan_Mandiri_QR.png", "Gambar 4.11 Sequence Diagram Pemesanan Mandiri Pelanggan", width=Inches(5.0))

add_body("Menggambarkan pemanggilan API Midtrans untuk menghasilkan kode QRIS dinamis dan penerimaan notifikasi settlement pembayaran secara otomatis via Webhook.", "h. Sequence Diagram Use Case Pembayaran via QRIS (Midtrans Gateway): ")
add_image_with_caption("Seq_Pembayaran_QRIS.png", "Gambar 4.12 Sequence Diagram Pembayaran via QRIS", width=Inches(5.0))

add_body("Menggambarkan alur kasir menerima uang tunai dari pelanggan, mencatat transaksi lunas di sistem POS, dan mencetak struk thermal 80mm secara otomatis.", "i. Sequence Diagram Use Case Pembayaran Tunai di Kasir & Cetak Struk: ")
add_image_with_caption("Seq_Pembayaran_Tunai_Struk.png", "Gambar 4.13 Sequence Diagram Pembayaran Tunai & Cetak Struk", width=Inches(5.0))

add_body("Menggambarkan kasir mengubah progres pesanan (dari Menunggu -> Diproses -> Siap Saji -> Selesai) yang disinkronisasikan ke layar pelanggan.", "j. Sequence Diagram Use Case Pembaruan Status Pesanan: ")
add_image_with_caption("Seq_Update_Status_Pesanan.png", "Gambar 4.14 Sequence Diagram Pembaruan Status Pesanan", width=Inches(5.0))

add_body("Menggambarkan penambahan akun staf baru melalui Firebase Admin SDK dan pencatatan peran (Admin/Kasir) di database.", "k. Sequence Diagram Use Case Menambah Akun Pengguna: ")
add_image_with_caption("Seq_Tambah_User.png", "Gambar 4.15 Sequence Diagram Menambah Akun Pengguna", width=Inches(5.0))

add_body("Menggambarkan perubahan nama profil staf atau perubahan wewenang hak akses peran (Role) pengguna.", "l. Sequence Diagram Use Case Mengubah Role / Akun Pengguna: ")
add_image_with_caption("Seq_Ubah_User.png", "Gambar 4.16 Sequence Diagram Mengubah Role / Akun Pengguna", width=Inches(5.0))

add_body("Menggambarkan penghapusan akun staf dari Firebase Authentication dan tabel pengguna di database.", "m. Sequence Diagram Use Case Menghapus Akun Pengguna: ")
add_image_with_caption("Seq_Hapus_User.png", "Gambar 4.17 Sequence Diagram Menghapus Akun Pengguna", width=Inches(5.0))

add_body("Menggambarkan Admin mengakses data transaksi penjualan, perhitungan total omzet harian, dan grafik ringkasan keuangan.", "n. Sequence Diagram Use Case Melihat Laporan & Rekap Penjualan: ")
add_image_with_caption("Seq_Laporan_Penjualan.png", "Gambar 4.18 Sequence Diagram Melihat Laporan & Rekap Penjualan", width=Inches(5.0))

add_heading1("4.5 LINGKUNGAN OPERASIONAL")
add_heading2("4.5.1 Perangkat Lunak (Software Environment)")
add_bullet(" Web browser modern (Google Chrome, Apple Safari, Mozilla Firefox, Microsoft Edge) pada OS Android, iOS, Windows, atau macOS.", "1. Sisi Klien:")
add_bullet(" Node.js runtime (v20.x), Express.js framework, React 18, Next.js 14, Tailwind CSS 3.4, Prisma ORM 5.x.", "2. Sisi Server & Framework:")
add_bullet(" Vercel Serverless Hosting, TiDB Serverless Cloud (MySQL Protocol), Firebase Authentication, Midtrans Core API Gateway.", "3. Layanan Cloud & Database:")

add_heading2("4.5.2 Perangkat Keras (Hardware Environment)")
add_bullet(" PC/Laptop/Tablet/Smartphone dengan RAM minimal 2 GB (disarankan 4 GB) dan koneksi internet stabil.", "1. Perangkat Kasir:")
add_bullet(" Printer thermal ukuran 58mm atau 80mm yang mendukung antarmuka cetak ESC-POS.", "2. Printer Kasir:")
add_bullet(" Smartphone berbasis Android atau iOS yang memiliki kamera aktif untuk memindai kode QR.", "3. Perangkat Pelanggan:")
add_bullet(" Jaringan Wi-Fi kedai atau koneksi seluler 4G/5G dengan kecepatan minimal 5 Mbps.", "4. Jaringan Internet:")

add_heading2("4.5.3 Karakteristik Pengguna")
add_bullet(" Pemilik kedai yang memiliki hak akses menyeluruh atas konfigurasi harga, data master, staf, dan laporan keuangan.", "1. Administrator:")
add_bullet(" Staf operasional kedai yang bertugas memproses transaksi pembayaran di kasir, mencetak struk, dan mengubah status pemrosesan pesanan.", "2. Kasir:")
add_bullet(" Konsumen umum kedai yang mengakses web menu digital melalui pemindaian QR Code meja tanpa perlu registrasi akun.", "3. Pelanggan:")

add_heading1("4.6 PROTOTYPE ANTARMUKA")
add_bullet(" Antarmuka autentikasi email dan kata sandi khusus staf kasir dan pemilik dengan tema visual kedai.", "4.6.1 Antarmuka Login:")
add_bullet(" Pusat kendali antrean pesanan masuk, pemisahan tab status pesanan, serta modal detail pesanan pelanggan.", "4.6.2 Antarmuka Kasir (Cashier View):")
add_bullet(" Pengelolaan produk, pemantauan stok, pengaturan harga, dan kustomisasi varian minuman.", "4.6.3 Antarmuka Manajemen Menu & Modifier:")
add_bullet(" Tampilan status ketersediaan meja makan serta fungsi pengunduhan stiker kode QR meja.", "4.6.4 Antarmuka Manajemen Meja & Cetak QR Code:")
add_bullet(" Tampilan katalog digital responsif di layar ponsel pelanggan beserta modal kustomisasi varian (dingin/panas).", "4.6.5 Antarmuka Self-Ordering QR Web Pelanggan:")
add_bullet(" Ringkasan keranjang belanja, kolom instruksi/catatan, input nomor WhatsApp, dan opsi pembayaran QRIS.", "4.6.6 Antarmuka Keranjang Belanja & Pembayaran QRIS:")
add_bullet(" Visualisasi grafik batang omzet harian dan tabel rekapan riwayat penjualan kedai.", "4.6.7 Antarmuka Laporan Penjualan:")
add_bullet(" Formulir penambahan staf baru, perubahan peran wewenang (Role), dan pengelolaan akses akun.", "4.6.8 Antarmuka Manajemen Akun & Hak Akses:")

output_docx = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Bab4_Perancangan_Sistem_TehYan.docx"
doc.save(output_docx)
print("Updated Bab 4 DOCX with embedded diagrams successfully!")