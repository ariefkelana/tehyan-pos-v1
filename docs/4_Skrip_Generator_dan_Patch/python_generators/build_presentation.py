import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

output_pptx = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Presentasi_Kedai_TehYan_Kelompok5.pptx"
scratch_pptx = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Presentasi_Kedai_TehYan_Kelompok5.pptx"

img_erd = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Rancangan_Sistem_JPG\1_Rancangan_Basis_Data_ERD.jpg"
img_dfd = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Rancangan_Sistem_JPG\2_Aliran_Data_DFD_Konteks_Level0.jpg"
img_flow = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Rancangan_Sistem_JPG\4_Alur_Sistem_Flowchart.jpg"
img_rep = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\UI_Prototypes_JPG\UI_4_6_7_Laporan_Penjualan.jpg"
img_pos = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\UI_Prototypes_JPG\UI_4_6_2_Kasir_View.jpg"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color Palette
COLOR_BG = RGBColor(255, 253, 235)      # #FFFDEB (Cream/Latte)
COLOR_CARD = RGBColor(255, 255, 255)    # White
COLOR_BROWN = RGBColor(101, 66, 37)     # #654225 (TehYan Brown)
COLOR_DARK = RGBColor(45, 30, 18)       # #2D1E12 (Espresso Dark)
COLOR_GREEN = RGBColor(46, 125, 50)     # #2E7D32 (Forest Green)
COLOR_GRAY = RGBColor(120, 110, 100)    # Subtitle gray
COLOR_BORDER = RGBColor(230, 220, 205)  # Card border

def add_blank_slide_with_bg():
    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_BG
    bg.line.fill.background()
    return slide

def add_header(slide, tag_text, title_text):
    # Category tag
    tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11), Inches(0.35))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = tag_text.upper()
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_GREEN
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.5), Inches(0.75))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(24)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_BROWN

def create_card(slide, left, top, width, height, fill_color=COLOR_CARD, border_color=COLOR_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.2)
    return shape

# ========================================================
# SLIDE 1: COVER
# ========================================================
s1 = add_blank_slide_with_bg()

# Center card
create_card(s1, Inches(1.2), Inches(1.0), Inches(10.933), Inches(5.5), COLOR_CARD, COLOR_BROWN)

tb1 = s1.shapes.add_textbox(Inches(1.6), Inches(1.4), Inches(10.133), Inches(4.7))
tf1 = tb1.text_frame
tf1.word_wrap = True

p1_tag = tf1.paragraphs[0]
p1_tag.alignment = PP_ALIGN.CENTER
p1_tag.text = "REKAYASA E-BUSINESS • KELOMPOK 5"
p1_tag.font.size = Pt(14)
p1_tag.font.bold = True
p1_tag.font.color.rgb = COLOR_GREEN

p1_title = tf1.add_paragraph()
p1_title.alignment = PP_ALIGN.CENTER
p1_title.text = "PENGEMBANGAN SISTEM PEMESANAN SELF-SERVICE BERBASIS QR CODE DAN PEMBAYARAN DIGITAL"
p1_title.font.size = Pt(24)
p1_title.font.bold = True
p1_title.font.color.rgb = COLOR_BROWN
p1_title.space_before = Pt(14)

p1_sub = tf1.add_paragraph()
p1_sub.alignment = PP_ALIGN.CENTER
p1_sub.text = "Sistem Point of Sale (POS) & Self-Ordering QR Terintegrasi ERP Inventory pada Kedai TehYan Depok"
p1_sub.font.size = Pt(15)
p1_sub.font.italic = True
p1_sub.font.color.rgb = COLOR_DARK
p1_sub.space_before = Pt(10)

p1_foot = tf1.add_paragraph()
p1_foot.alignment = PP_ALIGN.CENTER
p1_foot.text = "Program Studi Sistem Informasi • Fakultas Teknik dan Ilmu Komputer\nUniversitas Indraprasta PGRI (UNINDRA) 2026"
p1_foot.font.size = Pt(12)
p1_foot.font.color.rgb = COLOR_GRAY
p1_foot.space_before = Pt(28)

