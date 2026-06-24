"""
Skripsi Tools — AI-Powered Academic Assistant
Aplikasi Streamlit untuk membantu mahasiswa Indonesia dalam penyusunan skripsi.

Fitur:
  1. Pencarian & Ringkasan Referensi
  2. Parafrase & Perbaikan Kalimat Akademik
  3. Format & Cek Sitasi (APA 7th / Chicago 17th)
"""

import streamlit as st
import os
import json
import time

# ──────────────────────────────────────────────
# LLM Abstraction Layer
# ──────────────────────────────────────────────

def get_api_key(provider: str) -> str:
    """Ambil API key dari Streamlit secrets atau environment variable."""
    key_name = f"{provider.upper()}_API_KEY"
    # Coba dari Streamlit secrets dulu
    try:
        return st.secrets[key_name]
    except (FileNotFoundError, KeyError):
        pass
    # Fallback ke environment variable
    return os.environ.get(key_name, "")


def call_llm(prompt: str, engine: str) -> str:
    """
    Panggil LLM berdasarkan engine yang dipilih.
    
    Args:
        prompt: Instruksi/pertanyaan untuk LLM
        engine: 'groq' atau 'gemini'
    
    Returns:
        Teks respons dari LLM
    """
    if engine == "groq":
        return _call_groq(prompt)
    elif engine == "gemini":
        return _call_gemini(prompt)
    else:
        return f"❌ Engine '{engine}' tidak dikenali."


def _call_groq(prompt: str) -> str:
    """Panggil Groq API menggunakan model openai/gpt-oss-120b."""
    api_key = get_api_key("groq")
    if not api_key or api_key.startswith("gsk_YOUR"):
        return (
            "❌ **GROQ_API_KEY belum dikonfigurasi.**\n\n"
            "Silakan daftarkan API key gratis di: "
            "[console.groq.com](https://console.groq.com)\n\n"
            "Kemudian tambahkan ke file `.streamlit/secrets.toml`."
        )
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Kamu adalah asisten akademik yang membantu mahasiswa Indonesia "
                        "dalam penyusunan skripsi. Selalu jawab dalam Bahasa Indonesia "
                        "formal dan akademis."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.6,
            max_tokens=2048,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Gagal menghubungi Groq API:\n\n```\n{e}\n```"


def _call_gemini(prompt: str) -> str:
    """Panggil Google Gemini API menggunakan model gemini-2.5-flash."""
    api_key = get_api_key("gemini")
    if not api_key or api_key.startswith("AIzaYOUR"):
        return (
            "❌ **GEMINI_API_KEY belum dikonfigurasi.**\n\n"
            "Silakan daftarkan API key gratis di: "
            "[aistudio.google.com](https://aistudio.google.com)\n\n"
            "Kemudian tambahkan ke file `.streamlit/secrets.toml`."
        )
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        system_instruction = (
            "Kamu adalah asisten akademik yang membantu mahasiswa Indonesia "
            "dalam penyusunan skripsi. Selalu jawab dalam Bahasa Indonesia "
            "formal dan akademis.\n\n"
        )
        response = model.generate_content(
            system_instruction + prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.6,
                max_output_tokens=2048,
            ),
        )
        return response.text
    except Exception as e:
        return f"❌ Gagal menghubungi Gemini API:\n\n```\n{e}\n```"


# ──────────────────────────────────────────────
# Prompt Templates
# ──────────────────────────────────────────────

PROMPT_REFERENSI = """Kamu adalah asisten riset akademik untuk mahasiswa hukum di Indonesia.

Berdasarkan topik penelitian berikut:
"{topik}"

Berikan output dengan format berikut:

## 📚 Daftar Referensi yang Disarankan
(Minimal 5 referensi: buku, jurnal, dan/atau peraturan perundang-undangan yang relevan. Sertakan nama penulis, tahun terbit, dan keterangan singkat untuk setiap referensi.)

## 📝 Ringkasan Pokok Pikiran
(Rangkum pokok-pokok pikiran utama yang relevan dengan topik di atas, dalam 3-5 paragraf.)

## 🔍 Kata Kunci Pencarian Lanjutan
(Berikan 5-8 kata kunci atau frasa yang dapat digunakan untuk pencarian di Google Scholar dan Sinta.)

Pastikan semua output dalam Bahasa Indonesia formal dan akademis."""

