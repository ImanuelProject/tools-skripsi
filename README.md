# 🎓 Skripsi Tools — AI-Powered Academic Assistant

> Asisten akademik berbasis AI yang **gratis** untuk mahasiswa Indonesia — khususnya mahasiswa hukum — dalam proses penyusunan skripsi.

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-red?style=flat-square&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Fitur

| # | Fitur | Deskripsi |
|---|---|---|
| 1 | 📚 **Pencarian Referensi** | Cari dan ringkas referensi berdasarkan topik penelitian |
| 2 | ✏️ **Parafrase Kalimat** | Parafrase teks menjadi versi sederhana dan akademik |
| 3 | 📎 **Format Sitasi** | Format sitasi APA 7th / Chicago 17th otomatis |

**Engine AI yang Didukung:**
- 🚀 **Groq** (GPT-OSS 120B) — Respons cepat, gratis di [console.groq.com](https://console.groq.com)
- ✨ **Google Gemini Flash** — Stabil & akurat, gratis di [aistudio.google.com](https://aistudio.google.com)

---

## 🚀 Cara Instalasi & Menjalankan

### Prasyarat

- Python 3.9 atau lebih baru
- API key dari [Groq](https://console.groq.com) dan/atau [Google Gemini](https://aistudio.google.com)

### 1. Clone / Download

```bash
cd parafrase/app
```

### 2. Install Dependensi

```bash
pip install -r requirements.txt
```

### 3. Konfigurasi API Key

**Untuk Web App (Streamlit):**

Edit file `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "gsk_YOUR_API_KEY_HERE"
GEMINI_API_KEY = "AIzaYOUR_API_KEY_HERE"
```

**Untuk CLI:**

```bash
# Windows (PowerShell)
$env:GROQ_API_KEY = "gsk_..."
$env:GEMINI_API_KEY = "AIza..."

# Linux / macOS
export GROQ_API_KEY="gsk_..."
export GEMINI_API_KEY="AIza..."
```

### 4. Jalankan Aplikasi

**Web App (Streamlit):**

```bash
streamlit run app.py
```

**CLI (Terminal):**

```bash
python skripsi_tools.py
```

---

## 📁 Struktur Proyek

```
app/
├── app.py                  # Aplikasi Streamlit (web)
├── skripsi_tools.py        # Aplikasi CLI (terminal)
├── requirements.txt        # Dependensi Python
├── .streamlit/
│   └── secrets.toml        # API keys (JANGAN di-commit!)
├── .gitignore              # Exclude secrets & cache
└── README.md               # Panduan ini
```

---

## 🌐 Deploy ke Streamlit Community Cloud

1. Push kode ke repositori GitHub (boleh private).
2. Buka [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Pilih repositori, branch, dan set **Main file path** ke `app.py`.
4. Klik **Deploy**.
5. Masuk ke **Settings → Secrets**, tambahkan:

```toml
GROQ_API_KEY = "gsk_..."
GEMINI_API_KEY = "AIza..."
```

---

## ⚠️ Catatan Penting

- **Jangan hardcode API key** di dalam kode. Selalu gunakan Streamlit Secrets atau environment variable.
- **Jangan commit file `secrets.toml`** ke Git (sudah ditambahkan di `.gitignore`).
- Hasil AI bersifat **saran** — selalu verifikasi referensi dan sitasi secara mandiri.
- Aplikasi membutuhkan **koneksi internet** yang aktif.

---

## 📜 Lisensi

MIT License — Silakan gunakan dan modifikasi untuk kebutuhan akademik Anda.

---

<p align="center">
  <b>Dibuat dengan ❤️ oleh Imanuel</b><br>
  <i>Skripsi Tools v1.0.0</i>
</p>
