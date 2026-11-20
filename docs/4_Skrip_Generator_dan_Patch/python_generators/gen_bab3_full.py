# File: gen_bab3_full.py
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

doc = docx.Document()

# Set standard margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

img_dir = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Activity_Diagrams_JPG"

def set_cell_border(cell, **kwargs):
    """
    Set cell borders: top, bottom, left, right
    """
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = 'w:{}'.format(edge)
            element = OxmlElement(tag)
            element.set(qn('w:val'), edge_data.get('val', 'single'))
            element.set(qn('w:sz'), str(edge_data.get('sz', 4)))
            element.set(qn('w:space'), '0')
            element.set(qn('w:color'), edge_data.get('color', 'auto'))
            tcBorders.append(element)
    tcPr.append(tcBorders)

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

def add_img(img_name, caption_text, width=Inches(4.8)):
    img_path = os.path.join(img_dir, img_name)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.add_run().add_picture(img_path, width=width)
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap = p_cap.add_run(caption_text)
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(10)
    run_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

def add_scenario_table(uc_name, actor, pre, post, steps_normal, steps_alt="Tidak ada skenario alternatif."):
    table = doc.add_table(rows=6, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = [
        ("Nama Use Case", uc_name),
        ("Aktor", actor),
        ("Kondisi Awal (Pre-condition)", pre),
        ("Kondisi Akhir (Post-condition)", post),
        ("Skenario Normal", steps_normal),
        ("Skenario Alternatif", steps_alt)
    ]
    
    border_setting = {'val': 'single', 'sz': 4, 'color': '888888'}
    
    for i, (k, v) in enumerate(headers):
        row = table.rows[i]
        c0 = row.cells[0]
        c1 = row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        
        set_cell_border(c0, top=border_setting, bottom=border_setting, left=border_setting, right=border_setting)
        set_cell_border(c1, top=border_setting, bottom=border_setting, left=border_setting, right=border_setting)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(k)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(10)
        r0.font.bold = True
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(v)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10)
        
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(4)

# ==================== DOKUMEN UTAMA ====================
add_title("BAB III\nANALISIS SISTEM BERJALAN DAN MODEL SISTEM BARU")

add_h1("3.4 MODEL USE CASE BUSINESS")
add_body("Model Use Case Business digunakan untuk mendefinisikan batas fungsionalitas sistem baru serta memodelkan interaksi antara pengguna luar (aktor) dengan Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan.")

add_h2("3.4.1 Definisi Aktor Use Case")
add_body("Aktor yang berinteraksi dengan sistem terdiri dari 3 pihak utama:")
add_bullet(" Pemilik kedai yang memiliki hak akses penuh (Administrator) untuk mengelola data menu makanan/minuman, kategori, varian/modifier, registrasi meja dan cetak stiker QR Code, pengaturan struk kasir, integrasi WhatsApp Gateway Fonnte, manajemen akun staf, serta evaluasi laporan rekap penjualan kedai.", "1. Administrator (Pemilik):")
add_bullet(" Staf operasional kedai yang bertugas memproses antrean pesanan masuk, memvalidasi transaksi pembayaran tunai/nontunai, mencetak struk belanja thermal, memperbarui progres racikan pesanan di dapur, dan memanggil pelanggan.", "2. Kasir (Staf Operasional):")
add_bullet(" Konsumen kedai yang melakukan pemesanan secara mandiri di meja makan melalui pemindaian stiker QR Code menggunakan kamera ponsel tanpa memerlukan registrasi akun (frictionless self-ordering).", "3. Pelanggan (Customer):")