PROMPT_PARAFRASE = """Kamu adalah editor akademik yang ahli dalam penulisan ilmiah Bahasa Indonesia.

Parafrase teks berikut menjadi dua versi:

Teks asli:
"{teks}"

Berikan output dengan format berikut:

## (A) Parafrase Sederhana
(Parafrase langsung dengan bahasa yang lebih mudah dibaca, tetapi tetap formal. Tidak boleh ada 5 kata berurutan yang sama dengan teks asli.)

## (B) Parafrase Akademik
(Parafrase dengan pengayaan diksi ilmiah, struktur kalimat yang lebih kompleks, dan terminologi akademis yang tepat. Tidak boleh ada 5 kata berurutan yang sama dengan teks asli.)

## 📋 Catatan Perubahan
(Jelaskan secara singkat perubahan utama yang dilakukan pada masing-masing versi, misalnya: penggantian kata kunci, perubahan struktur kalimat, penambahan terminologi ilmiah, dll.)

Pastikan makna orisinal tetap dipertahankan dalam kedua versi."""

PROMPT_SITASI = """Kamu adalah ahli format sitasi akademik internasional.

Berdasarkan informasi sumber berikut:
- Judul: {judul}
- Penulis: {penulis}
- Tahun Terbit: {tahun}
- Penerbit/Jurnal: {penerbit}
- Kota Terbit: {kota}
- DOI/URL: {doi_url}
- Halaman: {halaman}

Buatkan format sitasi dalam gaya **{gaya_sitasi}** dengan format berikut:

## 📎 In-Text Citation
(Tampilkan format kutipan dalam teks sesuai gaya sitasi yang dipilih.)

## 📖 Full Reference-List Entry
(Tampilkan format daftar pustaka lengkap sesuai gaya sitasi yang dipilih.)

## ⚠️ Catatan
(Jika ada informasi yang kurang lengkap, berikan saran field mana yang sebaiknya dilengkapi untuk sitasi yang lebih akurat.)

Pastikan format mengikuti standar terbaru dari gaya sitasi yang dipilih."""


# ──────────────────────────────────────────────
# Streamlit Page Configuration
# ──────────────────────────────────────────────

