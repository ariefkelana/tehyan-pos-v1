# 📚 Dokumentasi, Laporan, & Aset Proyek Kedai TehYan

Folder ini berisi seluruh dokumen akademik, berkas presentasi, aset visual, hasil pengujian, serta skrip generator dan arsip penambal (*patch*) dari proyek Kedai TehYan POS & Self-Ordering System.

---

## 📁 Struktur Direktori

### 1. `1_Laporan_dan_Presentasi/`
Berisi berkas laporan resmi dan presentasi untuk tugas kelompok/skripsi:
* **`Presentasi_Kedai_TehYan_Kelompok5.pptx`**: Slide presentasi 15 slide untuk Kelompok 5 (Latar belakang, arsitektur, teknologi, prototype, kesimpulan).
* **`Laporan_Project_Kedai_TehYan_Lengkap.docx`**: Dokumen laporan lengkap komprehensif sistem Kedai TehYan.
* **`Laporan_Project_Kedai_TehYan(Refernsi Penjelasan).docx`**: Naskah referensi dan penjelasan sistem.
* **`Bab3_Model_Use_Case_TehYan.docx` & `.md`**: Dokumen Bab 3 analisis use case, aktor, dan skenario.
* **`Bab4_Perancangan_Sistem_TehYan.docx` & `.md`**: Dokumen Bab 4 perancangan sistem, sequence diagram, database, arsitektur, dan UI.
* **`Diagram_UML_TehYan.docx` & `_v2.docx`**: Dokumentasi diagram UML sistem.
* **`Laporan_Pengujian.md`**: Ringkasan laporan pengujian fungsionalitas sistem.

---

### 2. `2_Diagram_dan_Aset_Visual/`
Berisi aset gambar hasil perancangan sistem dan tangkapan layar prototype:
* **`Activity_Diagrams_JPG/`**: 15 berkas diagram aktivitas alur kerja tiap use case.
* **`Rancangan_Sistem_JPG/`**: Diagram ERD (Basis Data), DFD Konteks (Level 0), DFD Level 1, dan Flowchart Sistem.
* **`UI_Prototypes_JPG/`**: 8 berkas screenshot mockup antarmuka visual (Login, Kasir View, Manajemen Menu, Manajemen Meja, Self-Ordering QR, Keranjang QRIS, Laporan Penjualan, Manajemen Akun).
* **`UML_Diagrams_JPG/`**: 9 diagram UML lengkap (Class, Sequence, Collaboration, Statechart, Component, Deployment, dll).
* **`diagrams_bab4/`**: 18 berkas diagram sequence detail per use case dan structure chart modul.

---

### 3. `3_Pengujian_dan_API/`
Berisi berkas pengujian kualitas perangkat lunak (*Software Quality Assurance*) dan koleksi API:
* **`Test_Case_TehYan.csv` & `_ID.csv`**: Tabel skenario pengujian fungsional (*test cases*).
* **`Laporan_Error_TehYan.csv` & `_ID.csv`**: Tabel rekapitulasi temuan error dan perbaikannya.
* **`TehYan_POS_Collection.json`**: Postman API Collection untuk menguji seluruh endpoint backend.

---

### 4. `4_Skrip_Generator_dan_Patch/`
Berisi skrip-skrip internal yang digunakan selama proses pengembangan dan pembuatan dokumen:
* **`python_generators/`**: Skrip Python pembuat dokumen Word/PPT (`python-docx`, `python-pptx`, `matplotlib`), parser template Canva, dan file dump JSON.
* **`patch_scripts/`**: Kumpulan skrip penambal JavaScript (`patch_*.js`, `fix_*.js`) dari tahap perbaikan kode historis.
* **`backend_test_scripts/`**: Skrip pengujian mandiri database TiDB dan simulasi order backend.
