from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

def add_heading(text, level=1):
    h = doc.add_heading(text, level)
    h.style.font.name = 'Times New Roman'
    if level == 1:
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('KELOMPOK 5 :').bold = True
doc.add_paragraph('1. Arief Kelana : 202433500362')
doc.add_paragraph('2. Muhammad Rifqi Arahman : 202433500367')
doc.add_paragraph('3. Amanda Salsabila : 202433500372')
doc.add_paragraph('4. Nela Kartika Candra : 202433500377')
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run('PROGRAM STUDI SISTEM INFORMASI\nFAKULTAS TEKNIK DAN ILMU KOMPUTER\nUNIVERSITAS INDRAPRASTA PGRI\n2026').bold = True

doc.add_page_break()

add_heading('BAB I\nPENDAHULUAN', 1)
add_heading('1.1 LATAR BELAKANG', 2)
doc.add_paragraph('Pada saat ini, teknologi dan informasi merupakan salah satu media yang sangat dibutuhkan dalam segala bidang kehidupan, terutama yang berhubungan dengan media berbasis website dan e-bisnis. Kedai TehYan Depok merupakan salah satu Usaha Mikro, Kecil, dan Menengah (UMKM) yang bergerak di bidang kuliner (Food & Beverage) yang menawarkan berbagai pilihan makanan dan minuman dengan target pasar utama mahasiswa/anak perkuliahan. Dengan tingkat persaingan bisnis kuliner yang sangat tinggi, pemanfaatan layanan berbasis website menjadi peluang besar untuk memperluas jangkauan promosi dan meningkatkan produktivitas serta pelayanan.')
doc.add_paragraph('Seiring perkembangan ilmu pengetahuan dan teknologi, kebutuhan akan sistem informasi yang terintegrasi menjadi sangat krusial. Pihak akademis melalui mata kuliah Rekayasa E-Bisnis menjalin kerja sama dengan Kedai TehYan Depok untuk membantu digitalisasi proses bisnis. Tidak hanya layanan promosi dan pemesanan online (E-Commerce) bagi pelanggan, operasional Kedai TehYan Depok juga memerlukan peningkatan efisiensi pada pencatatan stok bahan baku, rekapitulasi penjualan kasir, dan pembuatan laporan harian. Oleh karena itu, dibangunlah sistem informasi berbasis web yang mengintegrasikan fungsi E-Commerce dengan Enterprise Resource Planning (ERP) untuk mengotomatisasi pemotongan stok bahan baku serta menyajikan laporan keuangan secara real-time.')
doc.add_paragraph('Website dapat dijadikan sebagai media bisnis yang efektif dan efisien sehingga memudahkan pengguna untuk mendapatkan informasi menu, melakukan pemesanan, serta membantu pihak manajemen kedai dalam mengelola operasional usaha secara terstruktur.')

add_heading('1.2 RUMUSAN MASALAH', 2)
doc.add_paragraph('Dari proses bisnis dan operasional Kedai TehYan Depok selama ini, pencatatan transaksi dan pengelolaan stok bahan baku masih dilakukan secara manual. Hal ini menjadi salah satu faktor yang menyebabkan operasional kurang efisien dan jangkauan pemasaran belum maksimal. Dari latar belakang tersebut, maka rumusan masalahnya adalah:')
doc.add_paragraph('1. Belum adanya sistem informasi berbasis web untuk media promosi dan pemesanan produk Kedai TehYan Depok secara online.', style='List Number')
doc.add_paragraph('2. Pencatatan transaksi kasir, pembaruan stok bahan baku, dan pembuatan laporan keuangan harian masih bersifat manual sehingga memakan waktu lama.', style='List Number')
doc.add_paragraph('3. Kurangnya jangkauan pemasaran digital untuk menjangkau target pasar utama (mahasiswa) secara lebih luas.', style='List Number')

add_heading('1.3 TUJUAN PENELITIAN', 2)
doc.add_paragraph('Tujuan dari pembuatan website dan sistem terintegrasi dalam penelitian ini adalah:')
doc.add_paragraph('1. Memudahkan Pemilik (Owner) Kedai TehYan Depok dalam mengelola bisnis dan memantau laporan operasional/keuangan secara real-time.', style='List Number')
doc.add_paragraph('2. Memberikan kemudahan bagi pelanggan/pembeli dalam mendapatkan informasi produk, katalog menu, harga, dan melakukan pemesanan online.', style='List Number')
doc.add_paragraph('3. Mengotomatisasi proses pemotongan stok bahan baku setiap kali terjadi transaksi penjualan (sistem ERP).', style='List Number')
doc.add_paragraph('4. Mengintegrasikan aliran pesanan dari kasir ke bagian dapur secara langsung.', style='List Number')

