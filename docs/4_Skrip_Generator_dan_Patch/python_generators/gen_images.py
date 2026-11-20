import base64, zlib, urllib.request, os

diagrams = [
    ("1_Class_Diagram",
     """classDiagram
    class User { +String id +String name +String pin +Role role }
    class Category { +String id +String name }
    class Product { +String id +String name +Float price +Boolean isAvailable }
    class Table { +String id +String number }
    class Order { +String id +String orderNumber +OrderStatus status +Float totalAmount }
    class OrderItem { +String id +Int quantity +Float priceAtTime +String notes }
    Category -- Product : has
    Product -- OrderItem : in
    Order -- OrderItem : contains
    Table -- Order : placed at"""),

    ("2_Use_Case_Diagram",
     """flowchart LR
    Admin([Admin])
    Kasir([Kasir])
    Pelanggan([Pelanggan])
    subgraph SYS[Sistem Kedai Teh Yan]
        UC1(Kelola Menu)
        UC2(Kelola Meja)
        UC3(Lihat Laporan)
        UC4(Proses Pesanan)
        UC5(Proses Pembayaran)
        UC6(Lihat Menu QR)
        UC7(Pesan Mandiri)
        UC8(Pantau Status)
    end
    Admin-->UC1 & UC2 & UC3 & UC4
    Kasir-->UC4 & UC5
    Pelanggan-->UC6 & UC7 & UC8"""),

    ("3_Sequence_Diagram",
     """sequenceDiagram
    actor P as Pelanggan
    participant Q as QR Web
    participant B as Backend
    participant DB as Database
    participant K as POS Kasir
    P->>Q: Pilih menu, klik Pesan
    Q->>B: POST /api/orders
    B->>DB: Simpan Order
    DB-->>B: Order ID
    B-->>Q: 201 Created
    Q->>P: Banner Menunggu Bayar
    loop Polling 10s
        K->>B: GET /api/orders
        B-->>K: Daftar Pesanan
    end
    K->>B: PATCH /status PAID
    B->>DB: Update Status
    loop Polling 5s
        Q->>B: GET /api/orders/:id
        B-->>Q: Status PAID
    end
    Q->>P: Banner Lunas"""),

    ("4_Collaboration_Diagram",
     """graph LR
    P((Pelanggan)) -- 1-Kirim Pesanan --> B[Backend API]
    B -- 2-Insert --> DB[(Database)]
    DB -- 3-Confirm --> B
    B -- 4-Fetch Orders --> K((Kasir))
    K -- 5-Update Status --> B
    B -- 6-Update DB --> DB
    B -- 7-Fetch Status --> P"""),

    ("5_Statechart_Diagram",
     """graph LR
    START([Start])-->PENDING
    PENDING-->|Bayar|PAID
    PENDING-->|Batal|CANCELLED
    PAID-->|Proses|PREPARING
    PREPARING-->|Siap|READY
    READY-->|Sajikan|SERVED
    SERVED-->END([End])
    CANCELLED-->END2([End])"""),

    ("6_Activity_Diagram",
     """graph TD
    A([Mulai])-->B[Scan QR Code Meja]
    B-->C[Lihat Menu Web]
    C-->D[Pilih Item ke Keranjang]
    D-->E{Tambah lagi?}
    E-->|Ya|D
    E-->|Tidak|F[Submit Pesanan]
    F-->G[Status PENDING]
    G-->H[Kasir Konfirmasi Bayar]
    H-->I[Status PAID]
    I-->J[Dimasak PREPARING]
    J-->K[Siap READY]
    K-->L[Disajikan SERVED]
    L-->M([Selesai])"""),

    ("7_Component_Diagram",
     """graph TD
    QR[QR Web Next.js]
    POS[POS React Vite]
    API[Express Routes]
    CTRL[Controllers]
    ORM[Prisma Client]
    DB[(Database)]
    GW[Midtrans Gateway]
    QR-->|REST|API
    POS-->|REST|API
    API-->CTRL
    CTRL-->ORM & GW
    ORM-->DB"""),

    ("8_Deployment_Diagram",
     """graph TD
    HP[Smartphone Pelanggan]
    PC[Tablet PC Kasir]
    EDGE[Vercel Static Edge]
    FN[Vercel Serverless API]
    DB[(Database Server)]
    HP-->|HTTPS|EDGE
    PC-->|HTTPS|EDGE
    HP-->|REST|FN
    PC-->|REST|FN
    FN-->|TCP|DB"""),

    ("9_Package_Diagram",
     """graph TD
    subgraph W[tehyan-pos-v1 Monorepo]
        subgraph P[apps/pos]
            P1[components] & P2[hooks] & P3[lib]
        end
        subgraph Q[apps/qr-web]
            Q1[app] & Q2[components]
        end
        subgraph B[apps/backend]
            B1[routes] & B2[controllers] & B3[prisma]
        end
    end
    Q-.->|API|B
    P-.->|API|B"""),
]

output_dir = 'UML_Diagrams_JPG'
os.makedirs(output_dir, exist_ok=True)

for name, text in diagrams:
    print(f"Downloading {name}...")
    compressed = zlib.compress(text.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    url = f'https://kroki.io/mermaid/png/{encoded}'
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            with open(os.path.join(output_dir, f"{name}.png"), 'wb') as f:
                f.write(r.read())
        print(f"  OK: {name}.png")
    except Exception as e:
        print(f"  FAIL: {e}")
