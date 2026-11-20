# File: build_full_report.py
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

source_doc_path = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\.user_uploaded\media_1792141911898_564824da.docx"
output_doc_path = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Laporan_Project_Kedai_TehYan_Lengkap.docx"
artifact_doc_path = r"C:\Users\USER\.gemini\antigravity\brain\fa98b1a4-4675-4cdf-89ca-8ce960db718d\Laporan_Project_Kedai_TehYan_Lengkap.docx"

act_img_dir = r"C:\Users\USER\.gemini\antigravity\scratch\tehyan-pos-v1\Activity_Diagrams_JPG"

doc = docx.Document(source_doc_path)

def set_cell_border(cell, **kwargs):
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

def set_cell_shading(cell, color_hex):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)

border_gray = {'val': 'single', 'sz': 4, 'color': '888888'}

# 1. FIX TYPOS ACROSS EXISTING PARAGRAPHS
print("Fixing typos in document...")
typo_map = {
    "KATA PENGENTAR": "KATA PENGANTAR",
    "LANDASASAN TEORI": "LANDASAN TEORI",
    "DEFINISI ENTERPRISE RESOURCEPLANNING (ERP)": "DEFINISI ENTERPRISE RESOURCE PLANNING (ERP)",
    "DEFINISI POIN OF SALE ( POS )": "DEFINISI POINT OF SALE (POS)",
    "METEDOLOGI": "METODOLOGI",
    "Studi Liberatur": "Studi Literatur",
    "analisisoperasional": "analisis operasional kedai",
    "EVALIASI DAN PERBAIKAN": "EVALUASI DAN PERBAIKAN",
    "Rencana Perbaikan & Penegmbangan Lanjutan": "Rencana Perbaikan & Pengembangan Lanjutan",
    "Class Diagram Sistem Informasi Promosi Penjualan": "Class Diagram Sistem Informasi Kedai TehYan",
    "Diagram Strycture Menu": "Diagram Structure Menu",
    "ferivikasi": "verifikasi",
    "Sequence diagram use case mengubah role / akun penggun:": "Sequence diagram use case mengubah role / akun pengguna:",
    "alur kerja, aktor, dan struktur \n": "alur kerja, aktor, dan struktur komponen sistem secara visual dan komprehensif.",
    "alur kerja, aktor, dan struktur": "alur kerja, aktor, dan struktur komponen sistem secara visual dan komprehensif.",
    "Fitur Self-Service Notification: Menambahkan notifikasi WhatsApp/SMS otomatis kepada pelanggan saat pesanan telah selesai dibuat oleh dapur.": "Integrasi Notifikasi WhatsApp Otomatis: Implementasi WhatsApp Gateway via Fonnte API untuk pengiriman E-Receipt instan serta pemberitahuan otomatis ke pelanggan saat sajian telah siap (READY).",
    "Otomatisasi Pembayaran QRIS Dinamis: Mengintegrasikan API Payment Gateway (seperti Midtrans/Xendit) agar pembayaran QRIS terverifikasi secara instan tanpa perlu konfirmasi manual dari kasir.": "Otomatisasi Pembayaran QRIS Dinamis: Integrasi API Payment Gateway Midtrans (QRIS Dinamis) dengan penanganan webhook instan serta kustomisasi layout cetak struk kasir (80mm & 58mm).",
}

for p in doc.paragraphs:
    for old_txt, new_txt in typo_map.items():
        if old_txt in p.text:
            p.text = p.text.replace(old_txt, new_txt)

# 2. INSERT TABEL 2.1 DAFTAR SIMBOL-SIMBOL UML IN BAB II
print("Inserting Tabel 2.1 Daftar Simbol-Simbol UML...")
p_target_t21 = None
for i, p in enumerate(doc.paragraphs):
    if "Tabel 2.1 Daftar Simbol" in p.text:
        # Find next paragraph that has text (Class Diagram)
        for j in range(i+1, i+10):
            if doc.paragraphs[j].text.strip().startswith("Class Diagram"):
                p_target_t21 = doc.paragraphs[j]
                break
        break