# ========================================================
# SLIDE 2: ANGGOTA KELOMPOK
# ========================================================
s2 = add_blank_slide_with_bg()
add_header(s2, "Tim Pengembang Proyek", "Anggota Kelompok 5 & Dosen Pengampu")

members = [
    ("Arief Kelana", "202433500362", "Project Manager & Fullstack Dev", "Memimpin perencanaan arsitektur, koordinasi tim, dan integrasi backend."),
    ("Muhammad Rifqi Arrahman", "202433500367", "System Analyst & Backend Dev", "Analisis kebutuhan sistem, pemodelan data TiDB, dan API Midtrans/Fonnte."),
    ("Amanda Salsabila", "202433500372", "UI/UX Designer & Frontend Dev", "Desain antarmuka mobile QR Web, styling kasir POS, dan prototipe antarmuka."),
    ("Nela Kartika Candra", "202433500377", "Database Engineer & QA Tester", "Perancangan skema relasi basis data, migrasi ORM, dan pengujian fitur."),
]

card_w = Inches(2.7)
card_h = Inches(4.5)
spacing = Inches(0.25)
start_x = Inches(0.8)

for i, (name, npm, role, desc) in enumerate(members):
    cx = start_x + i * (card_w + spacing)
    create_card(s2, cx, Inches(1.8), card_w, card_h)
    
    tb = s2.shapes.add_textbox(cx + Inches(0.15), Inches(1.95), card_w - Inches(0.3), card_h - Inches(0.3))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"MEMBER 0{i+1}"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    
    p2 = tf.add_paragraph()
    p2.text = name
    p2.font.size = Pt(15)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_BROWN
    p2.space_before = Pt(6)
    
    p3 = tf.add_paragraph()
    p3.text = f"NPM: {npm}"
    p3.font.size = Pt(12)
    p3.font.color.rgb = COLOR_DARK
    
    p4 = tf.add_paragraph()
    p4.text = role
    p4.font.size = Pt(11)
    p4.font.bold = True
    p4.font.color.rgb = COLOR_GREEN
    p4.space_before = Pt(8)
    
    p5 = tf.add_paragraph()
    p5.text = desc
    p5.font.size = Pt(10.5)
    p5.font.color.rgb = COLOR_GRAY
    p5.space_before = Pt(8)

# Footer Dosen
tb_dosen = s2.shapes.add_textbox(Inches(0.8), Inches(6.55), Inches(11.7), Inches(0.5))
p_dos = tb_dosen.text_frame.paragraphs[0]
p_dos.text = "Dosen Pengampu: Dieni Mulyasari, S.T., M.M. • Program Studi Sistem Informasi (FTIK UNINDRA)"
p_dos.font.size = Pt(11)
p_dos.font.italic = True
p_dos.font.color.rgb = COLOR_GRAY

# ========================================================
# SLIDE 3: PENDAHULUAN
# ========================================================
s3 = add_blank_slide_with_bg()
add_header(s3, "Latar Belakang Proyek", "Pendahuluan & Urgensi Digitalisasi Kedai TehYan")

intro_cards = [
    ("Profil Mitra Usaha", "Kedai TehYan Depok", "Unit usaha F&B di kawasan kampus Margonda Depok yang menyajikan aneka teh racik tradisional dan kekinian, melayani ratusan mahasiswa dan pelanggan harian."),
    ("Kebutuhan Transformasi", "Tuntutan Layanan Cepat", "Tingginya lonjakan pembeli pada jam istirahat kuliah menuntut kecepatan pelayanan transaksi di kasir serta ketepatan peracikan pesanan di bagian dapur."),
    ("Tujuan Sistem Terpadu", "Ekosistem Self-Ordering & POS", "Membangun sistem terintegrasi yang menghubungkan portal pemesanan mandiri QR pelanggan di meja, aplikasi kasir modern, dan pemotongan stok otomatis.")
]

for i, (tag, title, body) in enumerate(intro_cards):
    cy = Inches(1.8) + i * Inches(1.65)
    create_card(s3, Inches(0.8), cy, Inches(11.733), Inches(1.45))
    
    tb = s3.shapes.add_textbox(Inches(1.1), cy + Inches(0.15), Inches(11.1), Inches(1.15))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"{tag.upper()} • {title}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    
    p2 = tf.add_paragraph()
    p2.text = body
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = COLOR_DARK
    p2.space_before = Pt(4)

