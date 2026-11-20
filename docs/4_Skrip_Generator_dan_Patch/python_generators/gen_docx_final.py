
import base64, zlib, urllib.request, io, time
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def get_kroki_png(text, diag_type='mermaid', timeout=30):
    compressed = zlib.compress(text.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    url = f'https://kroki.io/{diag_type}/png/{encoded}'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except Exception as e:
        print(f'  FAIL: {e}')
        return None

diagrams = [
    ("A. Class Diagram",
     "Menggambarkan struktur entitas (Tabel Database) berdasarkan skema Prisma yang digunakan.",
     """classDiagram
    class User {
        +String id
        +String name
        +String pin
        +Role role
        +DateTime createdAt
    }
    class Category {
        +String id
        +String name
    }
    class Product {
        +String id
        +String name
        +Float price
        +Boolean isAvailable
        +String imageUrl
    }
    class Table {
        +String id
        +String number
    }
    class Order {
        +String id
        +String orderNumber
        +OrderStatus status
        +Float totalAmount
        +DateTime createdAt
    }
    class OrderItem {
        +String id
        +Int quantity
        +Float priceAtTime
        +String notes
    }
    Category "1" -- "*" Product : has
    Product "1" -- "*" OrderItem : referenced in
    Order "1" -- "*" OrderItem : contains
    Table "1" -- "*" Order : placed at""", 'mermaid'),

    ("B. Use Case Diagram",
     "Menggambarkan aktor-aktor yang terlibat dan fungsionalitas yang tersedia di dalam aplikasi.",
     """flowchart LR
    Admin([Admin])
    Kasir([Kasir])
    Pelanggan([Pelanggan])
    subgraph Sistem Kedai Teh Yan
        UC1(Kelola Menu dan Kategori)
        UC2(Kelola Data Meja)
        UC3(Lihat Laporan dan Analitik)
        UC4(Terima dan Proses Pesanan)
        UC5(Proses Pembayaran Tunai atau QRIS)
        UC6(Scan QR dan Lihat Menu)
        UC7(Pesan Makanan Mandiri)
        UC8(Pantau Status Pesanan)
    end
    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4
    Kasir --> UC4
    Kasir --> UC5
    Pelanggan --> UC6
    Pelanggan --> UC7
    Pelanggan --> UC8""", 'mermaid'),

    ("C. Sequence Diagram",
     "Menggambarkan urutan waktu interaksi dari pelanggan memesan hingga kasir menerima dan memprosesnya menggunakan REST Polling.",
     """sequenceDiagram
    actor P as Pelanggan
    participant Q as QR Web
    participant B as Backend API
    participant DB as Database
    participant K as POS Kasir
    P->>Q: Pilih menu dan klik Pesan Sekarang
    Q->>B: POST /api/orders
    B->>DB: Simpan Transaksi
    DB-->>B: Return Order ID
    B-->>Q: 201 Created
    Q->>P: Banner Menunggu Pembayaran
    loop Polling 10 Detik
        K->>B: GET /api/orders
        B-->>K: Daftar Pesanan Terbaru
    end
    K->>B: PATCH /api/orders/:id/status PAID
    B->>DB: Update Status
    DB-->>B: Sukses
    B-->>K: 200 OK
    loop Polling 5 Detik
        Q->>B: GET /api/orders/:id
        B-->>Q: Status PAID
    end
    Q->>P: Banner Pembayaran Lunas""", 'mermaid'),

    ("D. Collaboration Diagram",
     "Menggambarkan aliran pesan struktural antar objek di dalam sistem.",
     """graph LR
    P((Pelanggan))
    K((Kasir))
    B[Backend API]
    DB[(Database)]
    P -- 1-Kirim Pesanan --> B
    B -- 2-Insert Order --> DB
    DB -- 3-Confirm --> B
    B -- 4-Fetch Orders --> K
    K -- 5-Update Status --> B
    B -- 6-Update DB --> DB
    B -- 7-Fetch Status --> P""", 'mermaid'),

    ("E. Statechart Diagram",
     "Menggambarkan siklus hidup status sebuah Order di dalam sistem, direpresentasikan oleh ENUM OrderStatus.",
     """graph LR
    START([Start]) --> PENDING
    PENDING -->|Kasir terima pembayaran| PAID
    PENDING -->|Pesanan dibatalkan| CANCELLED
    PAID -->|Kasir klik Diproses| PREPARING
    PREPARING -->|Kasir klik Siap| READY
    READY -->|Kasir klik Selesai| SERVED
    SERVED --> DONE([End])
    CANCELLED --> DONE2([End])""", 'mermaid'),

    ("F. Activity Diagram",
     "Menggambarkan alur aktivitas logika kerja dari sisi pelanggan sejak awal masuk hingga pesanan selesai.",
     """graph TD
    A([Mulai]) --> B[Scan QR Code Meja]
    B --> C[Sistem Render Menu Web]
    C --> D[Pilih Item dan Masuk Keranjang]
    D --> E{Tambah lagi?}
    E -->|Ya| D
    E -->|Tidak| F[Submit Pesanan]
    F --> G[Status: PENDING]
    G --> H[Kasir Konfirmasi Pembayaran]
    H --> I[Status: PAID]
    I --> J[Pesanan Dimasak - PREPARING]
    J --> K[Pesanan Siap - READY]
    K --> L[Pesanan Disajikan - SERVED]
    L --> M([Selesai])""", 'mermaid'),

    ("G. Component Diagram",
     "Menggambarkan komponen-komponen software utama pembangun aplikasi sesuai struktur monorepo.",
     """graph TD
    QR[QR Web - Next.js]
    POS[POS Dashboard - React Vite]
    API[Express Routes]
    CTRL[Controllers]
    ORM[Prisma Client]
    DB[(Database)]
    GW[Midtrans Gateway]
    QR -->|REST| API
    POS -->|REST| API
    API --> CTRL
    CTRL --> ORM
    CTRL --> GW
    ORM --> DB""", 'mermaid'),

    ("H. Deployment Diagram",
     "Menggambarkan topologi infrastruktur jaringan di mana sistem ini di-deploy menggunakan infrastruktur Vercel.",
     """graph TD
    HP[Smartphone Pelanggan]
    PC[Tablet PC Kasir]
    EDGE[Vercel Static Edge]
    FN[Vercel Serverless Functions]
    DB[(Database Server)]
    HP -->|HTTPS| EDGE
    PC -->|HTTPS| EDGE
    HP -->|REST API| FN
    PC -->|REST API| FN
    FN -->|TCP| DB""", 'mermaid'),

    ("I. Package Diagram",
     "Menggambarkan struktur direktori folder logis pada sistem Monorepo.",
     """graph TD
    subgraph Monorepo [tehyan-pos-v1 Monorepo]
        subgraph POS [apps/pos]
            P1[components]
            P2[hooks]
            P3[lib]
        end
        subgraph QRW [apps/qr-web]
            Q1[app]
            Q2[components]
        end
        subgraph BE [apps/backend]
            B1[routes]
            B2[controllers]
            B3[prisma]
        end
    end
    QRW -.->|API Calls| BE
    POS -.->|API Calls| BE""", 'mermaid'),
]

doc = Document()

# Title
title = doc.add_heading('Diagram UML - Kedai Teh Yan POS System', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

intro = doc.add_paragraph(
    'Dokumen ini berisi 9 jenis Diagram UML yang merepresentasikan arsitektur, '
    'basis data, dan alur kerja dari sistem Kasir POS & QR Web Kedai Teh Yan. '
    'Sistem dibangun menggunakan Express.js (Backend), React+Vite (POS), Next.js (QR Web), '
    'Prisma ORM, dan di-deploy pada infrastruktur Vercel Serverless.'
)
intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.add_paragraph()

for title_text, desc, diagram_text, dtype in diagrams:
    print(f'Generating {title_text}...')
    doc.add_heading(title_text, level=1)

    desc_para = doc.add_paragraph(desc)
    desc_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    png_data = get_kroki_png(diagram_text, dtype, timeout=45)

    if png_data:
        image_stream = io.BytesIO(png_data)
        doc.add_picture(image_stream, width=Inches(5.8))
        last_para = doc.paragraphs[-1]
        last_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        print(f'  OK ({len(png_data)} bytes)')
    else:
        note = doc.add_paragraph(f'[Gambar tidak dapat dimuat otomatis - silakan render ulang menggunakan: https://mermaid.live]')
        note.runs[0].italic = True

    doc.add_paragraph()

doc.save('Diagram_UML_TehYan.docx')
print('\nFile Diagram_UML_TehYan.docx berhasil dibuat!')