add_h2("3.4.2 Deskripsi Use Case")
add_body("Sistem mencakup fungsionalitas inti yang dikelompokkan berdasarkan hak akses pengguna:")
add_bullet(" Memverifikasi identitas pengguna (Admin dan Kasir) menggunakan Firebase Authentication.", "1. Login Sistem:")
add_bullet(" Menambah produk makanan/minuman baru ke dalam basis data katalog.", "2. Menambah Menu / Produk:")
add_bullet(" Memperbarui informasi harga dasar, ketersediaan stok, deskripsi, atau foto sajian.", "3. Mengubah Menu / Produk:")
add_bullet(" Menghapus sajian yang sudah tidak dijual dari katalog menu kedai.", "4. Menghapus Menu / Produk:")
add_bullet(" Mengelompokkan menu dan menambahkan opsi varian kustomisasi (misal: Suhu Dingin/Panas, Level Manis, Topping).", "5. Menambah Kategori & Modifier:")
add_bullet(" Mengubah pengaturan kategori menu atau modifier varian produk.", "6. Mengubah Kategori & Modifier:")
add_bullet(" Mendaftarkan nomor meja makan dan men-generate gambar kode QR unik untuk stiker meja.", "7. Mengelola Meja & Cetak QR Code:")
add_bullet(" Menyesuaikan ukuran kertas printer thermal (80mm / 58mm), identitas kedai, dan format tampilan struk fisik.", "8. Pengaturan Struk Kasir & Ukuran Kertas:")
add_bullet(" Menghubungkan nomor WhatsApp resmi kedai via Fonnte API untuk pengiriman E-Receipt dan notifikasi pesanan otomatis.", "9. Pengaturan WhatsApp Gateway Fonnte:")
add_bullet(" Menambahkan akun staf kasir atau admin baru ke dalam sistem.", "10. Menambah Akun Pengguna / Staf:")
add_bullet(" Menghapus atau mencabut akses akun staf dari sistem.", "11. Menghapus Akun Pengguna / Staf:")
add_bullet(" Pelanggan memilih sajian, memasukkan nama pemesan, catatan khusus, dan mengirimkan pesanan via QR Web.", "12. Pemesanan Mandiri & Catatan Khusus (QR-Web):")
add_bullet(" Pelanggan melakukan pembayaran tagihan secara nontunai menggunakan QRIS dinamis Midtrans atau tunai di kasir.", "13. Pembayaran via QRIS & Tunai:")

add_h2("3.4.3 Use Case Sistem Informasi POS dan Self-Ordering QR Kedai TehYan")
add_body("Diagram Use Case di bawah ini menggambarkan pemetaan menyeluruh antara Aktor (Administrator, Kasir, dan Pelanggan) dengan seluruh Use Case fungsional pada Sistem Informasi Kedai TehYan:")
add_img("Use_Case_Diagram_Bab3.jpg", "Gambar 3.1 Use Case Diagram Sistem Informasi Kedai TehYan", width=Inches(5.8))

add_h1("3.4.4 Skenario Use Case dan Activity Diagram")
add_body("Berikut adalah rincian skenario operasional dan activity diagram untuk setiap use case pada Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan:")

# 1. Login
add_h2("3.4.4.1 Skenario Use Case Login")
add_scenario_table(
    "Login Sistem",
    "Admin & Kasir",
    "Pengguna berada di antarmuka Login POS dan belum terautentikasi.",
    "Pengguna berhasil masuk ke antarmuka Dashboard POS sesuai hak wewenang perannya.",
    "1. Pengguna memasukkan alamat email dan kata sandi.\n2. Pengguna menekan tombol 'Masuk'.\n3. Sistem mengirimkan kredensial autentikasi ke Firebase Auth.\n4. Sistem memverifikasi token dan mengambil data profil staf dari database TiDB.\n5. Sistem mengarahkan pengguna ke halaman Dashboard Kasir/Admin.",
    "Jika email atau kata sandi tidak cocok, sistem menampilkan pesan error dan pengguna tetap di halaman login."
)
add_h2("3.4.4.2 Activity Diagram Use Case Login")
add_img("Act_Login.jpg", "Gambar 3.2 Activity Diagram Use Case Login", width=Inches(4.5))