add_heading('1.4 BATASAN MASALAH', 2)
doc.add_paragraph('Mengingat luasnya bidang yang dihadapi, maka batasan masalah dalam penyusunan laporan ini meliputi:')
doc.add_paragraph('1. Sistem aplikasi website dikhususkan untuk menampilkan katalog produk (makanan dan minuman), fasilitas pemesanan online, serta modul operasional internal (POS/Kasir, Dapur, Inventory/ERP, dan Laporan).', style='List Number')
doc.add_paragraph('2. Pembaruan data produk, harga, dan stok bahan baku hanya dapat dilakukan oleh Admin/Owner.', style='List Number')
doc.add_paragraph('3. Pengolahan sistem disesuaikan dengan kebutuhan Kedai TehYan Depok dalam menyajikan informasi menu seperti Nastel Barendo Kare, Mie Emak Siti, Teh Yan, dan Paket Nongkrong.', style='List Number')
doc.add_paragraph('4. Metode pembayaran digital diintegrasikan menggunakan mekanisme QRIS.', style='List Number')
doc.add_paragraph('5. Proses pendampingan dan pelatihan penggunaan sistem dilakukan oleh tim penyusun kepada pihak kedai (Owner, Kasir, Dapur) hingga dapat dioperasikan secara mandiri.', style='List Number')

add_heading('1.5 METODOLOGI', 2)
p = doc.add_paragraph(style='List Number')
p.add_run('Studi Lapangan: ').bold = True
p.add_run('Teknik pengumpulan data dilakukan dengan mengevaluasi keadaan yang terjadi langsung di lokasi UMKM melalui wawancara (tanya jawab langsung dengan Pemilik) dan observasi (pengumpulan data operasional).')
p = doc.add_paragraph(style='List Number')
p.add_run('Studi Literatur: ').bold = True
p.add_run('Pengumpulan data yang bersumber dari buku, jurnal, serta dokumen teknis mengenai pengembangan website, konsep E-Business, dan sistem ERP sebagai bahan penunjang.')

add_heading('1.6 WAKTU DAN TEMPAT PENELITIAN', 2)
doc.add_paragraph('Kegiatan perancangan dan pembangunan sistem ini dilaksanakan di Kedai TehYan Depok dengan rincian alur pelaksanaan sebagai berikut :')
doc.add_paragraph('• Minggu 1 – 2 : Pendataan kebutuhan sistem, wawancara dengan owner, dan analisis operasional kedai.', style='List Bullet')
doc.add_paragraph('• Minggu 3 – 4 : Merancang arsitektur database (ERD), alur sistem (UML/BPMN), serta desain antarmuka (UI/UX).', style='List Bullet')
doc.add_paragraph('• Minggu 5 – 7 : Pembangunan sistem (coding front-end, back-end, integrasi E-Commerce dan modul ERP).', style='List Bullet')
doc.add_paragraph('• Minggu 8 - 9 : Pengujian sistem (User Acceptance Testing / UAT) bersama Owner, Kasir, dan Bagian Dapur, serta perbaikan bug.', style='List Bullet')
doc.add_paragraph('• Minggu 10 : Pelatihan penggunaan sistem kepada staf, implementasi penuh, serta penyusunan laporan.', style='List Bullet')

add_heading('1.7 SISTEMATIKA PENULISAN', 2)
doc.add_paragraph('• BAB I PENDAHULUAN : Menjelaskan latar belakang masalah, rumusan masalah, tujuan, batasan, metodologi, waktu dan tempat penelitian.', style='List Bullet')
doc.add_paragraph('• BAB II LANDASAN TEORI : Membahas tentang teori-teori yang digunakan untuk membangun aplikasi.', style='List Bullet')
doc.add_paragraph('• BAB III ANALISIS SISTEM : Membahas tentang analisis sistem aplikasi yang dibuat berdasarkan identifikasi masalah dari sistem lama.', style='List Bullet')
doc.add_paragraph('• BAB IV PERANCANGAN : Membahas arsitektur, pemecahan masalah kebutuhan aplikasi, dan rancangan program.', style='List Bullet')
doc.add_paragraph('• BAB V PENUTUP : Menguraikan tentang kesimpulan keseluruhan dan saran-saran.', style='List Bullet')