# ========================================================
# SLIDE 4: WAKTU & PELAKSANAAN
# ========================================================
s4 = add_blank_slide_with_bg()
add_header(s4, "Metodologi & Profil Mitra", "Waktu, Lokasi Pelaksanaan & Metode Penelitian")

create_card(s4, Inches(0.8), Inches(1.8), Inches(5.7), Inches(4.9))
tb_prof = s4.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.5))
tf_p = tb_prof.text_frame
tf_p.word_wrap = True
p = tf_p.paragraphs[0]
p.text = "PROFIL LOKASI & MITRA RISET"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

p2 = tf_p.add_paragraph()
p2.text = "• Nama UMKM: Kedai TehYan Depok\n• Pemilik (Owner): Muhammad Ryan Nur Fadillah\n• Alamat Kedai: Jl. Margonda No. 494F, Pondok Cina, Beji, Kota Depok, Jawa Barat\n• Segmen Konsumen: Mahasiswa Universitas Indonesia, Gunadarma, dan warga sekitar Margonda\n• Waktu Pelaksanaan: 18 September 2026 - Oktober 2026\n• Model Layanan: Dine-in (makan di tempat) dan Take-away (bawa pulang)"
p2.font.size = Pt(11.5)
p2.font.color.rgb = COLOR_DARK
p2.space_before = Pt(10)

