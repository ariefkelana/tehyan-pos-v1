import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

output_artifact_pptx = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Presentasi_Kedai_TehYan_Kelompok5.pptx"
output_scratch_pptx = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Presentasi_Kedai_TehYan_Kelompok5.pptx"

# Asset image paths
base_ui = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\UI_Prototypes_JPG"
base_sys = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Rancangan_Sistem_JPG"

img_qr_menu = os.path.join(base_ui, "UI_4_6_5_Self_Ordering_QR.jpg")
img_qr_cart = os.path.join(base_ui, "UI_4_6_6_Keranjang_QRIS.jpg")
img_pos_cashier = os.path.join(base_ui, "UI_4_6_2_Kasir_View.jpg")
img_pos_tables = os.path.join(base_ui, "UI_4_6_4_Manajemen_Meja.jpg")
img_pos_report = os.path.join(base_ui, "UI_4_6_7_Laporan_Penjualan.jpg")
img_pos_menu = os.path.join(base_ui, "UI_4_6_3_Manajemen_Menu.jpg")
img_dfd_context = os.path.join(base_sys, "2_Aliran_Data_DFD_Konteks_Level0.jpg")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color Scheme
COLOR_BG = RGBColor(255, 253, 235)      # Latte Cream #FFFDEB
COLOR_CARD = RGBColor(255, 255, 255)    # White
COLOR_BROWN = RGBColor(101, 66, 37)     # TehYan Brown #654225
COLOR_DARK = RGBColor(45, 30, 18)       # Espresso #2D1E12
COLOR_GREEN = RGBColor(46, 125, 50)     # Leaf Green #2E7D32
COLOR_RED = RGBColor(198, 40, 40)       # Accent Red
COLOR_GRAY = RGBColor(115, 105, 95)     # Subtitle gray
COLOR_BORDER = RGBColor(228, 218, 202)  # Card border
COLOR_CARD_DARK = RGBColor(245, 240, 230)

def add_blank_slide():
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_BG
    bg.line.fill.background()
    return slide

def add_header(slide, tag_text, title_text, subtitle_text=None):
    # Tag
    tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.3))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = tag_text.upper()
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_GREEN

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.7), Inches(0.6))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(22)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_BROWN

    if subtitle_text:
        p_sub = tf_title.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = COLOR_GRAY
        p_sub.space_before = Pt(2)

def create_card(slide, left, top, width, height, fill_color=COLOR_CARD, border_color=COLOR_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.2)
    return shape

# ==============================================================================
# SLIDE 1: [KETENTUAN 1] JUDUL PRESENTASI
# ==============================================================================
s1 = add_blank_slide()
create_card(s1, Inches(1.0), Inches(0.9), Inches(11.333), Inches(5.7), COLOR_CARD, COLOR_BROWN)

tb1 = s1.shapes.add_textbox(Inches(1.4), Inches(1.3), Inches(10.533), Inches(4.9))
tf1 = tb1.text_frame
tf1.word_wrap = True

p = tf1.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
p.text = "TUGAS BESAR MATA KULIAH REKAYASA E-BUSINESS"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_GREEN

p = tf1.add_paragraph()
p.alignment = PP_ALIGN.CENTER
p.text = "PENGEMBANGAN SISTEM PEMESANAN SELF-SERVICE BERBASIS QR CODE DAN PEMBAYARAN DIGITAL"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN
p.space_before = Pt(14)

p = tf1.add_paragraph()
p.alignment = PP_ALIGN.CENTER
p.text = "Studi Kasus: Sistem Point of Sale (POS) & Self-Ordering QR Terintegrasi ERP Inventory pada Kedai TehYan Depok"
p.font.size = Pt(14)
p.font.italic = True
p.font.color.rgb = COLOR_DARK
p.space_before = Pt(10)

p = tf1.add_paragraph()
p.alignment = PP_ALIGN.CENTER
p.text = "Dosen Pengampu: Dieni Mulyasari, S.T., M.M."
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN
p.space_before = Pt(20)

p = tf1.add_paragraph()
p.alignment = PP_ALIGN.CENTER
p.text = "Program Studi Sistem Informasi • Fakultas Teknik dan Ilmu Komputer\nUniversitas Indraprasta PGRI (UNINDRA) 2026"
p.font.size = Pt(11.5)
p.font.color.rgb = COLOR_GRAY
p.space_before = Pt(8)

# ==============================================================================
# SLIDE 2: [KETENTUAN 1] NAMA ANGGOTA KELOMPOK
# ==============================================================================
s2 = add_blank_slide()
add_header(s2, "Bagian 1: Identitas Tim Pengembang", "Anggota Kelompok 5 — Rekayasa E-Business", "Program Studi Sistem Informasi, FTIK, Universitas Indraprasta PGRI")

