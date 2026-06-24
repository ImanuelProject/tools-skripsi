# Product Requirements Document (PRD)
## Skripsi Tools — AI-Powered Academic Assistant

| | |
|---|---|
| **Versi** | 1.0.0 |
| **Tanggal** | 24 Juni 2026 |
| **Status** | Draft |
| **Penulis** | Imanuel |
| **Platform** | Streamlit Web App / Python CLI |

---

## 1. Ringkasan Produk

**Skripsi Tools** adalah aplikasi asisten akademik berbasis AI yang dirancang untuk membantu mahasiswa Indonesia — khususnya mahasiswa hukum — dalam proses penyusunan skripsi. Aplikasi ini menyediakan tiga fitur utama: pencarian dan ringkasan referensi, parafrase kalimat akademik, serta pemformatan sitasi standar internasional.

Aplikasi tersedia dalam dua mode:
- **CLI** (`skripsi_tools.py`) — dijalankan di terminal lokal.
- **Web App** (`app.py`) — di-deploy di Streamlit Community Cloud, dapat diakses melalui browser tanpa instalasi.

---

## 2. Latar Belakang & Masalah

Mahasiswa yang sedang menyusun skripsi menghadapi beberapa tantangan berulang:

1. **Pencarian referensi** memakan waktu lama dan sering tidak terarah.
2. **Plagiarisme** — mahasiswa kesulitan mem-parafrase kutipan dengan tepat tanpa mengubah makna.
3. **Kesalahan sitasi** — format APA dan Chicago memiliki aturan ketat yang mudah keliru.
4. **Keterbatasan biaya** — solusi AI berbayar (seperti ChatGPT Plus, Grammarly Premium) tidak terjangkau bagi sebagian mahasiswa.

Skripsi Tools hadir sebagai solusi gratis yang memanfaatkan API tier gratis dari **Groq** (Llama 3 70B) dan **Google Gemini Flash**, sehingga dapat digunakan tanpa biaya berlangganan.

---

## 3. Tujuan & Sasaran

### Tujuan Utama
Menyederhanakan dan mempercepat tiga tugas repetitif dalam proses penulisan skripsi.

### Sasaran Terukur

| Sasaran | Target |
|---|---|
| Waktu pencarian referensi awal | Berkurang dari ~30 menit menjadi < 3 menit |
| Akurasi format sitasi APA/Chicago | ≥ 90% sesuai standar |
| Kemudahan penggunaan (tanpa instalasi) | Dapat diakses via browser langsung |
| Biaya untuk pengguna akhir | Rp 0 (gratis sepenuhnya) |

---

## 4. Target Pengguna

**Pengguna Utama:** Mahasiswa S1 hukum yang sedang mengerjakan skripsi di perguruan tinggi Indonesia.

**Karakteristik Pengguna:**
- Familiar dengan penggunaan browser dan aplikasi web dasar.
- Memiliki topik penelitian yang sudah ditentukan (tidak dalam tahap eksplorasi awal).
- Memiliki akses internet, namun tidak selalu memiliki dana untuk tools premium.
- Menulis dalam Bahasa Indonesia dengan standar akademis formal.

**Pengguna Sekunder:** Mahasiswa S1 dari jurusan lain, mahasiswa S2, atau peneliti yang membutuhkan bantuan serupa.

---

## 5. Fitur & Persyaratan Fungsional

### 5.1 Fitur 1 — Pencarian & Ringkasan Referensi

**Deskripsi:** Pengguna memasukkan topik atau pertanyaan penelitian, sistem menghasilkan daftar referensi yang relevan beserta ringkasan dan kata kunci pencarian lanjutan.

**Input:** Teks bebas berupa topik atau pertanyaan penelitian (Bahasa Indonesia).

**Output:**
- Daftar referensi yang disarankan (buku, jurnal, peraturan perundang-undangan) beserta keterangan singkat.
- Ringkasan pokok pikiran yang relevan dengan topik.
- Kata kunci tambahan untuk pencarian di Google Scholar dan Sinta.

**Kriteria Penerimaan:**
- Output selalu dalam Bahasa Indonesia formal dan akademis.
- Sistem merespons dalam waktu < 15 detik.
- Output mencakup minimal 3 referensi yang relevan.

---

### 5.2 Fitur 2 — Parafrase & Perbaikan Kalimat Akademik

