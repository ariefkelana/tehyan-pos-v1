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

img_dir = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Activity_Diagrams_JPG"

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

def add_img(img_name, caption_text, width=Inches(5.0)):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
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
    
    for i, (k, v) in enumerate(headers):
        row = table.rows[i]
        c0 = row.cells[0]
        c1 = row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(k)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(10)
        r0.font.bold = True
        
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(v)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10)
        
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(4)

# Content
add_title("BAB III\nANALISIS SISTEM BERJALAN DAN MODEL SISTEM BARU")

add_h1("3.4 MODEL USE CASE BUSINESS")
add_body("Model Use Case Business digunakan untuk mendefinisikan batas fungsionalitas sistem baru dan memodelkan interaksi antara pengguna luar (aktor) dengan Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan.")

add_h2("3.4.1 Definisi Aktor Use Case")
add_body("Aktor yang berinteraksi dengan sistem terdiri dari 3 pihak:")
add_bullet(" Pemilik kedai yang memiliki hak akses penuh (Administrator) untuk mengelola data menu, kategori, modifier varian, registrasi meja dan kode QR, manajemen akun kasir, serta memantau laporan omzet penjualan.", "1. Administrator (Pemilik):")
add_bullet(" Staf operasional kedai yang bertugas memproses antrean pesanan masuk, memvalidasi pembayaran tunai, mencetak bukti transaksi (struk thermal), dan mengubah status progres pemrosesan pesanan di dapur.", "2. Kasir (Staf Operasional):")
add_bullet(" Konsumen kedai yang memesan secara mandiri di meja makan melalui pemindaian stiker QR Code menggunakan kamera ponsel tanpa memerlukan registrasi akun (frictionless order).", "3. Pelanggan (Customer):")

add_h2("3.4.2 Deskripsi Use Case")
add_body("Sistem mencakup 13 Use Case inti yang dikelompokkan berdasarkan hak akses pengguna:")
add_bullet(" Memverifikasi identitas pengguna (Admin dan Kasir) menggunakan Firebase Authentication.", "1. Login Sistem:")
add_bullet(" Mengelola katalog produk minuman dan makanan, harga dasar, serta status ketersediaan stok.", "2. Kelola Menu & Stok:")
add_bullet(" Mengatur kategori menu dan kelompok varian kustomisasi (misalnya pilihan Dingin/Panas, level gula).", "3. Kelola Kategori & Modifier:")
add_bullet(" Mendaftarkan nomor meja dan membuat gambar QR Code unik yang mengarah ke tautan pemesanan meja.", "4. Kelola Meja & Cetak QR:")
add_bullet(" Menambah akun staf baru, mengubah kata sandi, serta mengatur peran wewenang (Role).", "5. Kelola Akun Staf:")
add_bullet(" Menyajikan rekapitulasi penjualan, grafik tren omzet harian, dan riwayat transaksi kedai.", "6. Lihat Laporan Penjualan:")
add_bullet(" Menerima dan memproses antrean pesanan yang masuk dari pelanggan.", "7. Proses Pesanan Kasir:")
add_bullet(" Menerima pembayaran uang tunai dari pelanggan, menghitung kembalian, dan mencetak struk thermal 80mm.", "8. Proses Bayar Tunai & Cetak Struk:")
add_bullet(" Mengubah progres sajian pesanan (dari Menunggu -> Diproses Dapur -> Siap Saji -> Selesai Disajikan).", "9. Pembaruan Status Pesanan:")
add_bullet(" Pelanggan memindai stiker QR meja untuk membuka katalog menu digital di peramban ponsel.", "10. Pindai QR & Lihat Menu:")
add_bullet(" Pelanggan memilih sajian, menentukan varian, mengisi nomor WhatsApp, dan mengirimkan pesanan.", "11. Pemesanan Mandiri:")
add_bullet(" Pelanggan membayar tagihan secara nontunai menggunakan QRIS dinamis Midtrans.", "12. Pembayaran via QRIS:")
add_bullet(" Pelanggan memantau tahapan status pesanannya secara realtime melalui banner informasi di web.", "13. Pantau Status Pesanan Realtime:")

add_h2("3.4.3 Use Case Diagram Sistem Informasi Kedai TehYan")
add_body("Diagram Use Case di bawah ini menggambarkan pemetaan menyeluruh antara Aktor dengan Use Case fungsional sistem:")
add_img("Use_Case_Diagram_Bab3.jpg", "Gambar 3.1 Use Case Diagram Sistem Kedai TehYan", width=Inches(5.8))

add_h1("3.4.4 Skenario Use Case dan Activity Diagram")