members = [
    ("Arief Kelana", "202433500362", "Project Manager & Fullstack Dev", 
     "Memimpin arsitektur sistem, koordinasi repositori tim, integrasi API, dan deployment cloud."),
    ("Muhammad Rifqi Arrahman", "202433500367", "System Analyst & Backend Dev", 
     "Analisis kebutuhan bisnis, pemodelan data relasional TiDB Cloud, dan integrasi Payment Gateway."),
    ("Amanda Salsabila", "202433500372", "UI/UX Designer & Frontend Dev", 
     "Desain antarmuka mobile-first QR Web, styling kasir POS, prototipe fungsional, dan usability."),
    ("Nela Kartika Candra", "202433500377", "Database Engineer & QA Tester", 
     "Perancangan skema tabel Prisma ORM, pengujian fungsionalitas transaksi, dan audit data stok."),
]

card_w = Inches(2.7)
card_h = Inches(4.7)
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
    
    p = tf.add_paragraph()
    p.text = name
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    p.space_before = Pt(6)
    
    p = tf.add_paragraph()
    p.text = f"NPM: {npm}"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(2)
    
    p = tf.add_paragraph()
    p.text = role
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    p.space_before = Pt(10)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_GRAY
    p.space_before = Pt(8)

# ==============================================================================
# SLIDE 3: [KETENTUAN 2] LATAR BELAKANG SISTEM
# ==============================================================================
s3 = add_blank_slide()
add_header(s3, "Bagian 2: Latar Belakang & Profil Usaha", "Latar Belakang Pengembangan Sistem pada Kedai TehYan", "Transformasi proses bisnis kuliner UMKM dari metode konvensional menuju ekosistem digital terpadu")

bg_cards = [
    ("Profil Mitra Usaha", "Kedai TehYan Depok",
     "Kedai TehYan merupakan unit bisnis F&B di kawasan strategis mahasiswa Jl. Margonda No. 494F, Pondok Cina, Beji, Kota Depok (Owner: Muhammad Ryan Nur Fadillah). Menyajikan aneka sajian teh racik tradisional dan kontemporer berkualitas tinggi dengan ratusan pelanggan harian."),
    ("Fenomena Perilaku Konsumen", "Konsumen Tech-Savvy & Waktu Terbatas",
     "Mayoritas pelanggan adalah mahasiswa UI, Gunadarma, dan pekerja sekitar yang terbiasa bertransaksi digital secara mandiri menggunakan smartphone. Konsumen membutuhkan layanan pemesanan yang cepat, praktis, dan tanpa harus menunggu antrean panjang."),
    ("Kebutuhan Digitalisasi Operasional", "Tuntutan Akurasi & Efisiensi",
     "Seiring melonjaknya volume pesanan saat jam makan siang dan sore hari, sistem manual rentan menimbulkan keterlambatan transaksi, kekeliruan peracikan di dapur, dan ketidaksesuaian saldo stok persediaan bahan baku.")
]