**Deskripsi:** Pengguna memasukkan kalimat atau paragraf, sistem menghasilkan dua versi parafrase untuk membantu menghindari plagiarisme sekaligus meningkatkan kualitas bahasa akademis.

**Input:** Teks bebas (kalimat atau paragraf, Bahasa Indonesia).

**Output:**
- **(A) Parafrase Sederhana** — parafrase langsung dengan struktur lebih mudah dibaca.
- **(B) Parafrase Akademik** — parafrase dengan pengayaan diksi dan kalimat ilmiah.
- Catatan singkat perubahan yang dilakukan.

**Kriteria Penerimaan:**
- Makna orisinal teks tidak berubah secara signifikan.
- Tidak ada reproduksi kalimat asli secara verbatim (> 5 kata berurutan).
- Sistem merespons dalam waktu < 15 detik.

---

### 5.3 Fitur 3 — Format & Cek Sitasi

**Deskripsi:** Pengguna mengisi form dengan informasi sumber (judul, penulis, tahun, dll.), sistem menghasilkan sitasi lengkap sesuai gaya yang dipilih.

**Input:** Form berisi field: Judul, Penulis, Tahun Terbit, Penerbit/Jurnal, Kota Terbit, DOI/URL, Halaman.

**Gaya Sitasi yang Didukung:**
- APA 7th Edition
- Chicago 17th Edition

**Output:**
- Format *in-text citation*.
- Format *full reference-list entry*.
- Catatan jika ada informasi yang kurang lengkap.

**Kriteria Penerimaan:**
- Format sitasi mengikuti standar APA 7th / Chicago 17th yang berlaku.
- Sistem memberikan peringatan jika field wajib (minimal judul) tidak diisi.
- Sistem tetap menghasilkan output meski beberapa field dikosongkan.

---

### 5.4 Fitur Engine — Pilih Provider AI

**Deskripsi:** Pengguna dapat memilih antara dua engine AI gratis: Groq atau Google Gemini.

| Engine | Model | Keterangan |
|---|---|---|
| Groq | `llama3-70b-8192` | Respons cepat, free tier tersedia di console.groq.com |
| Google Gemini | `gemini-1.5-flash` | Free tier tersedia di aistudio.google.com |

**Kriteria Penerimaan:**
- Pengguna dapat mengganti engine kapan saja tanpa kehilangan sesi.
- Jika API key tidak valid atau kosong, sistem menampilkan pesan error yang jelas beserta tautan untuk mendaftar.

---

## 6. Persyaratan Non-Fungsional

| Kategori | Persyaratan |
|---|---|
| **Performa** | Respons AI ≤ 15 detik pada koneksi normal |
| **Ketersediaan** | Mengikuti uptime Streamlit Community Cloud (target ≥ 99%) |
| **Keamanan** | API key disimpan di Streamlit Secrets, tidak di-hardcode dalam kode |
| **Kompatibilitas** | Berjalan di browser modern (Chrome, Firefox, Edge, Safari) |
| **Bahasa** | Antarmuka dan output dalam Bahasa Indonesia |
| **Aksesibilitas** | Dapat digunakan tanpa instalasi (versi web) |
| **Biaya** | Rp 0 untuk pengguna akhir; hosting gratis via Streamlit Community Cloud |

---

## 7. Arsitektur & Stack Teknologi

```
┌─────────────────────────────────┐
│         Pengguna (Browser)      │
└────────────────┬────────────────┘
                 │ HTTPS
┌────────────────▼────────────────┐
│     Streamlit Community Cloud   │
│          (app.py)               │
│                                 │
│  ┌──────────┐  ┌─────────────┐  │
│  │  Tab UI  │  │  Sidebar    │  │
│  │ Referensi│  │ Engine Pick │  │
│  │ Parafrase│  └──────┬──────┘  │
│  │ Sitasi   │         │         │
│  └────┬─────┘         │         │
└───────┼───────────────┼─────────┘
        │               │
   ┌────▼───────────────▼────┐
   │      LLM Abstraction    │
   │       call_llm()        │
   └────┬────────────────┬───┘
        │                │
┌───────▼──────┐  ┌──────▼────────┐
│  Groq API    │  │ Gemini API    │
│ (llama3-70b) │  │ (flash-1.5)  │
└──────────────┘  └───────────────┘
```