# 1. Login
add_h2("3.4.4.1 Skenario Use Case Login")
add_scenario_table("Login Sistem", "Admin & Kasir", "Pengguna berada di halaman Login POS dan belum terautentikasi.", "Pengguna berhasil masuk ke dashboard utama sesuai hak akses perannya.", "1. Pengguna memasukkan email dan password.\n2. Pengguna menekan tombol 'Masuk'.\n3. Sistem memvalidasi kredensial ke Firebase Auth.\n4. Sistem mengambil data profil dan role dari database.\n5. Sistem mengarahkan pengguna ke halaman Dashboard POS.", "Jika email/password salah, sistem menampilkan notifikasi kesalahan dan pengguna tetap berada di form login.")
add_h2("3.4.4.2 Activity Diagram Use Case Login")
add_img("Act_Login.jpg", "Gambar 3.2 Activity Diagram Use Case Login", width=Inches(4.5))

# 2. Tambah Menu
add_h2("3.4.4.3 Skenario Use Case Menambah Menu / Produk")
add_scenario_table("Menambah Menu", "Admin", "Admin telah login dan berada di halaman Manajemen Menu.", "Produk baru tersimpan di database dan muncul pada katalog kasir/pelanggan.", "1. Admin menekan tombol '+ Tambah Produk'.\n2. Admin mengisi form (Nama, Harga, Kategori, Foto, Stok).\n3. Admin menekan tombol 'Simpan'.\n4. Sistem memvalidasi kelengkapan data.\n5. Sistem menyimpan rekaman produk ke database TiDB.\n6. Sistem menampilkan notifikasi sukses dan memperbarui daftar menu.", "Jika ada kolom wajib yang kosong, sistem menampilkan pesan peringatan dan penyimpanan ditangguhkan.")
add_h2("3.4.4.4 Activity Diagram Use Case Menambah Menu / Produk")
add_img("Act_Tambah_Menu.jpg", "Gambar 3.3 Activity Diagram Use Case Menambah Menu", width=Inches(4.5))

# 3. Ubah Menu
add_h2("3.4.4.5 Skenario Use Case Mengubah Menu / Produk")
add_scenario_table("Mengubah Menu", "Admin", "Admin memilih salah satu produk yang ingin diperbarui.", "Informasi produk berhasil diperbarui di database.", "1. Admin menekan tombol 'Edit' pada produk terpilih.\n2. Admin mengubah data (misal: harga atau stok).\n3. Admin menekan tombol 'Simpan'.\n4. Sistem memperbarui rekaman produk di database.\n5. Sistem menampilkan notifikasi sukses dan memperbarui tampilan.", "Admin dapat membatalkan pengeditan dengan menekan tombol 'Batal'.")
add_h2("3.4.4.6 Activity Diagram Use Case Mengubah Menu / Produk")
add_img("Act_Mengubah_Menu.jpg", "Gambar 3.4 Activity Diagram Use Case Mengubah Menu", width=Inches(4.5))

# 4. Hapus Menu
add_h2("3.4.4.7 Skenario Use Case Menghapus Menu / Produk")
add_scenario_table("Menghapus Menu", "Admin", "Admin memilih produk yang akan dihapus dari katalog.", "Produk terhapus dari database.", "1. Admin menekan tombol 'Hapus' pada produk terpilih.\n2. Sistem menampilkan kotak dialog konfirmasi.\n3. Admin menyetujui konfirmasi hapus.\n4. Sistem menghapus produk dari database TiDB.\n5. Sistem memperbarui daftar katalog menu.", "Jika Admin menekan 'Batal' pada kotak konfirmasi, produk tidak dihapus.")
add_h2("3.4.4.8 Activity Diagram Use Case Menghapus Menu / Produk")
add_img("Act_Menghapus_Menu.jpg", "Gambar 3.5 Activity Diagram Use Case Menghapus Menu", width=Inches(4.5))

# 5. Kategori & Modifier
add_h2("3.4.4.9 Skenario Use Case Mengelola Kategori & Modifier")
add_scenario_table("Kelola Kategori & Modifier", "Admin", "Admin berada di panel pengaturan kategori atau varian produk.", "Kategori atau varian (suhu/topping) tersimpan dan aktif.", "1. Admin membuka panel Kategori atau Modifier Editor.\n2. Admin memasukkan nama grup (misal: PILIHAN SUHU) dan opsi (Panas/Dingin).\n3. Admin mengatur harga tambahan (jika ada).\n4. Admin menekan tombol 'Simpan'.\n5. Sistem menyimpan ke database dan varian siap dipilih pelanggan.", "Tidak ada skenario alternatif.")
add_h2("3.4.4.10 Activity Diagram Use Case Mengelola Kategori & Modifier")
add_img("Act_Kelola_Kategori_Modifier.jpg", "Gambar 3.6 Activity Diagram Use Case Mengelola Kategori & Modifier", width=Inches(4.5))