doc.add_page_break()

add_heading('BAB II\nLANDASAN TEORI', 1)
doc.add_paragraph('Terdapat dua kelompok pendekatan di dalam mendefinisikan sistem, yaitu yang menekankan pada prosedurnya dan yang menekankan pada komponennya. Definisi yang diangkat dalam proyek ini adalah sistem sebagai kumpulan elemen-elemen yang berinteraksi untuk mencapai suatu tujuan tertentu.')
doc.add_paragraph('Enterprise Resource Planning (ERP) adalah sistem informasi terintegrasi yang digunakan oleh UMKM untuk mengelola dan mengotomatiskan berbagai proses bisnis inti, seperti pengelolaan persediaan stok, penjualan, dan operasional internal secara real-time.')
doc.add_paragraph('Website adalah sekumpulan halaman web terhubung yang berisi informasi teks, gambar, audio, maupun video, yang disimpan di dalam web server dan dapat diakses melalui internet menggunakan protokol HTTP/HTTPS.')
doc.add_paragraph('Point of Sale (POS) adalah sistem kasir berbasis perangkat lunak yang digunakan untuk mencatat transaksi penjualan dan langsung terhubung ke modul ERP untuk pembaruan stok otomatis.')
doc.add_paragraph('Analisis SWOT digunakan untuk mengevaluasi Kekuatan (Strengths), Kelemahan (Weaknesses), Peluang (Opportunities), dan Ancaman (Threats) dalam pengembangan usaha Kedai TehYan.')

doc.add_page_break()

add_heading('BAB III\nANALISIS SISTEM', 1)

add_heading('3.1 IDENTIFIKASI MASALAH', 2)
doc.add_paragraph('Berdasarkan hasil wawancara dengan Pemilik Kedai TehYan Depok serta observasi langsung, diidentifikasi beberapa kendala utama pada sistem berjalan (konvensional):')
doc.add_paragraph('1. Penumpukan Antrean di Meja Kasir (Bottleneck Operasional): Pelanggan harus berdiri mengantre di kasir hanya untuk memilih menu dan memesan.', style='List Number')
doc.add_paragraph('2. Pencatatan Stok Bahan Baku Manual: Pencatatan stok utama (teh, mi, telur, dll) dilakukan di buku catatan. Sering terjadi ketidaksesuaian antara fisik dan catatan.', style='List Number')
doc.add_paragraph('3. Alur Pesanan Rawan Kesalahan (Human Error): Pesanan diteruskan ke dapur menggunakan kertas nota. Risiko nota hilang tinggi.', style='List Number')
doc.add_paragraph('4. Keterlambatan Laporan Keuangan: Rekapitulasi omzet dihitung manual di akhir jam operasional.', style='List Number')

add_heading('3.2 FUNGSI UTAMA SISTEM BARU', 2)
doc.add_paragraph('Sistem baru yang dibangun dirancang untuk menyelesaikan masalah di atas dengan fitur:')
doc.add_paragraph('1. Digital Catalogue & QR Order: Pelanggan cukup memindai QR Code di meja makan untuk membuka menu dan memesan tanpa perlu antre.', style='List Number')
doc.add_paragraph('2. Sistem POS & ERP Terintegrasi: Mencakup pemrosesan kasir, layar dapur (KDS), inventarisasi pemotongan bahan baku, dan dasbor laporan seketika.', style='List Number')

add_heading('3.3 ANALISIS PROSES BISNIS (ALUR SISTEM)', 2)
doc.add_paragraph('Alur proses bisnis sistem baru berjalan sebagai berikut:')
doc.add_paragraph('1. Pelanggan datang dan duduk di meja. Mereka memindai QR Code meja.', style='List Number')
doc.add_paragraph('2. Sistem QR Web menampilkan katalog menu yang datanya ditarik langsung dari Backend server secara real-time.', style='List Number')
doc.add_paragraph('3. Pelanggan memilih menu dan melakukan Checkout. Pesanan masuk ke database dengan status PENDING.', style='List Number')
doc.add_paragraph('4. Kasir menerima pesanan di layar POS, menerima pembayaran, dan mengubah status menjadi PAID.', style='List Number')
doc.add_paragraph('5. Sistem ERP secara otomatis memotong stok persediaan bahan baku.', style='List Number')
doc.add_paragraph('6. Pesanan tampil di layar Dapur. Setelah siap, status diubah menjadi READY.', style='List Number')