**Dependensi:**

| Package | Versi Minimum | Fungsi |
|---|---|---|
| `streamlit` | 1.35.0 | Framework web UI |
| `groq` | 0.9.0 | Client Groq API |
| `google-generativeai` | 0.7.0 | Client Gemini API |

---

## 8. Struktur Repositori

```
skripsi-tools/
├── app.py                  # Aplikasi Streamlit (web)
├── skripsi_tools.py        # Aplikasi CLI (terminal)
├── requirements.txt        # Dependensi Python
├── .streamlit/
│   └── secrets.toml        # API keys (tidak di-commit ke Git)
└── README.md               # Panduan instalasi & penggunaan
```

---

## 9. Panduan Deploy

### Streamlit Community Cloud (Gratis)

1. Push kode ke repositori GitHub (boleh private).
2. Buka [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Pilih repositori, branch, dan set **Main file path** ke `app.py`.
4. Klik **Deploy**.
5. Masuk ke **Settings → Secrets**, tambahkan:

```toml
GROQ_API_KEY = "gsk_..."
GEMINI_API_KEY = "AIza..."
```

### Lokal (CLI)

```bash
pip install groq google-generativeai
export GROQ_API_KEY="gsk_..."
export GEMINI_API_KEY="AIza..."
python skripsi_tools.py
```

---

## 10. Risiko & Mitigasi

| Risiko | Tingkat | Mitigasi |
|---|---|---|
| Groq / Gemini mengubah kebijakan free tier | Sedang | Desain modular memudahkan penambahan provider baru |
| Kualitas output AI tidak akurat untuk sumber hukum spesifik | Sedang | Output disertai disclaimer untuk verifikasi mandiri |
| API key pengguna terekspos | Tinggi | Wajib menggunakan Streamlit Secrets; README memperingatkan untuk tidak hardcode |
| Rate limit API gratis tercapai | Rendah | Tampilkan pesan error yang jelas dengan saran untuk mencoba engine lain |
| Ketergantungan pada koneksi internet | Rendah | Informasikan pengguna bahwa aplikasi membutuhkan internet aktif |

---

## 11. Roadmap Pengembangan

### v1.0 — MVP (Sekarang)
- [x] Fitur pencarian & ringkasan referensi
- [x] Fitur parafrase & perbaikan kalimat
- [x] Fitur format sitasi APA / Chicago
- [x] Dukungan engine Groq dan Gemini
- [x] Versi CLI dan Web (Streamlit)

### v1.1 — Peningkatan Output
- [ ] Ekspor hasil ke file `.txt` atau `.docx`
- [ ] Riwayat hasil dalam sesi (session history)
- [ ] Dukungan upload teks dari file `.pdf` atau `.docx`

### v1.2 — Fitur Lanjutan
- [ ] Mode "Konsultan Skripsi" — chatbot multi-turn untuk diskusi penelitian
- [ ] Pembuatan outline bab otomatis berdasarkan judul skripsi
- [ ] Integrasi pencarian jurnal langsung ke Sinta / Google Scholar API

### v2.0 — Platform
- [ ] Autentikasi pengguna (simpan riwayat lintas sesi)
- [ ] Dashboard progres penulisan skripsi
- [ ] Dukungan multi-pengguna (untuk lab atau kelas)

---

## 12. Glosarium

| Istilah | Definisi |
|---|---|
| **LLM** | Large Language Model — model AI yang digunakan sebagai engine |
| **Groq** | Platform cloud yang menyediakan inferensi LLM sangat cepat dengan free tier |
| **Gemini Flash** | Model AI ringan dari Google, tersedia gratis melalui AI Studio |
| **Streamlit** | Framework Python untuk membuat web app data science / AI dengan cepat |
| **Streamlit Community Cloud** | Layanan hosting gratis untuk aplikasi Streamlit |
| **APA** | American Psychological Association — gaya sitasi standar akademik |
| **Chicago** | Gaya sitasi Chicago Manual of Style edisi ke-17 |
| **Sinta** | Science and Technology Index — portal jurnal ilmiah nasional Indonesia |
| **Parafrase** | Penyampaian ulang suatu teks dengan kata-kata sendiri tanpa mengubah makna |

---

*Dokumen ini bersifat living document dan akan diperbarui seiring perkembangan produk.*