if p_target_t21:
    uml_symbols = [
        ("1", "Aktor (Actor)", "Orang lidi (Stickman)", "Menggambarkan peran pengguna (manusia atau sistem eksternal) yang berinteraksi langsung dengan use case sistem."),
        ("2", "Use Case", "Bentuk Elips Horizontal", "Menggambarkan fungsionalitas, kapabilitas, atau proses bisnis yang disediakan sistem bagi aktor."),
        ("3", "Association", "Garis Lurus Solid", "Menghubungkan interaksi antara Aktor dengan Use Case atau keterhubungan antarentitas."),
        ("4", "Include (<<include>>)", "Garis Putus dengan Panah Terbuka", "Menandakan bahwa sebuah use case sumber secara mutlak memerlukan fungsionalitas dari use case target."),
        ("5", "Extend (<<extend>>)", "Garis Putus dengan Panah Terbuka", "Menandakan bahwa sebuah use case dapat memperluas fungsionalitas use case lain dalam kondisi tertentu."),
        ("6", "Class / Entitas", "Kotak Persegi 3 Kompartemen", "Menggambarkan struktur kelas yang mencakup Nama Kelas, Atribut (variabel data), dan Operasi (method fungsional)."),
        ("7", "Generalization", "Garis Solid dengan Panah Segitiga Kosong", "Menunjukkan relasi pewarisan (inheritance) dari kelas induk (super-class) ke kelas turunan (sub-class)."),
        ("8", "Lifeline", "Garis Putus-Putus Vertikal", "Menggambarkan eksistensi dan keberadaan suatu objek dalam rentang waktu pada Sequence Diagram."),
        ("9", "Message Call", "Garis Panah Solid Horizontal", "Menggambarkan pengiriman pesan atau pemanggilan fungsi antarkomponen dalam urutan waktu."),
        ("10", "Initial State", "Lingkaran Solid Hitam", "Menandai titik awal dimulainya alur pada Statechart atau Activity Diagram."),
        ("11", "Final State", "Lingkaran Solid Hitam Berbingkai", "Menandai titik akhir selesainya suatu aktivitas atau siklus status pesanan."),
        ("12", "Decision Node", "Bentuk Belah Ketupat (Diamond)", "Menunjukkan titik percabangan logika kondisi keputusan (misal: kondisi Ya / Tidak)."),
    ]
    
    t_uml = doc.add_table(rows=len(uml_symbols)+1, cols=4)
    t_uml.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_uml.autofit = False
    
    col_widths = [Inches(0.5), Inches(1.8), Inches(1.8), Inches(2.7)]
    headers = ["No", "Nama Simbol", "Bentuk / Notasi", "Fungsi & Keterangan"]
    
    for c_idx, h in enumerate(headers):
        cell = t_uml.cell(0, c_idx)
        cell.width = col_widths[c_idx]
        set_cell_border(cell, top=border_gray, bottom=border_gray, left=border_gray, right=border_gray)
        set_cell_shading(cell, "E0E0E0")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)
        r.font.bold = True
        
    for r_idx, (no, name, form, desc) in enumerate(uml_symbols, start=1):
        row_data = [no, name, form, desc]
        for c_idx, val in enumerate(row_data):
            cell = t_uml.cell(r_idx, c_idx)
            cell.width = col_widths[c_idx]
            set_cell_border(cell, top=border_gray, bottom=border_gray, left=border_gray, right=border_gray)
            p = cell.paragraphs[0]
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            if c_idx == 1:
                r.font.bold = True
                
    p_target_t21._element.addprevious(t_uml._element)
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(6)
    p_target_t21._element.addprevious(p_sp._element)

# 3. LOCATE AND REPLACE BAB III SECTION 3.4
print("Replacing Section 3.4 in Bab III...")
idx_model_start = None
idx_analisis_start = None

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if txt == "MODEL USE CASE BUSINESS" or txt.endswith("MODEL USE CASE BUSINESS"):
        if idx_model_start is None:
            idx_model_start = i
    if txt.startswith("ANALISIS USE CASE") or txt.endswith("ANALISIS USE CASE"):
        if idx_analisis_start is None:
            idx_analisis_start = i

print(f"Found Section 3.4 bounds: start={idx_model_start}, end={idx_analisis_start}")

p_anchor = doc.paragraphs[idx_analisis_start]