st.set_page_config(
    page_title="Skripsi Tools — Asisten Akademik AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────
# Custom CSS — Premium Dark Theme
# ──────────────────────────────────────────────

st.markdown("""
<style>
    /* ── Import Font ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* ── Global ── */
    .stApp {
        font-family: 'Inter', sans-serif;
    }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0f23 0%, #1a1a3e 100%);
    }
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #e2e8f0;
    }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown li {
        color: #94a3b8;
    }

    /* ── Hero Header ── */
    .hero-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.25);
    }
    .hero-header h1 {
        color: #ffffff;
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    .hero-header p {
        color: rgba(255, 255, 255, 0.85);
        font-size: 1.05rem;
        font-weight: 300;
        margin: 0;
    }

    /* ── Tab Styling ── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0;
        padding: 12px 24px;
        font-weight: 500;
        font-size: 0.95rem;
    }

    /* ── Cards / Result Containers ── */
    .result-card {
        background: linear-gradient(145deg, #f8fafc 0%, #f1f5f9 100%);
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }

    /* ── Buttons ── */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 2rem;
        font-weight: 600;
        font-size: 0.95rem;
        letter-spacing: 0.01em;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.45);
    }
    .stButton > button:active {
        transform: translateY(0);
    }

    /* ── Input Fields ── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 10px;
        border: 1.5px solid #e2e8f0;
        font-family: 'Inter', sans-serif;
        transition: border-color 0.2s ease;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.15);
    }

    /* ── Select Box ── */
    .stSelectbox > div > div {
        border-radius: 10px;
    }

    /* ── Spinner/Loading ── */
    .loading-text {
        text-align: center;
        color: #667eea;
        font-weight: 500;
        animation: pulse 2s ease-in-out infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    /* ── Footer ── */
    .footer {
        text-align: center;
        padding: 2rem 0 1rem 0;
        color: #94a3b8;
        font-size: 0.85rem;
        border-top: 1px solid #e2e8f0;
        margin-top: 3rem;
    }
    .footer a {
        color: #667eea;
        text-decoration: none;
        font-weight: 500;
    }

    /* ── Info Badges ── */
    .engine-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.02em;
    }

    /* ── Disclaimer Box ── */
    .disclaimer-box {
        background: #fffbeb;
        border: 1px solid #fbbf24;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        font-size: 0.88rem;
        color: #92400e;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# Sidebar — Engine Picker
# ──────────────────────────────────────────────

with st.sidebar:
    st.markdown("## ⚙️ Pengaturan Engine")
    st.markdown("---")

    engine = st.radio(
        "Pilih Provider AI:",
        options=["groq", "gemini"],
        format_func=lambda x: {
            "groq": "🚀 Groq (GPT-OSS 120B)",
            "gemini": "✨ Google Gemini Flash",
        }[x],
        index=0,
        help="Kedua engine tersedia gratis. Groq lebih cepat, Gemini lebih stabil.",
    )

    st.markdown("---")
    st.markdown("### 📋 Informasi Engine")

    if engine == "groq":
        st.info(
            "**Groq — GPT-OSS 120B**\n\n"
            "• Model: `openai/gpt-oss-120b`\n"
            "• 120B parameter, ~500 tokens/detik\n"
            "• Free tier: [console.groq.com](https://console.groq.com)"
        )
    else:
        st.info(
            "**Google Gemini 2.5 Flash**\n\n"
            "• Model: `gemini-2.5-flash`\n"
            "• Stabil, reasoning, free tier\n"
            "• Free tier: [aistudio.google.com](https://aistudio.google.com)"
        )

    st.markdown("---")
    st.markdown(
        '<p style="color: #64748b; font-size: 0.8rem; text-align: center;">'
        "Skripsi Tools v1.0.0<br>"
        "Dibuat oleh Imanuel"
        "</p>",
        unsafe_allow_html=True,
    )

# ──────────────────────────────────────────────
# Hero Header
# ──────────────────────────────────────────────

st.markdown(
    """
    <div class="hero-header">
        <h1>🎓 Skripsi Tools</h1>
        <p>Asisten Akademik Berbasis AI — Gratis untuk Mahasiswa Indonesia</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────
# Main Tabs
# ──────────────────────────────────────────────

tab1, tab2, tab3 = st.tabs([
    "📚 Pencarian Referensi",
    "✏️ Parafrase Kalimat",
    "📎 Format Sitasi",
])

# ──────────────────────────────────────────────
# Tab 1 — Pencarian & Ringkasan Referensi
# ──────────────────────────────────────────────

with tab1:
    st.markdown("### 📚 Pencarian & Ringkasan Referensi")
    st.markdown(
        "Masukkan topik atau pertanyaan penelitian Anda, dan AI akan "
        "memberikan daftar referensi, ringkasan, serta kata kunci pencarian lanjutan."
    )

    topik = st.text_area(
        "Topik / Pertanyaan Penelitian:",
        height=120,
        placeholder="Contoh: Perlindungan hukum terhadap pekerja anak di sektor informal menurut UU Ketenagakerjaan",
        key="input_referensi",
    )

    col1, col2 = st.columns([1, 5])
    with col1:
        btn_referensi = st.button("🔍 Cari Referensi", key="btn_referensi", use_container_width=True)

    if btn_referensi:
        if not topik.strip():
            st.warning("⚠️ Silakan masukkan topik penelitian terlebih dahulu.")
        else:
            with st.spinner("🔄 Sedang mencari referensi yang relevan..."):
                prompt = PROMPT_REFERENSI.format(topik=topik.strip())
                start_time = time.time()
                result = call_llm(prompt, engine)
                elapsed = time.time() - start_time

            st.markdown(f"*⏱️ Waktu respons: {elapsed:.1f} detik | Engine: `{engine}`*")
            st.markdown("---")
            st.markdown(result)

            st.markdown(
                '<div class="disclaimer-box">'
                "⚠️ <b>Disclaimer:</b> Hasil ini dihasilkan oleh AI dan mungkin tidak "
                "sepenuhnya akurat. Selalu verifikasi referensi secara mandiri melalui "
                "sumber resmi seperti Google Scholar, Sinta, atau perpustakaan universitas."
                "</div>",
                unsafe_allow_html=True,
            )

# ──────────────────────────────────────────────
# Tab 2 — Parafrase & Perbaikan Kalimat
# ──────────────────────────────────────────────

with tab2:
    st.markdown("### ✏️ Parafrase & Perbaikan Kalimat Akademik")
    st.markdown(
        "Masukkan kalimat atau paragraf yang ingin diparafrase. AI akan memberikan "
        "dua versi: parafrase sederhana dan parafrase akademik."
    )

    teks_parafrase = st.text_area(
        "Teks yang ingin diparafrase:",
        height=150,
        placeholder="Tempel kalimat atau paragraf yang ingin diparafrase di sini...",
        key="input_parafrase",
    )

    col1, col2 = st.columns([1, 5])
    with col1:
        btn_parafrase = st.button("✏️ Parafrase", key="btn_parafrase", use_container_width=True)

    if btn_parafrase:
        if not teks_parafrase.strip():
            st.warning("⚠️ Silakan masukkan teks yang ingin diparafrase.")
        else:
            with st.spinner("🔄 Sedang memproses parafrase..."):
                prompt = PROMPT_PARAFRASE.format(teks=teks_parafrase.strip())
                start_time = time.time()
                result = call_llm(prompt, engine)
                elapsed = time.time() - start_time

            st.markdown(f"*⏱️ Waktu respons: {elapsed:.1f} detik | Engine: `{engine}`*")
            st.markdown("---")
            st.markdown(result)

            st.markdown(
                '<div class="disclaimer-box">'
                "⚠️ <b>Disclaimer:</b> Hasil parafrase dihasilkan oleh AI. "
                "Pastikan untuk memeriksa kembali bahwa makna asli tetap "
                "terjaga dan tidak ada reproduksi kalimat secara verbatim."
                "</div>",
                unsafe_allow_html=True,
            )

# ──────────────────────────────────────────────
# Tab 3 — Format & Cek Sitasi
# ──────────────────────────────────────────────

with tab3:
    st.markdown("### 📎 Format & Cek Sitasi")
    st.markdown(
        "Isi informasi sumber di bawah ini. AI akan memformat sitasi sesuai "
        "gaya yang Anda pilih."
    )

    # Citation style selector
    gaya_sitasi = st.selectbox(
        "Gaya Sitasi:",
        options=["APA 7th Edition", "Chicago 17th Edition"],
        key="gaya_sitasi",
    )

    st.markdown("#### 📝 Informasi Sumber")

    col_a, col_b = st.columns(2)
    with col_a:
        judul = st.text_input("Judul *", placeholder="Judul buku, artikel, atau peraturan", key="sitasi_judul")
        penulis = st.text_input("Penulis", placeholder="Nama Belakang, Nama Depan", key="sitasi_penulis")
        tahun = st.text_input("Tahun Terbit", placeholder="2024", key="sitasi_tahun")
        penerbit = st.text_input("Penerbit / Nama Jurnal", placeholder="Nama penerbit atau jurnal", key="sitasi_penerbit")

    with col_b:
        kota = st.text_input("Kota Terbit", placeholder="Jakarta", key="sitasi_kota")
        doi_url = st.text_input("DOI / URL", placeholder="https://doi.org/... atau URL", key="sitasi_doi")
        halaman = st.text_input("Halaman", placeholder="12-34", key="sitasi_halaman")

    st.markdown("")
    col1, col2 = st.columns([1, 5])
    with col1:
        btn_sitasi = st.button("📎 Format Sitasi", key="btn_sitasi", use_container_width=True)

    if btn_sitasi:
        if not judul.strip():
            st.warning("⚠️ Judul wajib diisi (field minimum yang diperlukan).")
        else:
            with st.spinner("🔄 Sedang memformat sitasi..."):
                prompt = PROMPT_SITASI.format(
                    judul=judul.strip() or "(tidak diisi)",
                    penulis=penulis.strip() or "(tidak diisi)",
                    tahun=tahun.strip() or "(tidak diisi)",
                    penerbit=penerbit.strip() or "(tidak diisi)",
                    kota=kota.strip() or "(tidak diisi)",
                    doi_url=doi_url.strip() or "(tidak diisi)",
                    halaman=halaman.strip() or "(tidak diisi)",
                    gaya_sitasi=gaya_sitasi,
                )
                start_time = time.time()
                result = call_llm(prompt, engine)
                elapsed = time.time() - start_time

            st.markdown(f"*⏱️ Waktu respons: {elapsed:.1f} detik | Engine: `{engine}`*")
            st.markdown("---")
            st.markdown(result)

# ──────────────────────────────────────────────
# Footer
# ──────────────────────────────────────────────

st.markdown(
    """
    <div class="footer">
        <p>
            🎓 <b>Skripsi Tools</b> v1.0.0 — Dibuat oleh Imanuel<br>
            Didukung oleh <a href="https://console.groq.com" target="_blank">Groq</a> &
            <a href="https://aistudio.google.com" target="_blank">Google Gemini</a><br>
            Aplikasi ini gratis dan bersifat open-source.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