# 2. Menambah Menu (padanan Menambah Page)
add_h2("3.4.4.3 Skenario Use Case Menambah Menu / Produk")
add_scenario_table(
    "Menambah Menu / Produk",
    "Admin",
    "Admin telah login dan membuka tab menu Manajemen Produk.",
    "Produk sajian baru tersimpan di database dan langsung tampil pada katalog kasir dan pelanggan.",
    "1. Admin menekan tombol '+ Tambah Produk'.\n2. Admin mengisi form formulir (Nama Produk, Harga Dasar, Kategori, Foto Produk, dan Jumlah Stok).\n3. Admin menekan tombol 'Simpan'.\n4. Sistem memvalidasi kelengkapan data masukan.\n5. Backend menyimpan data produk baru ke basis data TiDB.\n6. Sistem menampilkan notifikasi sukses dan tabel katalog produk me-refresh otomatis.",
    "Jika kolom wajib kosong, sistem memunculkan indikator peringatan dan penyimpanan ditangguhkan."
)
add_h2("3.4.4.4 Activity Diagram Use Case Menambah Menu / Produk")
add_img("Act_Tambah_Menu.jpg", "Gambar 3.3 Activity Diagram Use Case Menambah Menu / Produk", width=Inches(4.5))

# 3. Mengubah Menu (padanan Mengubah Page)
add_h2("3.4.4.5 Skenario Use Case Mengubah Menu / Produk")
add_scenario_table(
    "Mengubah Menu / Produk",
    "Admin",
    "Admin memilih salah satu sajian produk pada tabel daftar menu.",
    "Perubahan data sajian berhasil diperbarui di basis data TiDB.",
    "1. Admin menekan tombol 'Edit' pada baris produk terpilih.\n2. Admin memperbarui informasi produk (misal: penyesuaian harga atau ketersediaan stok).\n3. Admin menekan tombol 'Simpan Perubahan'.\n4. Backend memperbarui data rekaman di database TiDB.\n5. Sistem menampilkan pesan sukses dan daftar menu memuat data terbaru.",
    "Admin dapat menekan tombol 'Batal' untuk membatalkan proses penyuntingan produk."
)
add_h2("3.4.4.6 Activity Diagram Use Case Mengubah Menu / Produk")
add_img("Act_Mengubah_Menu.jpg", "Gambar 3.4 Activity Diagram Use Case Mengubah Menu / Produk", width=Inches(4.5))

# 4. Menghapus Menu (padanan Menghapus Page)
add_h2("3.4.4.7 Skenario Use Case Menghapus Menu / Produk")
add_scenario_table(
    "Menghapus Menu / Produk",
    "Admin",
    "Admin memilih produk sajian yang ingin dihapus dari katalog.",
    "Produk sajian terhapus permanen dari basis data TiDB.",
    "1. Admin menekan tombol 'Hapus' pada produk yang ditargetkan.\n2. Sistem memunculkan jendela dialog konfirmasi penghapusan.\n3. Admin menyetujui konfirmasi penghapusan.\n4. Backend menghapus data produk dari basis data TiDB.\n5. Sistem memperbarui antarmuka katalog menu.",
    "Jika Admin menekan 'Batal' pada kotak konfirmasi, produk tidak dihapus."
)
add_h2("3.4.4.8 Activity Diagram Use Case Menghapus Menu / Produk")
add_img("Act_Menghapus_Menu.jpg", "Gambar 3.5 Activity Diagram Use Case Menghapus Menu / Produk", width=Inches(4.5))

# 5. Menambah Kategori & Modifier (padanan Menambah Link)
add_h2("3.4.4.9 Skenario Use Case Menambah Kategori & Modifier")
add_scenario_table(
    "Menambah Kategori & Modifier",
    "Admin",
    "Admin berada di panel pengaturan Kategori atau Modifier Varian.",
    "Kategori menu atau grup opsi varian (suhu/topping) tersimpan dan aktif.",
    "1. Admin membuka panel Kategori atau Modifier Editor.\n2. Admin menginput nama grup varian (misal: PILIHAN SUHU) dan opsi varian (Panas / Dingin).\n3. Admin menentukan biaya tambahan (jika ada).\n4. Admin menekan tombol 'Simpan'.\n5. Sistem menyimpan ke database dan opsi varian siap dipilih pelanggan di QR Web.",
    "Tidak ada skenario alternatif."
)
add_h2("3.4.4.10 Activity Diagram Use Case Menambah Kategori & Modifier")
add_img("Act_Kelola_Kategori_Modifier.jpg", "Gambar 3.6 Activity Diagram Use Case Menambah Kategori & Modifier", width=Inches(4.5))

