import base64
import zlib
import urllib.request
import io
from docx import Document
from docx.shared import Inches

def get_kroki_url(text):
    compressed = zlib.compress(text.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    return f"https://kroki.io/mermaid/png/{encoded}"

diagrams = [
    ("A. Class Diagram", """classDiagram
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
    Table "1" -- "*" Order : placed at"""),
    
    ("B. Use Case Diagram", """flowchart LR
    Admin([Admin])
    Kasir([Kasir])
    Pelanggan([Pelanggan])
    subgraph Sistem Kedai Teh Yan
        UC1(Kelola Menu & Kategori)
        UC2(Kelola Data Meja)
        UC3(Lihat Laporan & Analitik)
        UC4(Terima & Proses Pesanan)
        UC5(Proses Pembayaran Tunai/QRIS)
        UC6(Scan QR & Lihat Menu)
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
    Pelanggan --> UC8"""),

    ("C. Sequence Diagram", """sequenceDiagram
    actor P as Pelanggan
    participant Q as QR Web (Next.js)
    participant B as Backend API
    participant DB as Database
    participant K as POS Kasir (Vite)
    P->>Q: Pilih menu & klik "Pesan Sekarang"
    Q->>B: POST /api/orders
    B->>DB: Simpan Transaksi & Order Items
    DB-->>B: Return Order ID
    B-->>Q: 201 Created
    Q->>P: Tampilkan Banner "Menunggu Pembayaran"
    loop Polling Interval
        K->>B: GET /api/orders
        B-->>K: Return Daftar Pesanan Terbaru
    end
    K->>B: PATCH /api/orders/:id/status (Ubah ke PAID)
    B->>DB: Update Status
    DB-->>B: Sukses
    B-->>K: 200 OK
    loop Polling Interval
        Q->>B: GET /api/orders/:id
        B-->>Q: Status Pesanan: PAID
    end
    Q->>P: Banner Berubah "Pembayaran Lunas!\""""),

    ("D. Collaboration Diagram", """flowchart TD
    P((Pelanggan))
    K((Kasir))
    SYS["Backend Node.js"]
    DB[("Database (Prisma)")]
    P -- "1. Kirim Pesanan" --> SYS
    SYS -- "2. Insert Order" --> DB
    DB -- "3. Confirm Saved" --> SYS
    SYS -- "4. Fetch Orders" --> K
    K -- "5. Update Status (Bayar)" --> SYS
    SYS -- "6. Update DB" --> DB
    SYS -- "7. Fetch Status" --> P"""),

    ("E. Statechart Diagram", """stateDiagram-v2
    [*] --> PENDING : Pesanan masuk dari QR
    PENDING --> PAID : Kasir terima pembayaran
    PENDING --> CANCELLED : Pesanan dibatalkan
    PAID --> PREPARING : Kasir klik "Diproses"
    PREPARING --> READY : Kasir klik "Siap"
    READY --> SERVED : Kasir klik "Selesai"
    SERVED --> [*]
    CANCELLED --> [*]"""),

    ("F. Activity Diagram", """stateDiagram-v2
    state "Scan QR Code Meja" as S1
    state "Sistem Render Menu Web" as S2
    state "Pilih Item & Masuk Keranjang" as S3
    state "Submit Pesanan" as S4
    state "Status: PENDING" as S5
    state "Kasir Konfirmasi Pembayaran" as S6
    state "Pesanan Dimasak" as S7
    state "Pesanan Disajikan" as S8
    [*] --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> [*]"""),

    ("G. Component Diagram", """flowchart TD
    subgraph Frontend Tier
        QR["QR Web Component\n(Next.js)"]
        POS["POS Dashboard Component\n(React + Vite)"]
    end
    subgraph Backend Tier
        Router["Express Routes\n(api.js)"]
        Controller["Controllers"]
        ORM["Prisma Client"]
    end
    subgraph External Systems
        DB[("Relational Database")]
        Payment["Midtrans Gateway"]
    end
    QR -->|HTTP/REST| Router
    POS -->|HTTP/REST| Router
    Router --> Controller
    Controller --> ORM
    Controller --> Payment
    ORM --> DB"""),

    ("H. Deployment (Eloyment) Diagram", """flowchart TD
    node1["Smartphone Pelanggan"]
    node2["Tablet / PC Kasir"]
    subgraph Vercel Cloud Platform
        V2["Vercel Static Edge\n(Hosting QR Web & POS)"]
        V1["Vercel Serverless Functions\n(Node.js Backend API)"]
    end
    subgraph Database Provider
        DB[("Database Server")]
    end
    node1 -->|HTTPS Request| V2
    node2 -->|HTTPS Request| V2
    node1 -->|AJAX Fetch (REST)| V1
    node2 -->|Axios (REST)| V1
    V1 -->|TCP Connection| DB"""),

    ("I. Package Diagram", """flowchart TD
    subgraph tehyan-pos-v1 [Monorepo Workspace]
        subgraph apps_pos [apps/pos/]
            P1[src/components]
            P2[src/hooks]
            P3[src/lib]
        end
        subgraph apps_qrweb [apps/qr-web/]
            Q1[app/]
            Q2[components/]
            Q3[lib/]
        end
        subgraph apps_backend [apps/backend/]
            B1[src/routes]
            B2[src/controllers]
            B3[prisma/]
        end
    end
    apps_qrweb -.->|API Calls| apps_backend
    apps_pos -.->|API Calls| apps_backend""")
]

doc = Document()
doc.add_heading('Diagram UML - Kedai Teh Yan POS', 0)
doc.add_paragraph('Dokumen ini berisi kumpulan diagram UML (dijadikan gambar secara otomatis) untuk arsitektur aplikasi Kedai Teh Yan.')

for title, text in diagrams:
    print(f"Generating {title}...")
    doc.add_heading(title, level=1)
    url = get_kroki_url(text)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            image_data = response.read()
            image_stream = io.BytesIO(image_data)
            doc.add_picture(image_stream, width=Inches(5.5))
    except Exception as e:
        print(f"Failed {title}: {e}")
        doc.add_paragraph(f"(Gagal merender gambar otomatis: {e})")
        doc.add_paragraph(text)

doc.save('Diagram_UML_TehYan.docx')
print("Done!")