create_card(s4, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
tb_met = s4.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
tf_m = tb_met.text_frame
tf_m.word_wrap = True
p_m = tf_m.paragraphs[0]
p_m.text = "METODE PENGEMBANGAN (SDLC)"
p_m.font.size = Pt(14)
p_m.font.bold = True
p_m.font.color.rgb = COLOR_GREEN

p_m2 = tf_m.add_paragraph()
p_m2.text = "1. Observasi & Wawancara Langsung:\n   Mengamati bottleneck antrean fisik dan wawancara mendalam bersama Owner.\n\n2. Studi Literatur:\n   Riset standarisasi UML, sistem POS ritel, dan modul ERP persediaan.\n\n3. Perancangan Sistem:\n   Pemodelan Use Case, Activity, Sequence, ERD, dan antarmuka UI/UX.\n\n4. Konstruksi Perangkat Lunak:\n   Pengembangan full-stack menggunakan Next.js, Vite React, Node.js, Prisma, dan TiDB Serverless."
p_m2.font.size = Pt(11)
p_m2.font.color.rgb = COLOR_DARK
p_m2.space_before = Pt(10)

# ========================================================
# SLIDE 5: PERMASALAHAN UMKM
# ========================================================
s5 = add_blank_slide_with_bg()
add_header(s5, "Identifikasi Masalah Lapangan", "Permasalahan Operasional UMKM Kedai TehYan")

problems = [
    ("Antrean Menumpuk di Kasir (Bottleneck)", "Pada jam sibuk makan siang dan sore hari, antrean kasir mengular 10-15 meter dengan waktu tunggu 12-18 menit, berisiko membatalkan pesanan pelanggan."),
    ("Keterbatasan Personel Kasir & Dapur", "Kedai hanya memiliki 2 staf per shift yang harus merangkap tugas menerima pesanan, mengurus pembayaran kasir, meracik sajian, dan membersihkan meja."),
    ("Selisih Pencatatan Stok (Mismatch 8-12%)", "Pencatatan sisa bahan baku teh, sirup, dan susu masih mengandalkan rekap kertas manual, menyebabkan stok habis tiba-tiba saat pelanggan memesan."),
    ("Potensi Human Error Nota Kertas", "Pesanan dicatat pada nota kertas manual yang rentan terselip, basah, atau salah baca varian (suhu panas/dingin dan level manis) di bagian dapur.")
]

for i, (title, desc) in enumerate(problems):
    row = i // 2
    col = i % 2
    cx = Inches(0.8) + col * Inches(5.95)
    cy = Inches(1.8) + row * Inches(2.45)
    
    create_card(s5, cx, cy, Inches(5.75), Inches(2.25))
    tb = s5.shapes.add_textbox(cx + Inches(0.2), cy + Inches(0.15), Inches(5.35), Inches(1.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"MASALAH #{i+1}"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = RGBColor(198, 40, 40)
    
    p2 = tf.add_paragraph()
    p2.text = title
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_BROWN
    p2.space_before = Pt(4)
    
    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.size = Pt(11)
    p3.font.color.rgb = COLOR_DARK
    p3.space_before = Pt(6)

# ========================================================
# SLIDE 6: SOLUSI YANG DIUSULKAN
# ========================================================
s6 = add_blank_slide_with_bg()
add_header(s6, "Strategi & Solusi Digital", "Solusi Sistem Terintegrasi Kedai TehYan")

solutions = [
    ("Self-Ordering QR Web (Next.js)", "Pelanggan langsung scan QR Code di meja makan menggunakan kamera ponsel. Membuka katalog digital interaktif tanpa perlu download aplikasi."),
    ("Point of Sale & Kitchen Display", "Aplikasi kasir responsif untuk staf yang menampilkan status antrean dapur secara real-time (Pending -> Preparing -> Ready -> Served)."),
    ("Integrasi ERP-lite Inventory", "Pemotongan saldo persediaan bahan baku secara otomatis setiap kali transaksi berhasil diverifikasi, mengeliminasi selisih stok fisik."),
    ("Multi-Channel Payment & WhatsApp", "Pembayaran fleksibel via Midtrans QRIS dinamis dan tunai di kasir, kustomisasi struk thermal (80/58mm), serta otomasi E-Receipt via WhatsApp Fonnte.")
]

for i, (title, desc) in enumerate(solutions):
    row = i // 2
    col = i % 2
    cx = Inches(0.8) + col * Inches(5.95)
    cy = Inches(1.8) + row * Inches(2.45)
    
    create_card(s6, cx, cy, Inches(5.75), Inches(2.25))
    tb = s6.shapes.add_textbox(cx + Inches(0.2), cy + Inches(0.15), Inches(5.35), Inches(1.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"SOLUSI #{i+1}"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    
    p2 = tf.add_paragraph()
    p2.text = title
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_BROWN
    p2.space_before = Pt(4)
    
    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.size = Pt(11)
    p3.font.color.rgb = COLOR_DARK
    p3.space_before = Pt(6)

# ========================================================
# SLIDE 7: ALIRAN DATA SISTEM
# ========================================================
s7 = add_blank_slide_with_bg()
add_header(s7, "Alur Proses Bisnis & Data", "Aliran Data Sistem POS & Self-Ordering Kedai TehYan")

create_card(s7, Inches(0.8), Inches(1.8), Inches(6.0), Inches(4.9))
tb_steps = s7.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.6), Inches(4.5))
tf_s = tb_steps.text_frame
tf_s.word_wrap = True

p = tf_s.paragraphs[0]
p.text = "TAHAPAN ALIRAN DATA TERINTEGRASI"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

steps = [
    "1. Konfigurasi Master Data: Admin mengelola katalog menu, varian modifier, dan men-generate QR Code meja.",
    "2. Pemesanan Mandiri: Pelanggan scan QR meja, memilih minuman/makanan, mengisi catatan khusus, nama, dan no WhatsApp.",
    "3. Pemrosesan Transaksi: Pesanan dikirim ke database TiDB; status meja menjadi OCCUPIED. Pembayaran via QRIS Midtrans atau Tunai.",
    "4. Otomasi ERP & Notifikasi: Sistem otomatis memotong stok bahan baku dan bot WhatsApp mengirimkan E-Receipt transaksi.",
    "5. Dapur & Pemanggilan: Barista update status READY, WhatsApp otomatis mengirim notifikasi ke ponsel pelanggan bahwa sajian siap diambil."
]

for st in steps:
    p_st = tf_s.add_paragraph()
    p_st.text = st
    p_st.font.size = Pt(10.5)
    p_st.font.color.rgb = COLOR_DARK
    p_st.space_before = Pt(8)

# Right: Diagram Image
create_card(s7, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.9))
if os.path.exists(img_flow):
    s7.shapes.add_picture(img_flow, Inches(7.3), Inches(2.0), width=Inches(5.0))

# ========================================================
# SLIDE 8: DIAGRAM KONTEKS
# ========================================================
s8 = add_blank_slide_with_bg()
add_header(s8, "Pemodelan Data Level 0", "Diagram Konteks Sistem POS & Self-Ordering")

create_card(s8, Inches(0.8), Inches(1.8), Inches(5.5), Inches(4.9))
tb_ctx = s8.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.1), Inches(4.5))
tf_c = tb_ctx.text_frame
tf_c.word_wrap = True