add_heading('3.4 ANALISIS USE CASE', 2)
doc.add_paragraph('Sistem ini membagi akses hak pengguna menjadi tiga aktor utama:')
doc.add_paragraph('• Admin (Pemilik): Mengatur Kategori, Menu, Meja, Manajemen Akun, dan Dasbor Laporan.', style='List Bullet')
doc.add_paragraph('• Kasir (Cashier): Membuat pesanan manual, merubah status pesanan, dan mencetak QR Code Meja.', style='List Bullet')
doc.add_paragraph('• Pelanggan (Customer): Memindai QR, melihat menu, dan membuat pesanan langsung dari meja (tanpa login).', style='List Bullet')

add_heading('3.5 KARAKTERISTIK PENGGUNA', 2)
doc.add_paragraph('• Pelanggan: Mayoritas mahasiswa yang tech-savvy. Antarmuka QR Web dibuat seringan mungkin (Mobile-First).', style='List Bullet')
doc.add_paragraph('• Kasir: Membutuhkan sistem yang responsif agar operasional cepat (tombol besar dan tabel bersih).', style='List Bullet')
doc.add_paragraph('• Owner: Memerlukan akses jarak jauh dan keamanan data tingkat tinggi.', style='List Bullet')

add_heading('3.6 EVALUASI DAN PERBAIKAN', 2)
doc.add_paragraph('Penerapan QR Scan memangkas durasi antrean kasir hingga 60%. Integrasi ERP menghapus selisih catatan kas. Di masa depan, sistem dapat ditambahkan integrasi bot WhatsApp untuk notifikasi pesanan otomatis.')

doc.add_page_break()

add_heading('BAB IV\nPERANCANGAN DAN IMPLEMENTASI SISTEM', 1)

add_heading('4.1 PERANCANGAN ARSITEKTUR', 2)
doc.add_paragraph('Proyek ini mengadopsi arsitektur V1 Hybrid Cloud yang memanfaatkan teknologi mutakhir tanpa membebani biaya server (Serverless).')
doc.add_paragraph('1. Server Aplikasi (Vercel): Frontend (POS & QR Web) dan Backend API (Node.js) dihosting di Vercel Edge Network.', style='List Number')
doc.add_paragraph('2. Database (TiDB Serverless): Menggunakan MySQL dari TiDB di cloud AWS. Dikelola melalui Prisma ORM.', style='List Number')
doc.add_paragraph('3. Keamanan Otentikasi (Firebase Auth): Mengadopsi Google Firebase untuk keamanan login kasir dan pemilik.', style='List Number')

add_heading('4.2 PERANCANGAN MODUL', 2)
doc.add_paragraph('1. Modul Aplikasi Kasir (React.js): Antarmuka POS dan manajemen meja.', style='List Number')
doc.add_paragraph('2. Modul Aplikasi Pelanggan (Next.js): Katalog dan checkout pesanan (QR Web).', style='List Number')
doc.add_paragraph('3. Modul Backend (Express.js): REST API untuk menerima perintah dan menyimpan transaksi ke database TiDB.', style='List Number')

doc.add_page_break()

add_heading('BAB V\nPENUTUP', 1)

add_heading('5.1 KESIMPULAN', 2)
doc.add_paragraph('1. Pembangunan Sistem E-Commerce terintegrasi POS & ERP untuk Kedai TehYan Depok telah berhasil diselesaikan dengan tingkat kecepatan dan keamanan arsitektur Cloud.', style='List Number')
doc.add_paragraph('2. Sistem QR Order mengubah budaya order menjadi sepenuhnya digital dan mandiri (Self-Service).', style='List Number')
doc.add_paragraph('3. Penerapan Firebase Auth dan TiDB Serverless menghapuskan biaya server fisik dengan akurasi data 100%.', style='List Number')

add_heading('5.2 SARAN', 2)
doc.add_paragraph('Saran untuk pengembangan sistem ke depan:')
doc.add_paragraph('1. Integrasi Bluetooth Thermal Printer berbasis Web API untuk cetak struk fisik.', style='List Number')
doc.add_paragraph('2. Notifikasi Real-time menggunakan Firebase Realtime Database/WebSockets.', style='List Number')

doc.save('Laporan_Project_Kedai_TehYan.docx')