# 6. Kelola Meja & QR
add_h2("3.4.4.11 Skenario Use Case Mengelola Meja & QR Code")
add_scenario_table("Kelola Meja & QR Code", "Admin", "Admin berada di menu Manajemen Meja.", "Meja baru terdaftar dan stiker QR Code siap dicetak.", "1. Admin memasukkan nomor meja baru (misal: Meja 05).\n2. Admin menekan tombol 'Simpan Meja'.\n3. Sistem membuat record meja dan meng-generate URL QR Code.\n4. Sistem menghasilkan gambar QR Code otomatis.\n5. Admin mencetak stiker QR untuk ditempel di meja fisik.", "Jika nomor meja sudah ada, sistem menampilkan pesan nomor meja duplikat.")
add_h2("3.4.4.12 Activity Diagram Use Case Mengelola Meja & QR Code")
add_img("Act_Kelola_Meja_QR.jpg", "Gambar 3.7 Activity Diagram Use Case Mengelola Meja & QR Code", width=Inches(4.5))

# 7. Pemesanan Mandiri
add_h2("3.4.4.13 Skenario Use Case Pemesanan Mandiri oleh Pelanggan (QR-Web)")
add_scenario_table("Pemesanan Mandiri", "Pelanggan", "Pelanggan memindai QR Code di meja makan.", "Pesanan terkirim ke sistem kasir dan meja berstatus OCCUPIED.", "1. Pelanggan memindai QR Code meja via kamera HP.\n2. Peramban membuka menu digital meja terkait.\n3. Pelanggan memilih menu dan menentukan varian (Dingin/Panas).\n4. Pelanggan membuka keranjang dan mengisi nomor WhatsApp.\n5. Pelanggan menekan tombol 'Kirim Pesanan'.\n6. Sistem menyimpan transaksi order dan memberi notifikasi ke kasir.", "Pelanggan dapat membatalkan atau mengubah kuantitas item sebelum menekan checkout.")
add_h2("3.4.4.14 Activity Diagram Use Case Pemesanan Mandiri (QR-Web)")
add_img("Act_Pemesanan_Mandiri_QR.jpg", "Gambar 3.8 Activity Diagram Use Case Pemesanan Mandiri", width=Inches(4.5))

# 8. Bayar QRIS
add_h2("3.4.4.15 Skenario Use Case Pembayaran via QRIS (Midtrans Gateway)")
add_scenario_table("Pembayaran via QRIS", "Pelanggan", "Pelanggan berada di modal checkout dan memilih bayar via QRIS.", "Pembayaran terverifikasi lunas secara otomatis via Webhook.", "1. Pelanggan menekan tombol 'Bayar via QRIS'.\n2. Backend meminta pembuatan transaksi charge QRIS ke Midtrans API.\n3. Layar HP pelanggan memunculkan gambar QRIS dinamis.\n4. Pelanggan memindai QRIS menggunakan GoPay/OVO/Dana/BCA Mobile.\n5. Midtrans menerima dana dan mengirim webhook callback ke backend.\n6. Backend otomatis mengubah status pembayaran menjadi SUCCESS dan pesanan menjadi PAID.", "Jika transaksi kedaluwarsa (timeout), sistem meminta pelanggan men-generate ulang QRIS.")
add_h2("3.4.4.16 Activity Diagram Use Case Pembayaran via QRIS")
add_img("Act_Pembayaran_QRIS.jpg", "Gambar 3.9 Activity Diagram Use Case Pembayaran via QRIS", width=Inches(4.5))

# 9. Bayar Tunai & Struk
add_h2("3.4.4.17 Skenario Use Case Pembayaran Tunai di Kasir & Cetak Struk")
add_scenario_table("Bayar Tunai & Struk", "Kasir", "Pelanggan membayar pesanan secara tunai di meja kasir.", "Pesanan lunas dan struk fisik thermal 80mm tercetak.", "1. Kasir membuka pesanan pelanggan pada layar CashierView.\n2. Kasir membuka modal pembayaran tunai.\n3. Kasir memasukkan nominal uang fisik yang diserahkan pelanggan.\n4. Sistem menghitung uang kembalian secara otomatis.\n5. Kasir menekan tombol 'Selesai'.\n6. Sistem mencatat status PAID dan memicu printer thermal untuk mencetak struk.", "Jika nominal uang yang dimasukkan kurang dari total tagihan, sistem menolak penyelesaian.")
add_h2("3.4.4.18 Activity Diagram Use Case Pembayaran Tunai & Cetak Struk")
add_img("Act_Pembayaran_Tunai_Struk.jpg", "Gambar 3.10 Activity Diagram Use Case Pembayaran Tunai & Struk", width=Inches(4.5))