p = tf_c.paragraphs[0]
p.text = "5 ENTITAS UTAMA SISTEM"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

entities = [
    "• Pelanggan: Mengirim data pesanan, nomor WhatsApp, & catatan khusus. Menerima menu digital, QRIS dinamis, & notifikasi E-Receipt.",
    "• Kasir: Menerima antrean pesanan real-time, memvalidasi uang tunai, memperbarui status dapur, dan mencetak struk thermal.",
    "• Administrator (Owner): Mengelola master produk, stok bahan, akun staf, pengaturan layout struk, serta menerima laporan omzet.",
    "• Midtrans Payment Gateway: Menerima tagihan QRIS Charge dan mengirim webhook callback konfirmasi lunas (Settlement).",
    "• Fonnte WhatsApp Gateway: Menerima trigger pesan dari backend dan mengirim pesan E-Receipt & panggilan order READY ke pelanggan."
]

for ent in entities:
    p_e = tf_c.add_paragraph()
    p_e.text = ent
    p_e.font.size = Pt(10.5)
    p_e.font.color.rgb = COLOR_DARK
    p_e.space_before = Pt(8)

# Right: Diagram Konteks Image
create_card(s8, Inches(6.6), Inches(1.8), Inches(5.9), Inches(4.9))
if os.path.exists(img_dfd):
    s8.shapes.add_picture(img_dfd, Inches(6.8), Inches(2.0), width=Inches(5.5))

# ========================================================
# SLIDE 9: TAMPILAN LAPORAN
# ========================================================
s9 = add_blank_slide_with_bg()
add_header(s9, "Dashboard Analitik & Rekapitulasi", "Tampilan Antarmuka Laporan Penjualan")

create_card(s9, Inches(0.8), Inches(1.8), Inches(5.5), Inches(4.9))
tb_rep = s9.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.1), Inches(4.5))
tf_r = tb_rep.text_frame
tf_r.word_wrap = True

p = tf_r.paragraphs[0]
p.text = "FITUR DASHBOARD LAPORAN BISNIS"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

rep_features = [
    "• 4 Kartu Metrik Utama: Total Pendapatan Bersih, Rata-rata Nilai Transaksi, Jumlah Order Selesai, dan Pesanan Dibatalkan.",
    "• Filter Rentang Tanggal Interaktif: Memantau omzet harian, 7 hari terakhir, atau kustomisasi periode.",
    "• Grafik Tren Pendapatan: Visualisasi grafik batang/garis omzet untuk melihat puncak jam sibuk penjualan.",
    "• Distribusi Metode Pembayaran: Perbandingan transaksi QRIS Midtrans vs Pembayaran Tunai Kasir.",
    "• Rekapitulasi Produk Terlaris: Memantau menu terfavorit pelanggan untuk efisiensi pengadaan persediaan bahan baku."
]

for rf in rep_features:
    p_rf = tf_r.add_paragraph()
    p_rf.text = rf
    p_rf.font.size = Pt(10.5)
    p_rf.font.color.rgb = COLOR_DARK
    p_rf.space_before = Pt(8)

# Right: Mockup Image
create_card(s9, Inches(6.6), Inches(1.8), Inches(5.9), Inches(4.9))
if os.path.exists(img_rep):
    s9.shapes.add_picture(img_rep, Inches(6.8), Inches(2.0), width=Inches(5.5))

# ========================================================
# SLIDE 10: TAMPILAN PENGELOLA / ADMIN
# ========================================================
s10 = add_blank_slide_with_bg()
add_header(s10, "Antarmuka Kasir & Manajemen", "Tampilan Pengelola / Admin & Kasir POS")

