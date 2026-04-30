# 🔧 Malang Komputer — Chatbot AI Customer Service
**Service Laptop, MacBook, Printer, Komputer & Sparepart**  
Dibangun dengan **Streamlit** + **Claude AI (Anthropic)**

---

## 🚀 Cara Menjalankan

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set API Key
**Windows (CMD):**
```cmd
set ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxx
```
**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxx
```
> Dapatkan API Key di: https://console.anthropic.com/

### 3. Jalankan
```bash
streamlit run app.py
```
Buka browser: **http://localhost:8501**

---

## ⚙️ Konfigurasi Parameter AI

| Parameter   | Default                  | Keterangan                                    |
|-------------|--------------------------|-----------------------------------------------|
| Model       | claude-sonnet-4-20250514 | Sonnet = cerdas, Haiku = cepat & hemat        |
| Temperature | 0.4                      | Rendah = konsisten & tepat untuk CS           |
| Max Tokens  | 600                      | Panjang respons per pesan (~450 kata)         |
| Context     | 18 pesan terakhir        | Memory percakapan yang dikirim ke AI          |

---

## 🛠️ Use Case yang Didukung

| #  | Use Case                    | Contoh Pertanyaan                              |
|----|-----------------------------|------------------------------------------------|
| 1  | Diagnosa keluhan laptop     | "Laptop saya overheat dan sering mati sendiri" |
| 2  | Service MacBook             | "MacBook Pro M2 tidak mau charge"              |
| 3  | Service printer             | "Epson L3210 hasil print bergaris"             |
| 4  | Service PC/komputer         | "PC sering restart saat main game"             |
| 5  | Estimasi biaya service      | "Berapa biaya ganti LCD laptop Asus?"          |
| 6  | Ketersediaan sparepart      | "Ada stok baterai untuk Lenovo ThinkPad X1?"  |
| 7  | Upgrade hardware            | "Mau upgrade RAM dan SSD laptop lama saya"     |
| 8  | Prosedur pengiriman/jemput  | "Apakah ada layanan jemput antar?"             |
| 9  | Garansi service             | "Garansi service berapa lama?"                 |
| 10 | Info lokasi & jam buka      | "Di mana lokasi toko dan jam bukanya?"         |

---

## 📁 Struktur File
```
service_laptop/
├── app.py            # Aplikasi Streamlit utama
├── requirements.txt  # Dependencies Python
└── README.md         # Dokumentasi ini
```