# Delete old paragraphs immediately before inserting new ones
print(f"Removing old placeholder paragraphs from index {idx_model_start} to {idx_analisis_start - 1}...")
old_elements = [doc.paragraphs[k]._element for k in range(idx_model_start, idx_analisis_start)]
for elem in old_elements:
    elem.getparent().remove(elem)
print(f"Removed {len(old_elements)} old placeholder paragraphs.")

# Helper to insert elements before p_anchor
def insert_p(text, bold=False, size=11, space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.bold = bold
    p_anchor._element.addprevious(p._element)
    return p

def insert_bullet(prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r_pre = p.add_run(prefix)
    r_pre.font.name = 'Times New Roman'
    r_pre.font.size = Pt(11)
    r_pre.font.bold = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    p_anchor._element.addprevious(p._element)
    return p

def insert_image(img_filename, caption_text, width=Inches(4.8)):
    img_path = os.path.join(act_img_dir, img_filename)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.add_run().add_picture(img_path, width=width)
        p_anchor._element.addprevious(p_img._element)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run(caption_text)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.italic = True
        p_anchor._element.addprevious(p_cap._element)

def insert_scenario_table(uc_name, actor, pre, post, steps_normal, steps_alt="Tidak ada skenario alternatif."):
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
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        
        set_cell_border(c0, top=border_gray, bottom=border_gray, left=border_gray, right=border_gray)
        set_cell_border(c1, top=border_gray, bottom=border_gray, left=border_gray, right=border_gray)
        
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
        
    p_anchor._element.addprevious(table._element)
    
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(4)
    p_anchor._element.addprevious(p_sp._element)

# Write out the complete 3.4 section before p_anchor
insert_p("3.4 MODEL USE CASE BUSINESS", bold=True, size=12, space_before=14, space_after=4)
insert_p("Model Use Case Business digunakan untuk mendefinisikan batas fungsionalitas sistem baru serta memodelkan interaksi komprehensif antara pengguna luar (aktor) dengan Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan.")

insert_p("3.4.1 Definisi Aktor Use Case", bold=True, size=11, space_before=8, space_after=2)
insert_p("Aktor yang berinteraksi dengan sistem terdiri dari 3 pihak utama:")
insert_bullet("1. Administrator (Pemilik): ", "Pemilik kedai yang memiliki hak akses penuh untuk mengelola master data produk makanan/minuman, kategori menu, varian/modifier, registrasi meja dan cetak stiker QR Code, kustomisasi struk kasir (80mm/58mm), integrasi WhatsApp Gateway Fonnte, manajemen akun staf, serta mengevaluasi laporan omzet harian.")
insert_bullet("2. Kasir (Staf Operasional): ", "Staf kasir kedai yang bertugas memproses antrean pesanan masuk, memvalidasi transaksi pembayaran tunai/nontunai, mencetak struk belanja thermal, memperbarui progres racikan pesanan di dapur (preparing -> ready -> served), dan memanggil pesanan pelanggan.")
insert_bullet("3. Pelanggan (Customer): ", "Konsumen kedai yang melakukan pemesanan secara mandiri di meja makan melalui pemindaian stiker QR Code menggunakan kamera ponsel tanpa memerlukan registrasi akun (frictionless self-ordering).")

insert_p("3.4.2 Deskripsi Use Case", bold=True, size=11, space_before=8, space_after=2)
insert_p("Sistem mencakup 13 Use Case inti yang dikelompokkan berdasarkan hak akses pengguna:")
insert_bullet("1. Login Sistem: ", "Memverifikasi identitas pengguna (Admin dan Kasir) menggunakan Firebase Authentication.")
insert_bullet("2. Menambah Menu / Produk: ", "Menambah produk sajian minuman atau makanan baru ke dalam katalog sistem.")
insert_bullet("3. Mengubah Menu / Produk: ", "Mengubah harga dasar, nama produk, status ketersediaan stok, deskripsi, atau foto sajian.")
insert_bullet("4. Menghapus Menu / Produk: ", "Menghapus sajian yang sudah tidak dijual dari katalog menu kedai.")
insert_bullet("5. Menambah Kategori & Modifier: ", "Mengelompokkan menu dan menambahkan opsi kustomisasi varian (Dingin/Panas, level manis, topping).")
insert_bullet("6. Mengubah Kategori & Modifier: ", "Menyunting nama kategori menu atau konfigurasi opsi modifier varian.")
insert_bullet("7. Mengelola Meja & Cetak QR Code: ", "Mendaftarkan nomor meja makan dan men-generate gambar kode QR unik untuk stiker meja.")
insert_bullet("8. Pengaturan Struk Kasir & Ukuran Kertas Thermal: ", "Mengatur ukuran kertas thermal (80mm vs 58mm), identitas kedai, dan toggle elemen struk.")
insert_bullet("9. Pengaturan WhatsApp Gateway Fonnte: ", "Menghubungkan nomor WhatsApp resmi kedai via Fonnte API untuk pengiriman E-Receipt dan notifikasi pesanan otomatis.")
insert_bullet("10. Menambah Akun Pengguna / Staf: ", "Mendaftarkan akun kasir atau administrator baru ke Firebase Auth dan basis data TiDB.")
insert_bullet("11. Menghapus Akun Pengguna / Staf: ", "Menghapus atau mencabut akses akun staf dari sistem.")
insert_bullet("12. Pemesanan Mandiri & Catatan Khusus Pelanggan (QR-Web): ", "Pelanggan memilih sajian, memasukkan nama pemesan, catatan khusus, dan mengirimkan pesanan via QR Web.")
insert_bullet("13. Pembayaran via QRIS & Tunai di Kasir: ", "Pelanggan membayar tagihan secara nontunai menggunakan QRIS dinamis Midtrans atau pembayaran tunai di kasir.")

insert_p("3.4.3 Use Case Sistem Informasi POS dan Self-Ordering QR Kedai TehYan", bold=True, size=11, space_before=8, space_after=2)
insert_p("Diagram Use Case di bawah ini menggambarkan pemetaan menyeluruh antara Aktor (Administrator, Kasir, dan Pelanggan) dengan seluruh Use Case fungsional pada Sistem Informasi Kedai TehYan:")
insert_image("Use_Case_Diagram_Bab3.jpg", "Gambar 3.1 Use Case Diagram Sistem Informasi Kedai TehYan", width=Inches(5.8))

insert_p("3.4.4 Skenario Use Case dan Activity Diagram", bold=True, size=11, space_before=10, space_after=4)
insert_p("Berikut adalah rincian skenario operasional dan activity diagram untuk setiap use case pada Sistem Informasi Point of Sale (POS) dan Self-Ordering QR Kedai TehYan:")

# 1. Login
insert_p("3.4.4.1 Skenario Use Case Login", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Login Sistem", "Admin & Kasir",
    "Pengguna berada di antarmuka Login POS dan belum terautentikasi.",
    "Pengguna berhasil masuk ke antarmuka Dashboard POS sesuai hak wewenang perannya.",
    "1. Pengguna memasukkan alamat email dan kata sandi.\n2. Pengguna menekan tombol 'Masuk'.\n3. Sistem mengirimkan kredensial autentikasi ke Firebase Auth.\n4. Sistem memverifikasi token dan mengambil data profil staf dari database TiDB.\n5. Sistem mengarahkan pengguna ke halaman Dashboard Kasir/Admin.",
    "Jika email atau kata sandi tidak cocok, sistem menampilkan pesan error dan pengguna tetap di halaman login."
)
insert_p("3.4.4.2 Activity Diagram Use Case Login", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Login.jpg", "Gambar 3.2 Activity Diagram Use Case Login", width=Inches(4.5))

# 2. Menambah Menu
insert_p("3.4.4.3 Skenario Use Case Menambah Menu / Produk", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Menambah Menu / Produk", "Admin",
    "Admin telah login dan membuka tab menu Manajemen Produk.",
    "Produk sajian baru tersimpan di database dan langsung tampil pada katalog kasir dan pelanggan.",
    "1. Admin menekan tombol '+ Tambah Produk'.\n2. Admin mengisi form formulir (Nama Produk, Harga Dasar, Kategori, Foto Produk, dan Jumlah Stok).\n3. Admin menekan tombol 'Simpan'.\n4. Sistem memvalidasi kelengkapan data masukan.\n5. Backend menyimpan data produk baru ke basis data TiDB.\n6. Sistem menampilkan notifikasi sukses dan tabel katalog produk me-refresh otomatis.",
    "Jika kolom wajib kosong, sistem memunculkan indikator peringatan dan penyimpanan ditangguhkan."
)
insert_p("3.4.4.4 Activity Diagram Use Case Menambah Menu / Produk", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Tambah_Menu.jpg", "Gambar 3.3 Activity Diagram Use Case Menambah Menu / Produk", width=Inches(4.5))

# 3. Mengubah Menu
insert_p("3.4.4.5 Skenario Use Case Mengubah Menu / Produk", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Mengubah Menu / Produk", "Admin",
    "Admin memilih salah satu sajian produk pada tabel daftar menu.",
    "Perubahan data sajian berhasil diperbarui di basis data TiDB.",
    "1. Admin menekan tombol 'Edit' pada baris produk terpilih.\n2. Admin memperbarui informasi produk (misal: penyesuaian harga atau ketersediaan stok).\n3. Admin menekan tombol 'Simpan Perubahan'.\n4. Backend memperbarui data rekaman di database TiDB.\n5. Sistem menampilkan pesan sukses dan daftar menu memuat data terbaru.",
    "Admin dapat menekan tombol 'Batal' untuk membatalkan proses penyuntingan produk."
)
insert_p("3.4.4.6 Activity Diagram Use Case Mengubah Menu / Produk", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Mengubah_Menu.jpg", "Gambar 3.4 Activity Diagram Use Case Mengubah Menu / Produk", width=Inches(4.5))

# 4. Menghapus Menu
insert_p("3.4.4.7 Skenario Use Case Menghapus Menu / Produk", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Menghapus Menu / Produk", "Admin",
    "Admin memilih produk sajian yang ingin dihapus dari katalog.",
    "Produk sajian terhapus permanen dari basis data TiDB.",
    "1. Admin menekan tombol 'Hapus' pada produk yang ditargetkan.\n2. Sistem memunculkan jendela dialog konfirmasi penghapusan.\n3. Admin menyetujui konfirmasi penghapusan.\n4. Backend menghapus data produk dari basis data TiDB.\n5. Sistem memperbarui antarmuka katalog menu.",
    "Jika Admin menekan 'Batal' pada kotak konfirmasi, produk tidak dihapus."
)
insert_p("3.4.4.8 Activity Diagram Use Case Menghapus Menu / Produk", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Menghapus_Menu.jpg", "Gambar 3.5 Activity Diagram Use Case Menghapus Menu / Produk", width=Inches(4.5))

# 5. Menambah Kategori & Modifier
insert_p("3.4.4.9 Skenario Use Case Menambah Kategori & Modifier", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Menambah Kategori & Modifier", "Admin",
    "Admin berada di panel pengaturan Kategori atau Modifier Varian.",
    "Kategori menu atau grup opsi varian (suhu/topping) tersimpan dan aktif.",
    "1. Admin membuka panel Kategori atau Modifier Editor.\n2. Admin menginput nama grup varian (misal: PILIHAN SUHU) dan opsi varian (Panas / Dingin).\n3. Admin menentukan biaya tambahan (jika ada).\n4. Admin menekan tombol 'Simpan'.\n5. Sistem menyimpan ke database dan opsi varian siap dipilih pelanggan di QR Web.",
    "Tidak ada skenario alternatif."
)
insert_p("3.4.4.10 Activity Diagram Use Case Menambah Kategori & Modifier", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Kelola_Kategori_Modifier.jpg", "Gambar 3.6 Activity Diagram Use Case Menambah Kategori & Modifier", width=Inches(4.5))

# 6. Mengubah Kategori & Modifier
insert_p("3.4.4.11 Skenario Use Case Mengubah Kategori & Modifier", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Mengubah Kategori & Modifier", "Admin",
    "Admin memilih kategori menu atau grup varian yang ingin disesuaikan.",
    "Perubahan nama kategori atau opsi varian tersimpan di basis data.",
    "1. Admin memilih kategori atau modifier pada daftar master data.\n2. Admin mengedit nama kategori atau mengubah harga opsi varian.\n3. Admin menekan tombol 'Simpan'.\n4. Backend memperbarui data di database TiDB.\n5. Sistem menampilkan notifikasi sukses pembaruan kategori/modifier.",
    "Admin dapat membatalkan perubahan sebelum menekan tombol simpan."
)
insert_p("3.4.4.12 Activity Diagram Use Case Mengubah Kategori & Modifier", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Kelola_Kategori_Modifier.jpg", "Gambar 3.7 Activity Diagram Use Case Mengubah Kategori & Modifier", width=Inches(4.5))

# 7. Mengelola Meja & QR Code
insert_p("3.4.4.13 Skenario Use Case Mengelola Meja & Cetak QR Code", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Mengelola Meja & Cetak QR Code", "Admin",
    "Admin berada pada menu Manajemen Meja di dashboard POS.",
    "Meja baru terdaftar dan stiker QR Code unik siap diunduh/dicetak.",
    "1. Admin memasukkan nomor meja makan baru (misal: Meja 02).\n2. Admin menekan tombol 'Simpan Meja'.\n3. Backend mencatat nomor meja dan men-generate URL unik pemesanan mandiri.\n4. Sistem mengonversi URL menjadi citra gambar QR Code beresolusi tinggi.\n5. Admin mencetak atau mengunduh stiker QR Code meja untuk ditempel di meja fisik.",
    "Jika nomor meja yang dimasukkan sudah terdaftar, sistem menampilkan pesan duplikasi meja."
)
insert_p("3.4.4.14 Activity Diagram Use Case Mengelola Meja & Cetak QR Code", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Kelola_Meja_QR.jpg", "Gambar 3.8 Activity Diagram Use Case Mengelola Meja & Cetak QR Code", width=Inches(4.5))

# 8. Pengaturan Struk Kasir & Ukuran Kertas Thermal
insert_p("3.4.4.15 Skenario Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Pengaturan Struk Kasir", "Admin",
    "Admin berada di menu pengaturan 'Struk' pada dashboard POS.",
    "Konfigurasi layout struk dan ukuran kertas thermal tersimpan secara persisten.",
    "1. Admin memilih ukuran kertas printer thermal (80mm Desktop POS vs 58mm Mini Bluetooth).\n2. Admin menyesuaikan identitas kedai (nama kedai, slogan, alamat, dan nomor kontak).\n3. Admin mengatur toggle elemen struk (nama pemesan, nomor meja, kasir, rincian varian, catatan item).\n4. Admin mengedit pesan footer ucapan terima kasih.\n5. Admin melihat live preview struk yang langsung menyesuaikan di layar.\n6. Admin menekan tombol 'Simpan Pengaturan' atau 'Test Cetak' untuk uji printer fisik.",
    "Admin dapat menekan tombol 'Reset Default' untuk mengembalikan format struk standar kedai."
)
insert_p("3.4.4.16 Activity Diagram Use Case Pengaturan Struk Kasir & Ukuran Kertas Thermal", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Pembayaran_Tunai_Struk.jpg", "Gambar 3.9 Activity Diagram Use Case Pengaturan Struk Kasir", width=Inches(4.5))

# 9. Pengaturan WhatsApp Gateway Fonnte
insert_p("3.4.4.17 Skenario Use Case Pengaturan WhatsApp Gateway Fonnte", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Pengaturan WhatsApp Gateway", "Admin",
    "Admin berada di menu pengaturan 'WhatsApp' pada dashboard POS.",
    "Token Fonnte tersimpan dan bot WhatsApp kedai terhubung aktif.",
    "1. Admin memasukkan API Token yang didapatkan dari dashboard Fonnte (md.fonnte.com).\n2. Admin menekan tombol 'Simpan & Hubungkan Token'.\n3. Backend memverifikasi token ke server Fonnte API.\n4. Sistem menampilkan status 'Terhubung ke WhatsApp Kedai', nomor telepon aktif, dan sisa kuota pesan.\n5. Admin memasukkan nomor ponsel di form uji coba dan mengklik 'Kirim Pesan Uji Coba'.\n6. Pesan notifikasi percobaan langsung masuk ke ponsel WhatsApp Admin.",
    "Jika token tidak valid, sistem menampilkan notifikasi kesalahan token."
)
insert_p("3.4.4.18 Activity Diagram Use Case Pengaturan WhatsApp Gateway Fonnte", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Update_Status_Pesanan.jpg", "Gambar 3.10 Activity Diagram Use Case Pengaturan WhatsApp Gateway", width=Inches(4.5))

# 10. Menambah User
insert_p("3.4.4.19 Skenario Use Case Menambah Akun Pengguna / Staf", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Menambah Akun Staf", "Admin",
    "Admin berada pada menu Manajemen Akun di dashboard POS.",
    "Akun kasir/admin baru aktif di Firebase Authentication dan basis data TiDB.",
    "1. Admin menekan tombol '+ Tambah Akun'.\n2. Admin memasukkan nama lengkap, alamat email, kata sandi, serta memilih role wewenang (CASHIER atau ADMIN).\n3. Admin menekan tombol 'Simpan'.\n4. Backend mendaftarkan user ke Firebase Authentication Admin SDK.\n5. Backend menyimpan ID profil dan role pengguna ke basis data TiDB.\n6. Sistem memunculkan notifikasi sukses dan daftar staf me-refresh.",
    "Jika alamat email sudah terdaftar sebelumnya, sistem menampilkan pesan error duplikasi email."
)
insert_p("3.4.4.20 Activity Diagram Use Case Menambah Akun Pengguna / Staf", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Tambah_User.jpg", "Gambar 3.11 Activity Diagram Use Case Menambah Akun Pengguna", width=Inches(4.5))

# 11. Menghapus User
insert_p("3.4.4.21 Skenario Use Case Menghapus Akun Pengguna / Staf", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Menghapus Akun Staf", "Admin",
    "Admin memilih akun staf yang ingin dinonaktifkan dari sistem.",
    "Akun pengguna terhapus dari Firebase Auth dan basis data TiDB.",
    "1. Admin menekan tombol 'Hapus' pada baris akun staf terpilih.\n2. Sistem menampilkan kotak dialog konfirmasi penghapusan akun.\n3. Admin menyetujui konfirmasi hapus.\n4. Backend menghapus pengguna dari Firebase Auth dan tabel users di TiDB.\n5. Sistem memunculkan notifikasi sukses dan baris akun terhapus dari daftar tabel.",
    "Jika Admin menekan 'Batal' pada kotak konfirmasi, penghapusan dibatalkan."
)
insert_p("3.4.4.22 Activity Diagram Use Case Menghapus Akun Pengguna / Staf", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Hapus_User.jpg", "Gambar 3.12 Activity Diagram Use Case Menghapus Akun Pengguna", width=Inches(4.5))

# 12. Pemesanan Mandiri & Catatan Khusus
insert_p("3.4.4.23 Skenario Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan via QR Web", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Pemesanan Mandiri & Catatan", "Pelanggan",
    "Pelanggan memindai stiker QR Code yang terpasang di meja makan.",
    "Pesanan masuk ke kasir, status meja menjadi OCCUPIED, dan nomor WhatsApp tersimpan.",
    "1. Pelanggan memindai QR Code di meja makan menggunakan kamera ponsel.\n2. Browser ponsel membuka katalog menu digital interaktif sesuai nomor meja terkait.\n3. Pelanggan memilih sajian menu dan menentukan opsi varian (Dingin/Panas) pada modal.\n4. Pelanggan membuka keranjang belanja.\n5. Pelanggan mengisi formulir Catatan Khusus (misal: 'gula dipisah'), Nama Pemesan (misal: 'Kak Dimas'), dan Nomor WhatsApp.\n6. Pelanggan memilih metode pembayaran (Bayar via QRIS atau Bayar di Kasir) dan menekan tombol konfirmasi.\n7. Sistem mencatat pesanan ke database, mengubah status meja jadi OCCUPIED, dan mengirim notifikasi pesanan ke layar kasir.",
    "Pelanggan dapat menambah/mengurangi jumlah porsi (+/-) atau menghapus item dari keranjang sebelum mengirimkan pesanan."
)
insert_p("3.4.4.24 Activity Diagram Use Case Pemesanan Mandiri & Catatan Khusus Pelanggan", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Pemesanan_Mandiri_QR.jpg", "Gambar 3.13 Activity Diagram Use Case Pemesanan Mandiri", width=Inches(4.5))

# 13. Pembayaran via QRIS & Tunai
insert_p("3.4.4.25 Skenario Use Case Pembayaran via QRIS & Tunai di Kasir", bold=True, size=11, space_before=6, space_after=2)
insert_scenario_table(
    "Pembayaran via QRIS & Tunai", "Pelanggan & Kasir",
    "Pelanggan berada pada tahap pembayaran tagihan pesanan.",
    "Pembayaran terverifikasi lunas, struk E-Receipt terkirim via WhatsApp, dan kasir dapat mencetak struk fisik.",
    "Jalur A - Pembayaran QRIS Dinamis:\n1. Pelanggan memilih 'Bayar via QRIS' pada keranjang belanja.\n2. Sistem men-generate transaksi QRIS dinamis melalui Midtrans Gateway.\n3. Layar ponsel menampilkan kode QRIS resmi.\n4. Pelanggan memindai QRIS menggunakan aplikasi e-wallet (GoPay, OVO, Dana) atau M-Banking.\n5. Midtrans menerima dana dan mengirim webhook callback settlement ke backend.\n6. Backend otomatis mengubah status pembayaran menjadi SUCCESS dan pesanan menjadi PAID.\n7. Sistem secara otomatis mengirimkan pesan E-Receipt lengkap ke nomor WhatsApp pelanggan.\n\nJalur B - Pembayaran Tunai di Kasir:\n1. Pelanggan memilih 'Bayar di Kasir' dan menuju meja kasir.\n2. Kasir membuka pesanan pelanggan pada layar CashierView.\n3. Kasir memasukkan nominal uang fisik yang diserahkan pelanggan.\n4. Sistem menghitung nominal kembalian secara otomatis.\n5. Kasir menekan tombol 'Selesai Bayar'.\n6. Sistem mencatat status pesanan menjadi PAID, mencetak struk belanja thermal, dan bot WhatsApp otomatis mengirimkan E-Receipt digital ke pelanggan.",
    "Jika pembayaran QRIS kedaluwarsa, pelanggan dapat meminta kasir memproses pembayaran tunai manual di meja kasir."
)
insert_p("3.4.4.26 Activity Diagram Use Case Pembayaran via QRIS & Tunai di Kasir", bold=True, size=11, space_before=6, space_after=2)
insert_image("Act_Pembayaran_QRIS.jpg", "Gambar 3.14 Activity Diagram Use Case Pembayaran via QRIS Dinamis", width=Inches(4.5))

# 4. POLISH BAB V (KESIMPULAN DAN SARAN)
print("Polishing Bab V Kesimpulan dan Saran...")
for p in doc.paragraphs:
    if "Digitalisasi Pembayaran yang Aman dan Cepat:" in p.text:
        p.text = "Digitalisasi Pembayaran, Struk Thermal & Otomasi WhatsApp: Integrasi pembayaran digital QRIS dinamis Midtrans, kustomisasi format struk printer thermal (80mm & 58mm), serta otomasi pengiriman E-Receipt dan panggilan antrean READY via WhatsApp Gateway Fonnte berhasil menciptakan alur layanan modern, paperless, dan transparan."
    if "Pengembangan Fitur Self-Service Notification: Menambahkan integrasi notifikasi pesan otomatis" in p.text:
        p.text = "Pengembangan Sistem Multi-Outlet & Mode Offline (PWA): Mengembangkan kapabilitas sinkronisasi lokal (offline-first Progressive Web App) serta arsitektur multi-cabang untuk mendukung ekspansi dan pembukaan cabang baru Kedai TehYan di masa mendatang."
    if "Penyempurnaan Otomatisasi Verifikasi Pembayaran:" in p.text:
        p.text = "Ekspansi Saluran Pembayaran Digital: Memperluas opsi pembayaran nontunai dengan integrasi deep-linking dompet digital (GoPay, OVO, ShopeePay) serta integrasi mesin EDC perbankan untuk transaksi kartu debit/kredit."

# Save updated docx
doc.save(output_doc_path)
print(f"Document saved to {output_doc_path}")

# Copy to artifact path
import shutil
shutil.copyfile(output_doc_path, artifact_doc_path)
print(f"Document copied to artifact: {artifact_doc_path}")