for i, (tag, title, body) in enumerate(bg_cards):
    cy = Inches(1.8) + i * Inches(1.65)
    create_card(s3, Inches(0.8), cy, Inches(11.733), Inches(1.45))
    
    tb = s3.shapes.add_textbox(Inches(1.1), cy + Inches(0.12), Inches(11.1), Inches(1.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"{tag.upper()} • {title}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    
    p = tf.add_paragraph()
    p.text = body
    p.font.size = Pt(11)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(4)

# ==============================================================================
# SLIDE 4: [KETENTUAN 2] PERMASALAHAN SISTEM (PROBLEM STATEMENT)
# ==============================================================================
s4 = add_blank_slide()
add_header(s4, "Bagian 2: Identifikasi Masalah", "Permasalahan Operasional Sistem Berjalan", "Empat hambatan utama yang terjadi pada operasional konvensional Kedai TehYan")

problems = [
    ("Penumpukan Antrean di Kasir (Bottleneck)",
     "Pada jam sibuk makan siang (13.00-15.00) dan malam (18.00-21.00), antrean fisik di kasir mengular 10-15 meter dengan waktu tunggu 12-18 menit per transaksi, memicu kelelahan pelanggan dan pembatalan pesanan."),
    ("Keterbatasan Personel Kasir & Barista",
     "Kedai hanya memiliki 2 staf per shift yang harus merangkap tugas menerima pesanan, mengurus uang kasir, meracik teh di dapur, dan menyajikan gelas ke meja. Beban ganda ini memperlambat ritme layanan."),
    ("Selisih Stok Bahan Baku (Mismatch 8-12%)",
     "Pencatatan sisa daun teh, susu, dan sirup masih mengandalkan rekap kertas manual di akhir hari. Terjadi selisih stok hingga 12% dan seringkali menu kehabisan stok mendadak saat pelanggan sudah memesan."),
    ("Kerapuhan Nota Kertas & Human Error",
     "Pesanan dicatat pada kertas nota yang rentan terselip, basah di bar dapur, atau salah membaca catatan varian (suhu es/panas dan kadar gula), mengakibatkan komplain pelanggan harian.")
]

for i, (title, desc) in enumerate(problems):
    row = i // 2
    col = i % 2
    cx = Inches(0.8) + col * Inches(5.95)
    cy = Inches(1.8) + row * Inches(2.45)
    
    create_card(s4, cx, cy, Inches(5.75), Inches(2.25))
    tb = s4.shapes.add_textbox(cx + Inches(0.2), cy + Inches(0.15), Inches(5.35), Inches(1.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"MASALAH OPERASIONAL #{i+1}"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_RED
    
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    p.space_before = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(6)

# ==============================================================================
# SLIDE 5: [KETENTUAN 3] TUJUAN SISTEM
# ==============================================================================
s5 = add_blank_slide()
add_header(s5, "Bagian 3: Tujuan Sistem", "Tujuan Perancangan & Implementasi Sistem", "Sasaran terukur yang dicapai melalui digitalisasi sistem informasi Kedai TehYan")

goals = [
    ("Memangkas Durasi Antrean Kasir > 60%",
     "Mengeliminasi antrean panjang di meja kasir dengan menyediakan portal pemesanan mandiri (self-service) berbasis pemindaian QR Code di setiap meja makan tanpa perlu mengunduh aplikasi."),
    ("Otomasi Sinkronisasi Stok Bahan Baku (ERP-Lite)",
     "Menghubungkan kasir penjualan langsung dengan modul inventory sehingga kuantitas bahan baku otomatis terpotong saat transaksi berstatus lunas, mengeliminasi selisih stok."),
    ("Menyediakan Pembayaran Digital Multi-Kanal",
     "Memfasilitasi pembayaran nontunai fleksibel menggunakan QRIS dinamis Midtrans dengan verifikasi callback otomatis serta tetap mengakomodasi opsi pembayaran tunai kasir."),
    ("Otomasi Notifikasi & Bukti Transaksi E-Receipt",
     "Mengintegrasikan WhatsApp Gateway Fonnte untuk menerbitkan struk belanja digital langsung ke nomor WhatsApp pelanggan serta memberi sinyal otomatis saat pesanan siap diambil.")
]

for i, (title, desc) in enumerate(goals):
    row = i // 2
    col = i % 2
    cx = Inches(0.8) + col * Inches(5.95)
    cy = Inches(1.8) + row * Inches(2.45)
    
    create_card(s5, cx, cy, Inches(5.75), Inches(2.25))
    tb = s5.shapes.add_textbox(cx + Inches(0.2), cy + Inches(0.15), Inches(5.35), Inches(1.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"TARGET TUJUAN #{i+1}"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    p.space_before = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(6)

# ==============================================================================
# SLIDE 6: [KETENTUAN 3] MANFAAT SISTEM
# ==============================================================================
s6 = add_blank_slide()
add_header(s6, "Bagian 3: Manfaat Sistem", "Manfaat Sistem bagi Para Pemangku Kepentingan", "Dampak positif nyata yang dirasakan oleh pelanggan, staf operasional, dan pemilik kedai")

benefits = [
    ("Bagi Pelanggan (Customer)", COLOR_GREEN, [
        "Pemesanan Cepat: Langsung pesan dari meja via HP tanpa antre berdiri.",
        "Kustomisasi Presisi: Bebas memilih varian suhu (panas/es), kadar gula, dan topping.",
        "Transparansi Pembayaran: Bayar instan via QRIS dan terima bukti E-Receipt resmi di WhatsApp.",
        "Panggilan Otomatis: Menerima pesan WhatsApp ketika pesanan selesai diracik oleh barista."
    ]),
    ("Bagi Kasir & Barista (Staff)", COLOR_BROWN, [
        "Fokus Peracikan: Staf tidak lagi kewalahan melayani antrean antarmuka kasir yang panjang.",
        "Kitchen Display Digital: Daftar pesanan tersusun rapi dengan status alur racikan yang jelas.",
        "Kalkulator Kasir Otomatis: Menghitung uang kembalian secara otomatis tanpa salah hitung.",
        "Cetak Struk Fleksibel: Cetak struk kasir thermal (80mm / 58mm) sesuai kebutuhan fisik."
    ]),
    ("Bagi Pemilik (Owner)", COLOR_DARK, [
        "Akurasi Stok Bahan Baku: Menghilangkan kerugian selisih persediaan (0% mismatch).",
        "Transparansi Omzet Real-Time: Memantau grafik penjualan harian dan total kas dari jarak jauh.",
        "Efisiensi Biaya Operasional: Meningkatkan kapasitas saji tanpa perlu menambah jumlah staf.",
        "Data-Driven Decisions: Mengetahui menu terlaris untuk efisiensi pengadaan bahan mingguan."
    ])
]

card_w3 = Inches(3.7)
card_h3 = Inches(4.7)
spacing3 = Inches(0.28)
start_x3 = Inches(0.8)

for i, (title, color_badge, points) in enumerate(benefits):
    cx = start_x3 + i * (card_w3 + spacing3)
    create_card(s6, cx, Inches(1.8), card_w3, card_h3)
    
    tb = s6.shapes.add_textbox(cx + Inches(0.2), Inches(1.95), card_w3 - Inches(0.4), card_h3 - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"PILAR MANFAAT 0{i+1}"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = color_badge
    
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    p.space_before = Pt(4)
    
    for pt in points:
        p_pt = tf.add_paragraph()
        p_pt.text = f"✔ {pt}"
        p_pt.font.size = Pt(10)
        p_pt.font.color.rgb = COLOR_DARK
        p_pt.space_before = Pt(6)

# ==============================================================================
# SLIDE 7: [KETENTUAN 4] ANALISIS KEBUTUHAN SISTEM
# ==============================================================================
s7 = add_blank_slide()
add_header(s7, "Bagian 4: Analisis Kebutuhan", "Analisis Kebutuhan Sistem (Fungsional & Non-Fungsional)", "Spesifikasi kebutuhan perangkat lunak dan aliran data antar-entitas")

# Left Column: Requirements
create_card(s7, Inches(0.8), Inches(1.8), Inches(5.8), Inches(4.9))
tb_req = s7.shapes.add_textbox(Inches(1.0), Inches(1.95), Inches(5.4), Inches(4.5))
tf_req = tb_req.text_frame
tf_req.word_wrap = True

p = tf_req.paragraphs[0]
p.text = "1. KEBUTUHAN FUNGSIONAL UTAMA"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

func_reqs = [
    "Autentikasi Pengguna: Login Admin dan Kasir berbasis Firebase Authentication.",
    "Manajemen Katalog & Meja: Pengelolaan data produk, varian suhu/topping, dan nomor meja makan.",
    "Generator QR Meja: Pembuatan kode QR meja unik otomatis untuk akses pemesanan mandiri.",
    "Pemesanan Mandiri (QR-Web): Pelanggan memilih sajian, menentukan varian, dan mengisi nomor WhatsApp.",
    "Verifikasi Pembayaran: Integrasi QRIS Midtrans dengan webhook callback otomatis dan pelunasan tunai kasir.",
    "Integrasi ERP Stok: Pengurangan kuantitas bahan baku otomatis saat pesanan terverifikasi.",
    "Otomasi WhatsApp Fonnte: Pengiriman bukti E-Receipt dan sinyal pesanan READY ke pelanggan."
]
for fr in func_reqs:
    p_fr = tf_req.add_paragraph()
    p_fr.text = f"• {fr}"
    p_fr.font.size = Pt(9.5)
    p_fr.font.color.rgb = COLOR_DARK
    p_fr.space_before = Pt(3)

p_nf = tf_req.add_paragraph()
p_nf.text = "2. KEBUTUHAN NON-FUNGSIONAL"
p_nf.font.size = Pt(12)
p_nf.font.bold = True
p_nf.font.color.rgb = COLOR_GREEN
p_nf.space_before = Pt(8)

non_funcs = [
    "Performa & Responsivitas: Kecepatan muat halaman < 2 detik dan antarmuka kasir tanpa reload.",
    "Keamanan Data: Kepatuhan transaksi ACID pada database TiDB dan enkripsi token Firebase.",
    "Desain Mobile-First: Tampilan web responsif menyesuaikan layar smartphone berbagai ukuran."
]
for nf in non_funcs:
    p_nf_item = tf_req.add_paragraph()
    p_nf_item.text = f"• {nf}"
    p_nf_item.font.size = Pt(9.5)
    p_nf_item.font.color.rgb = COLOR_DARK
    p_nf_item.space_before = Pt(2)

# Right Column: Diagram Konteks
create_card(s7, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
tb_diag = s7.shapes.add_textbox(Inches(7.0), Inches(1.9), Inches(5.3), Inches(0.4))
p_d = tb_diag.text_frame.paragraphs[0]
p_d.text = "DIAGRAM KONTEKS ALIRAN DATA (DFD LEVEL 0)"
p_d.font.size = Pt(11)
p_d.font.bold = True
p_d.font.color.rgb = COLOR_BROWN

if os.path.exists(img_dfd_context):
    s7.shapes.add_picture(img_dfd_context, Inches(7.0), Inches(2.35), width=Inches(5.3))

# ==============================================================================
# SLIDE 8: [KETENTUAN 4] FITUR-FITUR SISTEM
# ==============================================================================
s8 = add_blank_slide()
add_header(s8, "Bagian 4: Fitur-Fitur Sistem", "Fitur Unggulan Sistem Informasi Kedai TehYan", "Fitur komprehensif yang dirancang untuk mendukung ekosistem penjualan F&B modern")

features_list = [
    ("1. Self-Ordering QR Web", "Katalog menu digital interaktif, pemesanan mandiri dari meja tanpa install aplikasi, opsi suhu (panas/dingin), catatan khusus, dan nomor WhatsApp."),
    ("2. Kasir POS & Kitchen Display", "Antarmuka kasir reaktif, kalkulator kembalian otomatis, pemantauan status pesanan dapur secara real-time (Pending -> Preparing -> Ready -> Served)."),
    ("3. Otomasi ERP Stok Persediaan", "Sinkronisasi otomatis pemotongan kuantitas stok bahan baku saat transaksi terverifikasi lunas, mencegah selisih fisik vs administrasi."),
    ("4. Midtrans QRIS Dinamis", "Penerbitan kode QRIS dinamis resmi melalui Midtrans Payment Gateway dengan notifikasi pelunasan instan melalui Webhook Settlement."),
    ("5. WhatsApp Gateway Fonnte", "Pengiriman struk E-Receipt digital langsung ke nomor WhatsApp pelanggan serta notifikasi otomatis saat pesanan siap diambil di bar."),
    ("6. Kustomisasi Struk Thermal", "Pengaturan ukuran kertas struk kasir (80mm Desktop POS vs 58mm Mini Bluetooth), toggle identitas kedai, dan live preview cetak.")
]

for i, (title, desc) in enumerate(features_list):
    row = i // 2
    col = i % 2
    cx = Inches(0.8) + col * Inches(5.95)
    cy = Inches(1.8) + row * Inches(1.65)
    
    create_card(s8, cx, cy, Inches(5.75), Inches(1.48))
    tb = s8.shapes.add_textbox(cx + Inches(0.2), cy + Inches(0.1), Inches(5.35), Inches(1.25))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(3)

# ==============================================================================
# SLIDE 9: [KETENTUAN 5] TEKNOLOGI YANG DIGUNAKAN (TECH STACK)
# ==============================================================================
s9 = add_blank_slide()
add_header(s9, "Bagian 5: Teknologi yang Digunakan", "Teknologi & Bahasa Pemrograman (Tech Stack)", "Arsitektur Cloud-Native modern yang menjamin skalabilitas, kecepatan render, dan integritas data")

techs = [
    ("React.js 18 + Vite", "Frontend Kasir POS", "JavaScript (JSX)", 
     "Membangun antarmuka kasir yang responsif, berkecepatan tinggi tanpa reload halaman saat memilih menu, memproses pembayaran, dan monitoring dapur."),
    ("Next.js 14 (App Router)", "Frontend Self-Ordering", "JavaScript (JSX)", 
     "Framework React tingkat lanjut untuk menyajikan katalog menu digital mobile-first secara instan di HP pelanggan saat scan QR tanpa perlu install aplikasi."),
    ("Node.js & Express.js", "Backend Serverless API", "JavaScript", 
     "Menyediakan arsitektur RESTful API event-driven yang efisien menangani permintaan transaksi tinggi dan webhook pembayaran Midtrans secara non-blocking."),
    ("TiDB Cloud Serverless", "Basis Data Relasional", "SQL / MySQL Protocol", 
     "Cloud database terdistribusi dengan kepatuhan penuh ACID untuk menjamin keamanan transaksi finansial dan relasi data katalog, meja, serta pesanan."),
    ("Prisma ORM", "Object-Relational Mapping", "Prisma Schema", 
     "Memfasilitasi query basis data yang type-safe, otomatisasi migrasi skema tabel, dan efisiensi query agregasi laporan omzet keuangan."),
    ("Tailwind CSS", "Styling & Responsive UI", "CSS3 / HTML5", 
     "Styling berbasis utility-first untuk desain adaptif mobile dan tablet, serta kontrol media cetak printer thermal (80mm dan 58mm)."),
    ("Midtrans Payment Gateway", "Fintech / QRIS Dinamis", "REST API", 
     "Penyedia gerbang pembayaran resmi untuk memproses transaksi nontunai via QRIS nasional yang terverifikasi otomatis melalui Webhook callback."),
    ("Fonnte WhatsApp API", "Gateway Notifikasi", "REST API", 
     "Layanan otomasi pengiriman struk digital E-Receipt dan panggilan antrean READY langsung ke nomor ponsel pelanggan tanpa ketergantungan server lokal.")
]

for i, (name, layer, lang, desc) in enumerate(techs):
    row = i // 2
    col = i % 2
    cx = Inches(0.8) + col * Inches(5.95)
    cy = Inches(1.8) + row * Inches(1.25)
    
    create_card(s9, cx, cy, Inches(5.75), Inches(1.12))
    tb = s9.shapes.add_textbox(cx + Inches(0.18), cy + Inches(0.08), Inches(5.39), Inches(0.96))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"{name} • "
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_BROWN
    r_lay = p.add_run()
    r_lay.text = f"[{layer}]"
    r_lay.font.size = Pt(10)
    r_lay.font.bold = True
    r_lay.font.color.rgb = COLOR_GREEN
    
    p2 = tf.add_paragraph()
    p2.text = f"Bahasa: {lang} — {desc}"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = COLOR_DARK
    p2.space_before = Pt(2)

# ==============================================================================
# SLIDE 10: [KETENTUAN 6] SCREENSHOT 1: PORTAL PEMESANAN PELANGGAN (QR-WEB)
# ==============================================================================
s10 = add_blank_slide()
add_header(s10, "Bagian 6: Screenshot & Fitur Aplikasi", "Tampilan Portal Pemesanan Mandiri Pelanggan (QR-Web)", "Antarmuka mobile-first bagi pelanggan di meja makan tanpa perlu instalasi aplikasi")

# Left Image: Katalog Menu
create_card(s10, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.9))
if os.path.exists(img_qr_menu):
    s10.shapes.add_picture(img_qr_menu, Inches(0.9), Inches(1.9), width=Inches(3.4))

# Center Image: Keranjang & QRIS
create_card(s10, Inches(4.7), Inches(1.8), Inches(3.6), Inches(4.9))
if os.path.exists(img_qr_cart):
    s10.shapes.add_picture(img_qr_cart, Inches(4.8), Inches(1.9), width=Inches(3.4))

# Right Box: Deskripsi Fitur
create_card(s10, Inches(8.6), Inches(1.8), Inches(3.933), Inches(4.9))
tb_desc10 = s10.shapes.add_textbox(Inches(8.8), Inches(1.95), Inches(3.533), Inches(4.5))
tf10 = tb_desc10.text_frame
tf10.word_wrap = True

p = tf10.paragraphs[0]
p.text = "FITUR SELF-ORDERING QR"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

features_qr = [
    "Scan Stiker Meja: URL unik langsung membuka katalog sesuai nomor meja pelanggan.",
    "Katalog Dinamis: Filter kategori produk (Original Tea, Milk Tea, Signature, Snacks).",
    "Modal Kustomisasi Menu: Memilih varian suhu (Panas/Dingin), level manis, dan aneka topping tambahan.",
    "Formulir Pemesan: Pelanggan mengisi Nama Pemesan, Catatan Khusus (misal: 'gula dipisah'), dan Nomor WhatsApp.",
    "Bayar QRIS Dinamis: Layar menampilkan kode QRIS Midtrans resmi yang dapat discan oleh semua e-wallet (GoPay, OVO, Dana, BCA).",
    "Status Meja Terupdate: Setelah transaksi dikirim, meja otomatis berstatus OCCUPIED di sistem kasir."
]
for fq in features_qr:
    p_fq = tf10.add_paragraph()
    p_fq.text = f"✔ {fq}"
    p_fq.font.size = Pt(9.5)
    p_fq.font.color.rgb = COLOR_DARK
    p_fq.space_before = Pt(5)

# ==============================================================================
# SLIDE 11: [KETENTUAN 6] SCREENSHOT 2: KASIR POS & KITCHEN DISPLAY
# ==============================================================================
s11 = add_blank_slide()
add_header(s11, "Bagian 6: Screenshot & Fitur Aplikasi", "Tampilan Antarmuka Kasir POS & Manajemen Meja", "Aplikasi titik penjualan (POS) untuk staf kasir dan pemantauan alur racikan dapur")

# Left Column: Image Kasir POS
create_card(s11, Inches(0.8), Inches(1.8), Inches(6.0), Inches(4.9))
if os.path.exists(img_pos_cashier):
    s11.shapes.add_picture(img_pos_cashier, Inches(0.95), Inches(1.95), width=Inches(5.7))

# Right Column: Image Manajemen Meja & Deskripsi
create_card(s11, Inches(7.1), Inches(1.8), Inches(5.433), Inches(4.9))
tb_desc11 = s11.shapes.add_textbox(Inches(7.3), Inches(1.95), Inches(5.033), Inches(4.5))
tf11 = tb_desc11.text_frame
tf11.word_wrap = True

p = tf11.paragraphs[0]
p.text = "FITUR KASIR POS & DAPUR"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

features_pos = [
    "Grid Menu Cepat: Kasir dapat menambahkan pesanan manual dengan satu sentuhan.",
    "Monitoring Dapur Real-Time: Kartu pesanan menampilkan status alur (Pending ➔ Preparing ➔ Ready ➔ Served).",
    "Kalkulator Pembayaran Tunai: Memasukkan nominal uang fisik pelanggan dan menghitung uang kembalian secara presisi.",
    "Pemberitahuan Otomatis: Saat kasir klik 'READY', WhatsApp otomatis memanggil pelanggan mengambil pesanan.",
    "Cetak Struk Kasir: Terhubung langsung ke printer thermal fisik kasir.",
    "Manajemen Meja & QR: Pendaftaran meja kedai dan generator cetak stiker kode QR meja."
]
for fp in features_pos:
    p_fp = tf11.add_paragraph()
    p_fp.text = f"✔ {fp}"
    p_fp.font.size = Pt(10)
    p_fp.font.color.rgb = COLOR_DARK
    p_fp.space_before = Pt(6)

# ==============================================================================
# SLIDE 12: [KETENTUAN 6] SCREENSHOT 3: LAPORAN ANALITIK & PENGATURAN STRUK
# ==============================================================================
s12 = add_blank_slide()
add_header(s12, "Bagian 6: Screenshot & Fitur Aplikasi", "Tampilan Dashboard Analitik & Laporan Penjualan", "Pusat evaluasi performa bisnis harian dan konfigurasi pengaturan sistem bagi Owner")

# Left Column: Image Laporan Penjualan
create_card(s12, Inches(0.8), Inches(1.8), Inches(6.0), Inches(4.9))
if os.path.exists(img_pos_report):
    s12.shapes.add_picture(img_pos_report, Inches(0.95), Inches(1.95), width=Inches(5.7))

# Right Column: Deskripsi Modul Laporan & Struk
create_card(s12, Inches(7.1), Inches(1.8), Inches(5.433), Inches(4.9))
tb_desc12 = s12.shapes.add_textbox(Inches(7.3), Inches(1.95), Inches(5.033), Inches(4.5))
tf12 = tb_desc12.text_frame
tf12.word_wrap = True

p = tf12.paragraphs[0]
p.text = "ANALITIK PENJUALAN & SETTING KEDAI"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

features_rep = [
    "4 Kartu Metrik Bisnis: Total Pendapatan Bersih, Rata-rata Nilai Transaksi, Jumlah Order Sukses, dan Pesanan Dibatalkan.",
    "Penyaring Periode Fleksibel: Filter data transaksi harian, 7 hari terakhir, atau kustomisasi rentang tanggal.",
    "Grafik Tren Omzet: Memantau lonjakan jam sibuk penjualan kedai secara visual.",
    "Distribusi Pembayaran: Membandingkan rasio transaksi QRIS Midtrans vs Pembayaran Tunai Kasir.",
    "Rekap Menu Terlaris: Mengetahui produk terfavorit untuk perencanaan belanja bahan baku mingguan.",
    "Kustomisasi Format Struk: Pengaturan ukuran kertas thermal (80mm vs 58mm), identitas toko, slogan, dan live preview struk.",
    "WhatsApp Gateway Setting: Monitoring token API Fonnte dan status koneksi bot WhatsApp kedai."
]
for frp in features_rep:
    p_frp = tf12.add_paragraph()
    p_frp.text = f"✔ {frp}"
    p_frp.font.size = Pt(9.5)
    p_frp.font.color.rgb = COLOR_DARK
    p_frp.space_before = Pt(4)

# ==============================================================================
# SLIDE 13: [KETENTUAN 7] KESIMPULAN HASIL SISTEM
# ==============================================================================
s13 = add_blank_slide()
add_header(s13, "Bagian 7: Kesimpulan Sistem", "Kesimpulan Hasil Implementasi Sistem", "Dampak positif dan pencapaian nyata pengembangan sistem informasi pada Kedai TehYan")

conclusions = [
    ("Efisiensi Layanan & Pengurangan Antrean Kasir > 60%",
     "Penerapan sistem pemesanan mandiri (self-service) berbasis QR Code berhasil memecah kerumunan antrean di kasir. Pelanggan dapat langsung memesan dari meja makan dengan nyaman."),
    ("Akurasi Pengelolaan Stok Bahan Baku (0% Mismatch)",
     "Sistem kasir yang terintegrasi dengan modul ERP Inventory secara otomatis memotong stok bahan baku setiap transaksi lunas, mengeliminasi selisih stok manual dan mencegah kekosongan bahan saat jam operasional."),
    ("Peningkatan Kualitas Layanan & Eliminasi Human Error",
     "Pengalihan dari nota kertas manual ke tiket pesanan digital memastikan catatan khusus dan pilihan varian suhu/manis terkirim presisi ke layar dapur, menghilangkan risiko nota hilang atau pesanan salah buat."),
    ("Digitalisasi Pembayaran Fleksibel & Transparan",
     "Integrasi pembayaran digital QRIS dinamis Midtrans, kustomisasi struk thermal (80mm & 58mm), serta otomasi E-Receipt via WhatsApp Gateway Fonnte berhasil menciptakan alur transaksi modern dan ramah lingkungan."),
    ("Pengambilan Keputusan Bisnis Berbasis Data Nyata",
     "Dashboard analitik mempermudah pemilik kedai (Owner) dalam memantau pendapatan harian, mengevaluasi menu terlaris, dan merencanakan pengadaan bahan baku secara presisi dari jarak jauh.")
]

for i, (title, desc) in enumerate(conclusions):
    cy = Inches(1.75) + i * Inches(1.0)
    create_card(s13, Inches(0.8), cy, Inches(11.733), Inches(0.92))
    
    tb = s13.shapes.add_textbox(Inches(1.0), cy + Inches(0.08), Inches(11.3), Inches(0.76))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"✔ {title}"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_DARK
    p2.space_before = Pt(2)

# ==============================================================================
# SLIDE 14: [KETENTUAN 7] SARAN PENGEMBANGAN LEBIH LANJUT & PENUTUP
# ==============================================================================
s14 = add_blank_slide()
add_header(s14, "Bagian 7: Saran Pengembangan", "Saran & Rencana Pengembangan Lanjutan (Roadmap)", "Langkah strategis penyempurnaan sistem pada masa depan untuk mendukung ekspansi bisnis")

# Left Column: Recommendations
create_card(s14, Inches(0.8), Inches(1.8), Inches(6.5), Inches(4.9))
tb_rec = s14.shapes.add_textbox(Inches(1.0), Inches(1.95), Inches(6.1), Inches(4.5))
tf_rec = tb_rec.text_frame
tf_rec.word_wrap = True

p = tf_rec.paragraphs[0]
p.text = "ROADMAP PENGEMBANGAN MASA DEPAN"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_BROWN

recs = [
    ("Mode Offline-First (Progressive Web App):",
     "Mengembangkan kapabilitas sinkronisasi lokal agar aplikasi kasir POS tetap dapat mencatat transaksi saat koneksi internet kedai terputus sementara, lalu otomatis sinkron saat online kembali."),
    ("Arsitektur Multi-Outlet & Waralaba:",
     "Mempersiapkan sentralisasi pengelolaan master menu, variasi harga per wilayah, dan laporan konsolidasi saat Kedai TehYan membuka cabang gerai baru di masa mendatang."),
    ("Analisis Prediksi Pengadaan Stok (Re-Order Point):",
     "Menerapkan algoritma analitik prediktif berbasis data historis penjualan untuk memberikan rekomendasi otomatis waktu dan kuantitas pengadaan bahan baku mingguan bagi Owner."),
    ("Program Loyalitas Pelanggan (Customer Loyalty Points):",
     "Menambahkan fitur pengumpulan poin reward dan kupon diskon berbasis nomor WhatsApp pelanggan untuk mempertahankan retensi pelanggan mahasiswa.")
]

for title, body in recs:
    p_t = tf_rec.add_paragraph()
    p_t.text = f"• {title}"
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_BROWN
    p_t.space_before = Pt(6)
    
    p_b = tf_rec.add_paragraph()
    p_b.text = body
    p_b.font.size = Pt(10)
    p_b.font.color.rgb = COLOR_DARK
    p_b.space_before = Pt(1)

# Right Column: Thank You Box
create_card(s14, Inches(7.6), Inches(1.8), Inches(4.933), Inches(4.9), COLOR_BROWN, COLOR_BROWN)
tb_ty = s14.shapes.add_textbox(Inches(7.8), Inches(2.3), Inches(4.5), Inches(3.8))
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
p_qa.font.size = Pt(13)
p_qa.font.color.rgb = RGBColor(230, 220, 205)
p_qa.space_before = Pt(16)

# Save presentation to both paths
prs.save(output_artifact_pptx)
prs.save(output_scratch_pptx)
print("Successfully generated PPT presentation:")
print("Artifact PPTX:", output_artifact_pptx)
print("Scratch PPTX:", output_scratch_pptx)