# 6. Mengubah Kategori & Modifier (padanan Mengubah/Menghapus Link)
add_h2("3.4.4.11 Skenario Use Case Mengubah Kategori & Modifier")
add_scenario_table(
    "Mengubah Kategori & Modifier",
    "Admin",
    "Admin memilih kategori menu atau grup varian yang ingin disesuaikan.",
    "Perubahan nama kategori atau opsi varian tersimpan di basis data.",
    "1. Admin memilih kategori atau modifier pada daftar master data.\n2. Admin mengedit nama kategori atau mengubah harga opsi varian.\n3. Admin menekan tombol 'Simpan'.\n4. Backend memperbarui data di database TiDB.\n5. Sistem menampilkan notifikasi sukses pembaruan kategori/modifier.",
    "Admin dapat membatalkan perubahan sebelum menekan tombol simpan."
)
add_h2("3.4.4.12 Activity Diagram Use Case Mengubah Kategori & Modifier")
add_img("Act_Kelola_Kategori_Modifier.jpg", "Gambar 3.7 Activity Diagram Use Case Mengubah Kategori & Modifier", width=Inches(4.5))

# 7. Mengelola Meja & QR Code (padanan Mengubah Link Meja)
add_h2("3.4.4.13 Skenario Use Case Mengelola Meja & Cetak QR Code")
add_scenario_table(
    "Mengelola Meja & Cetak QR Code",
    "Admin",
    "Admin berada pada menu Manajemen Meja di dashboard POS.",
    "Meja baru terdaftar dan stiker QR Code unik siap diunduh/dicetak.",
    "1. Admin memasukkan nomor meja makan baru (misal: Meja 02).\n2. Admin menekan tombol 'Simpan Meja'.\n3. Backend mencatat nomor meja dan men-generate URL unik pemesanan mandiri.\n4. Sistem mengonversi URL menjadi citra gambar QR Code beresolusi tinggi.\n5. Admin mencetak atau mengunduh stiker QR Code meja untuk ditempel di meja fisik.",
    "Jika nomor meja yang dimasukkan sudah terdaftar, sistem menampilkan pesan duplikasi meja."
)
add_h2("3.4.4.14 Activity Diagram Use Case Mengelola Meja & Cetak QR Code")
add_img("Act_Kelola_Meja_QR.jpg", "Gambar 3.8 Activity Diagram Use Case Mengelola Meja & Cetak QR Code", width=Inches(4.5))

# 8. Pengaturan Struk Kasir & Ukuran Kertas Thermal (padanan Mengganti Tema)
add_h2("3.4.4.15 Skenario Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal")
add_scenario_table(
    "Pengaturan Struk Kasir",
    "Admin",
    "Admin berada di menu pengaturan 'Struk' pada dashboard POS.",
    "Konfigurasi layout struk dan ukuran kertas thermal tersimpan secara persisten.",
    "1. Admin memilih ukuran kertas printer thermal (80mm Desktop POS vs 58mm Mini Bluetooth).\n2. Admin menyesuaikan identitas kedai (nama kedai, slogan, alamat, dan nomor kontak).\n3. Admin mengatur toggle elemen struk (nama pemesan, nomor meja, kasir, rincian varian, catatan item).\n4. Admin mengedit pesan footer ucapan terima kasih.\n5. Admin melihat live preview struk yang langsung menyesuaikan di layar.\n6. Admin menekan tombol 'Simpan Pengaturan' atau 'Test Cetak' untuk uji printer fisik.",
    "Admin dapat menekan tombol 'Reset Default' untuk mengembalikan format struk standar kedai."
)
add_h2("3.4.4.16 Activity Diagram Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal")
add_img("Act_Pembayaran_Tunai_Struk.jpg", "Gambar 3.9 Activity Diagram Use Case Pengaturan Struk Kasir", width=Inches(4.5))

