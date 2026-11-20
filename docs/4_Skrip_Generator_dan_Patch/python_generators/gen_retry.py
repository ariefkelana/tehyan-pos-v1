import base64, zlib, urllib.request, os

diagrams = [
    ("6_Activity_Diagram",
     """graph TD
    A([Mulai])-->B[Scan QR]
    B-->C[Lihat Menu]
    C-->D[Pilih Item]
    D-->E{Lagi?}
    E-->|Ya|D
    E-->|Tidak|F[Submit]
    F-->G[PENDING]
    G-->H[Konfirmasi]
    H-->I[PAID]
    I-->J[PREPARING]
    J-->K[READY]
    K-->L[SERVED]
    L-->M([Selesai])"""),

    ("7_Component_Diagram",
     """graph TD
    QR[QR Web Next.js]
    POS[POS React Vite]
    API[Express Routes]
    CTRL[Controllers]
    ORM[Prisma Client]
    DB[(Database)]
    GW[Midtrans]
    QR-->API
    POS-->API
    API-->CTRL
    CTRL-->ORM & GW
    ORM-->DB"""),
]

output_dir = 'UML_Diagrams_JPG'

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