# 10. Update Status
add_h2("3.4.4.19 Skenario Use Case Pembaruan Status Pesanan (Dapur & Saji)")
add_scenario_table("Pembaruan Status Pesanan", "Kasir", "Pesanan telah berstatus PAID (Lunas).", "Pesanan selesai disajikan ke meja pelanggan.", "1. Pesanan lunas masuk ke tab dapur (status PREPARING).\n2. Barista meracik minuman/makanan.\n3. Kasir mengubah status menjadi READY saat sajian selesai diracik.\n4. Staf menyajikan pesanan ke meja makan pelanggan.\n5. Kasir mengubah status menjadi SERVED (Selesai).", "Tidak ada skenario alternatif.")
add_h2("3.4.4.20 Activity Diagram Use Case Pembaruan Status Pesanan")
add_img("Act_Update_Status_Pesanan.jpg", "Gambar 3.11 Activity Diagram Use Case Pembaruan Status Pesanan", width=Inches(4.5))

# 11. Tambah User
add_h2("3.4.4.21 Skenario Use Case Menambah Akun Pengguna")
add_scenario_table("Menambah Akun Staf", "Admin", "Admin berada di halaman Manajemen Akun.", "Akun kasir/admin baru aktif di sistem.", "1. Admin menekan tombol '+ Tambah Akun'.\n2. Admin mengisi nama, email, sandi, dan memilih role (CASHIER/ADMIN).\n3. Admin menekan tombol 'Simpan'.\n4. Sistem mendaftarkan akun ke Firebase Auth dan menyimpan profil di TiDB.\n5. Sistem menampilkan notifikasi sukses.", "Jika email sudah pernah didaftarkan, sistem menampilkan pesan error email duplikat.")
add_h2("3.4.4.22 Activity Diagram Use Case Menambah Akun Pengguna")
add_img("Act_Tambah_User.jpg", "Gambar 3.12 Activity Diagram Use Case Menambah Akun Pengguna", width=Inches(4.5))

# 12. Ubah Role / User
add_h2("3.4.4.23 Skenario Use Case Mengubah Role / Akun Pengguna")
add_scenario_table("Mengubah Role Akun", "Admin", "Admin memilih salah satu akun staf pada tabel pengguna.", "Perubahan role (misal dari Kasir ke Admin) tersimpan.", "1. Admin menekan tombol 'Edit' pada baris akun staf.\n2. Admin mengganti nama atau wewenang Role.\n3. Admin menekan tombol 'Simpan'.\n4. Backend memperbarui data role pada database TiDB.\n5. Sistem memperbarui badge role di tabel pengguna.", "Tidak ada skenario alternatif.")
add_h2("3.4.4.24 Activity Diagram Use Case Mengubah Role / Akun Pengguna")
add_img("Act_Ubah_User.jpg", "Gambar 3.13 Activity Diagram Use Case Mengubah Role Pengguna", width=Inches(4.5))

# 13. Hapus User
add_h2("3.4.4.25 Skenario Use Case Menghapus Akun Pengguna")
add_scenario_table("Menghapus Akun Pengguna", "Admin", "Admin memilih akun staf yang akan dinonaktifkan.", "Akun terhapus dari Firebase Auth dan database.", "1. Admin menekan tombol 'Hapus' pada akun terpilih.\n2. Sistem menampilkan kotak konfirmasi penghapusan.\n3. Admin menyetujui penghapusan.\n4. Backend menghapus pengguna dari Firebase dan TiDB.\n5. Akun hilang dari daftar manajemen pengguna.", "Jika Admin menekan 'Batal', penghapusan dibatalkan.")
add_h2("3.4.4.26 Activity Diagram Use Case Menghapus Akun Pengguna")
add_img("Act_Hapus_User.jpg", "Gambar 3.14 Activity Diagram Use Case Menghapus Akun Pengguna", width=Inches(4.5))

# 14. Laporan Penjualan
add_h2("3.4.4.27 Skenario Use Case Melihat Laporan & Rekap Penjualan")
add_scenario_table("Melihat Laporan Penjualan", "Admin", "Admin telah login dan memilih menu Laporan.", "Grafik omzet dan tabel riwayat transaksi tampil.", "1. Admin membuka menu Laporan Penjualan.\n2. Admin memilih rentang tanggal transaksi yang ingin dievaluasi.\n3. Sistem menghitung agregasi total omzet dan produk terlaris dari database.\n4. Sistem merender diagram batang pendapatan harian dan tabel riwayat transaksi.", "Jika tidak ada transaksi pada rentang tanggal tersebut, sistem menampilkan pesan data kosong.")
add_h2("3.4.4.28 Activity Diagram Use Case Melihat Laporan & Rekap Penjualan")
add_img("Act_Laporan_Penjualan.jpg", "Gambar 3.15 Activity Diagram Use Case Melihat Laporan Penjualan", width=Inches(4.5))

out_docx = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Bab3_Model_Use_Case_TehYan.docx"
doc.save(out_docx)
print("Saved Bab3_Model_Use_Case_TehYan.docx successfully!")