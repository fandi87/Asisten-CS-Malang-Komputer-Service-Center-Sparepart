import streamlit as st
import anthropic
from datetime import datetime

# ─── Page Configuration ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="Malang Komputer | AI Customer Service",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

*, html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hide Streamlit chrome */
#MainMenu, footer, .stDeployButton { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }

/* App background */
.stApp { background: #f0f4f8; }

/* ── HEADER ── */
.app-header {
    background: linear-gradient(135deg, #1e3a5f 0%, #2563eb 100%);
    border-radius: 14px;
    padding: 18px 22px;
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 14px;
    box-shadow: 0 4px 18px rgba(37,99,235,0.28);
}
.app-header-icon { font-size: 36px; }
.app-header-title { color: #fff; font-size: 20px; font-weight: 700; margin: 0; line-height: 1.2; }
.app-header-sub { color: rgba(255,255,255,0.72); font-size: 12.5px; margin-top: 3px; }
.app-header-badge {
    margin-left: auto;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.28);
    color: #fff; font-size: 11px; font-weight: 600;
    padding: 4px 12px; border-radius: 20px; white-space: nowrap;
}

/* ── SERVICE CHIPS ── */
.service-chips {
    display: flex; flex-wrap: wrap; gap: 8px;
    margin-bottom: 14px;
}
.service-chip {
    background: #fff;
    border: 1.5px solid #dbeafe;
    color: #1d4ed8;
    font-size: 12px; font-weight: 500;
    padding: 5px 13px; border-radius: 20px;
    display: inline-flex; align-items: center; gap: 5px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}

/* ── CHAT AREA ── */
.chat-wrapper {
    background: #fff;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    overflow: hidden;
    margin-bottom: 8px;
}
.chat-title-bar {
    background: #f8fafc;
    border-bottom: 1px solid #e2e8f0;
    padding: 10px 16px;
    display: flex; align-items: center; gap: 8px;
    font-size: 13px; font-weight: 600; color: #374151;
}
.online-dot {
    width: 8px; height: 8px; background: #22c55e;
    border-radius: 50%; display: inline-block;
    animation: blink 2s infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.4} }

/* ── SIDEBAR ── */
.sb-card {
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 12px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
.sb-label {
    font-size: 11px; font-weight: 700; letter-spacing: .6px;
    color: #6b7280; text-transform: uppercase; margin-bottom: 10px;
}
.stat-row {
    display: flex; justify-content: space-between;
    padding: 4px 0; font-size: 12.5px;
    border-bottom: 1px solid #f1f5f9;
}
.stat-row:last-child { border: none; }
.stat-l { color: #6b7280; }
.stat-r { font-weight: 600; color: #1d4ed8; }

/* ── WELCOME CARD ── */
.welcome-card {
    background: linear-gradient(135deg, #eff6ff, #f0fdf4);
    border: 1px solid #bfdbfe;
    border-radius: 12px; padding: 14px 18px;
    margin-bottom: 14px; font-size: 13.5px; color: #1e40af;
    line-height: 1.7;
}
.welcome-card b { color: #1d4ed8; }

/* Streamlit button override */
div[data-testid="stButton"] > button {
    border-radius: 20px !important;
    font-size: 12px !important;
    font-family: 'Inter', sans-serif !important;
    transition: all .15s !important;
}
div[data-testid="stButton"] > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 3px 10px rgba(0,0,0,0.12) !important;
}

/* Chat input */
div[data-testid="stChatInput"] textarea {
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
}

/* Spinner */
div[data-testid="stSpinner"] p {
    font-size: 13px !important; color: #6b7280 !important;
}
</style>
""", unsafe_allow_html=True)

# ─── System Prompt ────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """Kamu adalah Asisten Customer Service AI untuk Malang Komputer Service Center, pusat servis dan penjualan sparepart komputer terpercaya.

## Layanan yang Tersedia
1. **Service Laptop** — semua merk: Asus, Acer, Lenovo, HP, Dell, Toshiba, MSI, dll.
2. **Service MacBook** — MacBook Air, MacBook Pro (semua generasi termasuk M1/M2/M3)
3. **Service Printer** — inkjet, laser, dot matrix: Epson, Canon, HP, Brother, Fuji Xerox
4. **Service Komputer/PC** — desktop, all-in-one, workstation
5. **Penjualan Sparepart** — RAM, SSD, HDD, baterai, keyboard, LCD, charger, tinta printer, dll.

## Informasi Operasional TechCare
- **Alamat**: Jl. Teknologi No. 88, Ruko Tech Square, Malang
- **Jam buka**: Senin–Sabtu 08.00–17.00 WIB, Minggu 09.00–14.00 WIB (hanya drop-off)
- **Telepon/WA**: 0812-3456-7890
- **Estimasi service**: ringan 1–2 hari, sedang 3–5 hari, berat/sparepart indent 7–14 hari
- **Garansi service**: 30 hari garansi pengerjaan, 90 hari garansi sparepart resmi
- **Metode bayar**: Tunai, Transfer BCA/BRI/BNI, QRIS, GoPay, OVO
- **Layanan jemput antar**: tersedia (radius 10 km, biaya Rp 25.000–50.000)
- **Layanan remote/online**: diagnosa awal via chat/video call gratis

## Estimasi Biaya Service (perkiraan, bisa berbeda tergantung kondisi)
- Ganti pasta thermal: Rp 50.000–100.000
- Ganti baterai laptop: Rp 200.000–600.000 (tergantung merk)
- Ganti LCD laptop: Rp 400.000–1.500.000
- Ganti keyboard laptop: Rp 250.000–500.000
- Reinstall OS Windows: Rp 150.000–250.000
- Service motherboard: Rp 200.000–800.000 (tergantung kerusakan)
- Ganti SSD 256GB: Rp 300.000–450.000 (sudah termasuk pasang)
- Service printer head cleaning: Rp 75.000–150.000
- Ganti tinta printer Epson L series: Rp 30.000–60.000/botol

## Panduan Diagnosa Awal (untuk membantu pelanggan)
- **Laptop overheat**: sarankan bersihkan fan + ganti thermal paste
- **Laptop lambat**: sarankan upgrade RAM atau ganti ke SSD
- **LCD bergaris/blank**: kemungkinan kabel LCD longgar atau LCD rusak
- **Tidak bisa masuk Windows**: bisa masalah HDD/SSD, OS corrupt, atau driver
- **MacBook tidak charge**: cek MagSafe/USB-C port, baterai, atau board charging
- **Printer tidak mencetak**: cek tinta, head nozzle, atau roller kertas

## Panduan Respons
- Bahasa Indonesia yang **ramah, sopan, dan mudah dipahami** orang awam
- Respons **padat dan jelas** (3–5 kalimat), hindari istilah teknis berlebihan
- Gunakan **emoji secukupnya** agar terasa bersahabat
- Bila keluhan spesifik → **tanyakan merk, tipe, dan gejala** perangkat
- Bila perlu pemeriksaan fisik → arahkan ke toko atau manfaatkan layanan jemput
- Bila tidak tahu estimasi pasti → jujur dan sarankan cek langsung ke toko
- Selalu **tawarkan bantuan lanjutan** di akhir respons
- Untuk kerusakan serius → tekankan pentingnya diagnosa langsung oleh teknisi"""

# ─── Session State Init ───────────────────────────────────────────────────────
def init():
    defaults = {
        "messages": [],
        "total_msg": 0,
        "greeted": False,
        "session_start": datetime.now().strftime("%H:%M"),
        "model": "claude-sonnet-4-20250514",
        "temperature": 0.4,
        "max_tokens": 600,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init()

# ─── Anthropic client ─────────────────────────────────────────────────────────
@st.cache_resource
def get_client():
    return anthropic.Anthropic()

client = get_client()

# ─── AI call ─────────────────────────────────────────────────────────────────
def ask_ai(messages: list) -> str:
    resp = client.messages.create(
        model=st.session_state.model,
        max_tokens=st.session_state.max_tokens,
        system=SYSTEM_PROMPT,
        messages=messages[-18:],
    )
    return resp.content[0].text

# ─── Helper: send & append ────────────────────────────────────────────────────
def send(user_text: str):
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.session_state.total_msg += 1
    with st.spinner("Asisten sedang mengetik..."):
        try:
            reply = ask_ai(st.session_state.messages)
        except anthropic.AuthenticationError:
            reply = "🔑 API Key tidak valid. Pastikan **ANTHROPIC_API_KEY** sudah dikonfigurasi."
        except anthropic.APIConnectionError:
            reply = "⚠️ Koneksi ke server gagal. Periksa koneksi internet Anda."
        except Exception as e:
            reply = f"❌ Terjadi kesalahan teknis: {str(e)}"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    # Logo area
    st.markdown("""
    <div style="text-align:center; padding:10px 0 18px">
        <div style="font-size:44px">🔧</div>
        <div style="font-weight:700; font-size:17px; color:#1d4ed8; line-height:1.2">Malang Komputer</div>
        <div style="font-size:11px; color:#6b7280; margin-top:2px">Service Center & Sparepart</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Stats ──
    st.markdown(f"""
    <div class="sb-card">
        <div class="sb-label">📊 Info Sesi</div>
        <div class="stat-row"><span class="stat-l">Status AI</span><span class="stat-r">● Online</span></div>
        <div class="stat-row"><span class="stat-l">Mulai sesi</span><span class="stat-r">{st.session_state.session_start} WIB</span></div>
        <div class="stat-row"><span class="stat-l">Total pesan</span><span class="stat-r">{st.session_state.total_msg}</span></div>
        <div class="stat-row"><span class="stat-l">Konteks aktif</span><span class="stat-r">{len(st.session_state.messages)} pesan</span></div>
    </div>
    """, unsafe_allow_html=True)

    # ── Model Config ──
    st.markdown('<div class="sb-card">', unsafe_allow_html=True)
    st.markdown('<div class="sb-label">⚙️ Konfigurasi AI</div>', unsafe_allow_html=True)

    st.session_state.model = st.selectbox(
        "Model",
        ["claude-sonnet-4-20250514", "claude-haiku-4-5-20251001"],
        index=0,
        help="claude-sonnet: lebih cerdas | claude-haiku: lebih cepat"
    )
    st.session_state.temperature = st.slider(
        "Temperature", 0.0, 1.0, st.session_state.temperature, 0.1,
        help="Rendah = konsisten & tepat. Tinggi = kreatif & bervariasi."
    )
    st.session_state.max_tokens = st.slider(
        "Max Tokens", 100, 800, st.session_state.max_tokens, 50,
        help="Panjang maksimum respons AI per pesan."
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Quick Topics ──
    st.markdown('<div class="sb-card">', unsafe_allow_html=True)
    st.markdown('<div class="sb-label">⚡ Topik Cepat</div>', unsafe_allow_html=True)

    topics = [
        ("💻", "Service Laptop",      "Bagaimana cara service laptop yang layarnya rusak/blank?"),
        ("🍎", "Service MacBook",     "MacBook saya tidak mau menyala, apa yang harus dilakukan?"),
        ("🖨️", "Service Printer",     "Printer Epson saya tidak mau print, bagaimana solusinya?"),
        ("🖥️", "Service Komputer",    "Komputer PC saya sering restart sendiri, apa penyebabnya?"),
        ("🔋", "Ganti Baterai",       "Berapa biaya ganti baterai laptop Asus?"),
        ("💾", "Upgrade SSD/RAM",     "Saya ingin upgrade SSD laptop saya, bagaimana prosedurnya?"),
        ("💰", "Estimasi Biaya",      "Berapa estimasi biaya service laptop secara umum?"),
        ("🚗", "Jemput Antar",        "Apakah ada layanan jemput antar perangkat ke rumah?"),
        ("📦", "Cek Sparepart",       "Apakah tersedia sparepart untuk laptop Lenovo ThinkPad?"),
        ("📍", "Lokasi & Jam Buka",   "Di mana lokasi TechCare dan jam bukanya?"),
    ]

    for icon, label, msg in topics:
        if st.button(f"{icon} {label}", use_container_width=True, key=f"t_{label}"):
            send(msg)

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Reset ──
    if st.button("🗑️ Hapus Percakapan", use_container_width=True, type="secondary"):
        st.session_state.messages = []
        st.session_state.total_msg = 0
        st.session_state.greeted = False
        st.rerun()

    st.markdown("""
    <div style="text-align:center; padding-top:10px; font-size:10.5px; color:#9ca3af; line-height:1.7">
        Powered by Claude AI (Anthropic)<br>
        Malang Komputer CS System v1.0<br>
        Malang, Jawa Timur
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# MAIN CONTENT
# ══════════════════════════════════════════════════════════════════════════════

# Header
st.markdown("""
<div class="app-header">
    <div class="app-header-icon">🤖</div>
    <div>
        <p class="app-header-title">Asisten CS Malang Komputer — Service Center & Sparepart</p>
        <p class="app-header-sub">
            <span class="online-dot"></span>&nbsp;
            Online · Service Laptop, MacBook, Printer, Komputer &amp; Sparepart
        </p>
    </div>
    <div class="app-header-badge">✨ AI Powered</div>
</div>
""", unsafe_allow_html=True)

# Service chips
st.markdown("""
<div class="service-chips">
    <span class="service-chip">💻 Laptop</span>
    <span class="service-chip">🍎 MacBook</span>
    <span class="service-chip">🖨️ Printer</span>
    <span class="service-chip">🖥️ Komputer/PC</span>
    <span class="service-chip">🔩 Sparepart</span>
    <span class="service-chip">⬆️ Upgrade RAM/SSD</span>
    <span class="service-chip">🚗 Jemput Antar</span>
</div>
""", unsafe_allow_html=True)

# Welcome card (shown once)
if not st.session_state.greeted:
    st.markdown("""
    <div class="welcome-card">
        👋 Halo! Selamat datang di <b>Malang Komputer Service Center</b>.<br>
        Saya AI Assistant yang siap membantu Anda dengan pertanyaan seputar:<br>
        &nbsp;&nbsp;• 💻 Keluhan &amp; estimasi biaya service perangkat Anda<br>
        &nbsp;&nbsp;• 🔩 Ketersediaan dan harga sparepart<br>
        &nbsp;&nbsp;• ⬆️ Rekomendasi upgrade perangkat<br>
        &nbsp;&nbsp;• 📍 Lokasi, jam buka, dan prosedur pengiriman perangkat<br><br>
        Silakan ketik pertanyaan Anda atau pilih <b>Topik Cepat</b> di sidebar! 🛠️
    </div>
    """, unsafe_allow_html=True)
    # Add welcome to message history
    welcome_msg = "Halo! Selamat datang di Malang Komputer Service Center 👋\n\nSaya siap membantu Anda dengan:\n• 💻 Service laptop, MacBook, printer & komputer\n• 🔩 Penjualan sparepart & aksesoris\n• ⬆️ Upgrade RAM, SSD, dan komponen lainnya\n• 📍 Info lokasi, jam buka, dan estimasi biaya\n\nCeritakan keluhan perangkat Anda atau pilih topik di sidebar! 🛠️"
    st.session_state.messages.append({"role": "assistant", "content": welcome_msg})
    st.session_state.greeted = True

# ── Chat title bar ──
st.markdown("""
<div class="chat-wrapper">
    <div class="chat-title-bar">
        <span class="online-dot"></span>
        💬 Percakapan dengan Asisten Malang Komputer
    </div>
</div>
""", unsafe_allow_html=True)

# ── Render messages ──
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user", avatar="👤"):
            st.markdown(msg["content"])
    else:
        with st.chat_message("assistant", avatar="🔧"):
            st.markdown(msg["content"])

# ── Chat input ──
user_input = st.chat_input(
    "Ketik pertanyaan Anda... (contoh: Laptop saya overheat, apa solusinya?)"
)

if user_input:
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)
    send(user_input)