# 9. Pengaturan WhatsApp Gateway Fonnte (padanan Mengganti Background)
add_h2("3.4.4.17 Skenario Use Case Pengaturan WhatsApp Gateway Fonnte")
add_scenario_table(
    "Pengaturan WhatsApp Gateway",
    "Admin",
    "Admin berada di menu pengaturan 'WhatsApp' pada dashboard POS.",
    "Token Fonnte tersimpan dan bot WhatsApp kedai terhubung aktif.",
    "1. Admin memasukkan API Token yang didapatkan dari dashboard Fonnte (md.fonnte.com).\n2. Admin menekan tombol 'Simpan & Hubungkan Token'.\n3. Backend memverifikasi token ke server Fonnte API.\n4. Sistem menampilkan status 'Terhubung ke WhatsApp Kedai', nomor telepon aktif, dan sisa kuota pesan.\n5. Admin memasukkan nomor ponsel di form uji coba dan mengklik 'Kirim Pesan Uji Coba'.\n6. Pesan notifikasi percobaan langsung masuk ke ponsel WhatsApp Admin.",
    "Jika token tidak valid, sistem menampilkan notifikasi kesalahan token."
)
add_h2("3.4.4.18 Activity Diagram Use Case Pengaturan WhatsApp Gateway Fonnte")
add_img("Act_Update_Status_Pesanan.jpg", "Gambar 3.10 Activity Diagram Use Case Pengaturan WhatsApp Gateway", width=Inches(4.5))

# 10. Menambah User (padanan Menambah User)
add_h2("3.4.4.19 Skenario Use Case Menambah Akun Pengguna / Staf")
add_scenario_table(
    "Menambah Akun Staf",
    "Admin",
    "Admin berada pada menu Manajemen Akun di dashboard POS.",
    "Akun kasir/admin baru aktif di Firebase Authentication dan basis data TiDB.",
    "1. Admin menekan tombol '+ Tambah Akun'.\n2. Admin memasukkan nama lengkap, alamat email, kata sandi, serta memilih role wewenang (CASHIER atau ADMIN).\n3. Admin menekan tombol 'Simpan'.\n4. Backend mendaftarkan user ke Firebase Authentication Admin SDK.\n5. Backend menyimpan ID profil dan role pengguna ke basis data TiDB.\n6. Sistem memunculkan notifikasi sukses dan daftar staf me-refresh.",
    "Jika alamat email sudah terdaftar sebelumnya, sistem menampilkan pesan error duplikasi email."
)
add_h2("3.4.4.20 Activity Diagram Use Case Menambah Akun Pengguna / Staf")
add_img("Act_Tambah_User.jpg", "Gambar 3.11 Activity Diagram Use Case Menambah Akun Pengguna", width=Inches(4.5))

# 11. Menghapus User (padanan Menghapus User)
add_h2("3.4.4.21 Skenario Use Case Menghapus Akun Pengguna / Staf")
add_scenario_table(
    "Menghapus Akun Staf",
    "Admin",
    "Admin memilih akun staf yang ingin dinonaktifkan dari sistem.",
    "Akun pengguna terhapus dari Firebase Auth dan basis data TiDB.",
    "1. Admin menekan tombol 'Hapus' pada baris akun staf terpilih.\n2. Sistem menampilkan kotak dialog konfirmasi penghapusan akun.\n3. Admin menyetujui konfirmasi hapus.\n4. Backend menghapus pengguna dari Firebase Auth dan tabel users di TiDB.\n5. Sistem memunculkan notifikasi sukses dan baris akun terhapus dari daftar tabel.",
    "Jika Admin menekan 'Batal' pada kotak konfirmasi, penghapusan dibatalkan."
)
add_h2("3.4.4.22 Activity Diagram Use Case Menghapus Akun Pengguna / Staf")
add_img("Act_Hapus_User.jpg", "Gambar 3.12 Activity Diagram Use Case Menghapus Akun Pengguna", width=Inches(4.5))