create_card(s10, Inches(0.8), Inches(1.8), Inches(5.5), Inches(4.9))
tb_pos = s10.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.1), Inches(4.5))
tf_pos = tb_pos.text_frame
tf_pos.word_wrap = True

p = tf_pos.paragraphs[0]
p.text = "MODUL PENGELOLA & KASIR TERPADU"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

pos_features = [
    "• Cashier View: Pemesanan cepat kasir, kalkulator kembalian otomatis, dan pelunasan transaksi.",
    "• Kitchen Display Status: Pembaruan alur dapur secara realtime (Pending -> Preparing -> Ready -> Served).",
    "• Pengaturan Struk Kasir: Kustomisasi format struk thermal (80mm vs 58mm), identitas toko, dan live preview cetak.",
    "• WhatsApp Gateway Fonnte: Integrasi token API kedai, uji kirim pesan, dan otomasi E-Receipt langsung.",
    "• Manajemen Meja & QR: Pendaftaran meja makan fisik dan preview cetak stiker QR Code unik meja."
]

for pf in pos_features:
    p_pf = tf_pos.add_paragraph()
    p_pf.text = pf
    p_pf.font.size = Pt(10.5)
    p_pf.font.color.rgb = COLOR_DARK
    p_pf.space_before = Pt(8)

# Right: Mockup Image
create_card(s10, Inches(6.6), Inches(1.8), Inches(5.9), Inches(4.9))
if os.path.exists(img_pos):
    s10.shapes.add_picture(img_pos, Inches(6.8), Inches(2.0), width=Inches(5.5))

# ========================================================
# SLIDE 11: RANCANGAN BASIS DATA
# ========================================================
s11 = add_blank_slide_with_bg()
add_header(s11, "Struktur Relasi Data (TiDB Serverless)", "Rancangan Basis Data & Entity Relationship")

create_card(s11, Inches(0.8), Inches(1.8), Inches(5.5), Inches(4.9))
tb_erd = s11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.1), Inches(4.5))
tf_erd = tb_erd.text_frame
tf_erd.word_wrap = True

p = tf_erd.paragraphs[0]
p.text = "8 ENTITAS TABEL RELASIONAL"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

erd_tables = [
    "• Category & Product: Pengelompokan sajian, harga dasar, deskripsi, gambar, dan status ketersediaan.",
    "• ProductModifier & ModifierOption: Pilihan varian suhu (Panas/Dingin), level manis, topping, dan biaya tambahan.",
    "• Table: Nomor meja makan fisik, URL pemesanan mandiri, citra QR Code, dan status meja (AVAILABLE/OCCUPIED).",
    "• User: Kredensial staf (Admin & Kasir) terhubung Firebase Auth UID.",
    "• Order & OrderItem: Header transaksi, nomor WA pelanggan, catatan khusus, status pesanan, dan rincian item.",
    "• Payment: Pencatatan metode bayar (QRIS/CASH), nominal, kembalian, dan ID transaksi Midtrans."
]

for et in erd_tables:
    p_et = tf_erd.add_paragraph()
    p_et.text = et
    p_et.font.size = Pt(10.2)
    p_et.font.color.rgb = COLOR_DARK
    p_et.space_before = Pt(6)

# Right: ERD Image
create_card(s11, Inches(6.6), Inches(1.8), Inches(5.9), Inches(4.9))
if os.path.exists(img_erd):
    s11.shapes.add_picture(img_erd, Inches(6.8), Inches(2.0), width=Inches(5.5))

# ========================================================
# SLIDE 12: KESIMPULAN
# ========================================================
s12 = add_blank_slide_with_bg()
add_header(s12, "Evaluasi & Hasil Implementasi", "Kesimpulan Dampak Sistem Kedai TehYan")