# 12. Pemesanan Mandiri & Catatan Khusus via QR Web (padanan Input Komentar)
add_h2("3.4.4.23 Skenario Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan via QR Web")
add_scenario_table(
    "Pemesanan Mandiri & Catatan",
    "Pelanggan",
    "Pelanggan memindai stiker QR Code yang terpasang di meja makan.",
    "Pesanan masuk ke kasir, status meja menjadi OCCUPIED, dan nomor WhatsApp tersimpan.",
    "1. Pelanggan memindai QR Code di meja makan menggunakan kamera ponsel.\n2. Browser ponsel membuka katalog menu digital interaktif sesuai nomor meja terkait.\n3. Pelanggan memilih sajian menu dan menentukan opsi varian (Dingin/Panas) pada modal.\n4. Pelanggan membuka keranjang belanja.\n5. Pelanggan mengisi formulir Catatan Khusus (misal: 'gula dipisah'), Nama Pemesan (misal: 'Kak Dimas'), dan Nomor WhatsApp.\n6. Pelanggan memilih metode pembayaran (Bayar via QRIS atau Bayar di Kasir) dan menekan tombol konfirmasi.\n7. Sistem mencatat pesanan ke database, mengubah status meja jadi OCCUPIED, dan mengirim notifikasi pesanan ke layar kasir.",
    "Pelanggan dapat menambah/mengurangi jumlah porsi (+/-) atau menghapus item dari keranjang sebelum mengirimkan pesanan."
)
add_h2("3.4.4.24 Activity Diagram Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan")
add_img("Act_Pemesanan_Mandiri_QR.jpg", "Gambar 3.13 Activity Diagram Use Case Pemesanan Mandiri", width=Inches(4.5))

# 13. Pembayaran via QRIS & Tunai di Kasir (padanan Akses Link Blogroll)
add_h2("3.4.4.25 Skenario Use Case Pembayaran via QRIS & Tunai di Kasir")
add_scenario_table(
    "Pembayaran via QRIS & Tunai",
    "Pelanggan & Kasir",
    "Pelanggan berada pada tahap pembayaran tagihan pesanan.",
    "Pembayaran terverifikasi lunas, struk E-Receipt terkirim via WhatsApp, dan kasir dapat mencetak struk fisik.",
    "Jalur A - Pembayaran QRIS Dinamis:\n1. Pelanggan memilih 'Bayar via QRIS' pada keranjang belanja.\n2. Sistem men-generate transaksi QRIS dinamis melalui Midtrans Gateway.\n3. Layar ponsel menampilkan kode QRIS resmi.\n4. Pelanggan memindai QRIS menggunakan aplikasi e-wallet (GoPay, OVO, Dana) atau M-Banking.\n5. Midtrans menerima dana dan mengirim webhook callback settlement ke backend.\n6. Backend otomatis mengubah status pembayaran menjadi SUCCESS dan pesanan menjadi PAID.\n7. Sistem secara otomatis mengirimkan pesan E-Receipt lengkap ke nomor WhatsApp pelanggan.\n\nJalur B - Pembayaran Tunai di Kasir:\n1. Pelanggan memilih 'Bayar di Kasir' dan menuju meja kasir.\n2. Kasir membuka pesanan pelanggan pada layar CashierView.\n3. Kasir memasukkan nominal uang fisik yang diserahkan pelanggan.\n4. Sistem menghitung nominal kembalian secara otomatis.\n5. Kasir menekan tombol 'Selesai Bayar'.\n6. Sistem mencatat status pesanan menjadi PAID, mencetak struk belanja thermal, dan bot WhatsApp otomatis mengirimkan E-Receipt digital ke pelanggan.",
    "Jika pembayaran QRIS kedaluwarsa, pelanggan dapat meminta kasir memproses pembayaran tunai manual di meja kasir."
)
add_h2("3.4.4.26 Activity Diagram Use Case Pembayaran via QRIS & Tunai di Kasir")
add_img("Act_Pembayaran_QRIS.jpg", "Gambar 3.14 Activity Diagram Use Case Pembayaran via QRIS Dinamis", width=Inches(4.5))

out_docx = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Bab3_Model_Use_Case_TehYan.docx"
doc.save(out_docx)
print("Berhasil menghasilkan dokumen:", out_docx)