conclusions = [
    ("Efisiensi Layanan & Pangkas Antrean > 60%", "Self-ordering QR membebaskan pelanggan dari antrean meja kasir; pemesanan langsung masuk ke sistem secara real-time."),
    ("Akurasi Persediaan Bahan Baku (0% Mismatch)", "Integrasi modul ERP persediaan memotong stok bahan baku otomatis saat pesanan lunas, mencegah kekurangan bahan saat jam operasional."),
    ("Eliminasi Human Error Pesanan Dapur", "Pengalihan dari nota kertas manual ke tiket pesanan digital memastikan catatan khusus dan pilihan varian suhu/manis terkirim presisi."),
    ("Digitalisasi Pembayaran & Paperless", "Pilihan pembayaran QRIS dinamis Midtrans dan E-Receipt otomatis via WhatsApp Fonnte menghadirkan alur transaksi modern dan ramah lingkungan."),
    ("Transparansi Laporan Keuangan", "Pemilik (Owner) dapat memantau pergerakan omzet harian dan performa produk terlaris secara real-time dari jarak jauh.")
]

for i, (title, desc) in enumerate(conclusions):
    cy = Inches(1.75) + i * Inches(1.0)
    create_card(s12, Inches(0.8), cy, Inches(11.733), Inches(0.9))
    
    tb = s12.shapes.add_textbox(Inches(1.0), cy + Inches(0.08), Inches(11.3), Inches(0.75))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"✔ {title}"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_DARK
    p2.space_before = Pt(2)

# ========================================================
# SLIDE 13: SARAN & PENUTUP
# ========================================================
s13 = add_blank_slide_with_bg()
add_header(s13, "Roadmap Masa Depan & Penutup", "Rencana Pengembangan Lanjutan & Sesi Tanya Jawab")

create_card(s13, Inches(0.8), Inches(1.8), Inches(6.5), Inches(4.9))
tb_rec = s13.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(6.1), Inches(4.5))
tf_rec = tb_rec.text_frame
tf_rec.word_wrap = True

p = tf_rec.paragraphs[0]
p.text = "SARAN & PENGEMBANGAN SISTEM"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

recs = [
    "1. Mode Offline-First (Progressive Web App):\n   Menjamin sistem kasir tetap berjalan lancar mencatat transaksi lokal saat koneksi internet kedai terputus sementara.",
    "2. Arsitektur Multi-Outlet:\n   Mempersiapkan sentralisasi pengelolaan menu, harga, dan laporan konsolidasi saat Kedai TehYan berekspansi membuka cabang baru.",
    "3. Prediksi Pengadaan Stok (Re-Order Point):\n   Analitik data historis untuk merekomendasikan jumlah belanja bahan baku mingguan secara otomatis kepada Owner.",
    "4. Program Loyalitas Pelanggan (Loyalty Points):\n   Akumulasi poin reward dan kupon diskon berbasis nomor WhatsApp pelanggan untuk mendorong repeat order mahasiswa."
]

for rc in recs:
    p_rc = tf_rec.add_paragraph()
    p_rc.text = rc
    p_rc.font.size = Pt(10.5)
    p_rc.font.color.rgb = COLOR_DARK
    p_rc.space_before = Pt(8)

# Right: Thank you & Q&A
create_card(s13, Inches(7.6), Inches(1.8), Inches(4.933), Inches(4.9), COLOR_BROWN, COLOR_BROWN)
tb_ty = s13.shapes.add_textbox(Inches(7.8), Inches(2.5), Inches(4.5), Inches(3.5))
tf_ty = tb_ty.text_frame
tf_ty.word_wrap = True

p_ty = tf_ty.paragraphs[0]
p_ty.alignment = PP_ALIGN.CENTER
p_ty.text = "TERIMA KASIH"
p_ty.font.size = Pt(28)
p_ty.font.bold = True
p_ty.font.color.rgb = COLOR_BG

p_qa = tf_ty.add_paragraph()
p_qa.alignment = PP_ALIGN.CENTER
p_qa.text = "Sesi Tanya Jawab (Q & A)\n\nKelompok 5 — Rekayasa E-Business\nUniversitas Indraprasta PGRI (UNINDRA)"
p_qa.font.size = Pt(14)
p_qa.font.color.rgb = RGBColor(230, 220, 205)
p_qa.space_before = Pt(16)

# Save presentations
prs.save(output_pptx)
prs.save(scratch_pptx)
print("Saved presentation to:", output_pptx)
print("Saved presentation to:", scratch_pptx)
