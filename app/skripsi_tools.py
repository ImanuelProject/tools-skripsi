#!/usr/bin/env python3
"""
Skripsi Tools — CLI Version
Aplikasi terminal untuk membantu mahasiswa Indonesia dalam penyusunan skripsi.

Fitur:
  1. Pencarian & Ringkasan Referensi
  2. Parafrase & Perbaikan Kalimat Akademik
  3. Format & Cek Sitasi (APA 7th / Chicago 17th)

Cara pakai:
  export GROQ_API_KEY="gsk_..."        # atau
  export GEMINI_API_KEY="AIza..."
  python skripsi_tools.py
"""

import os
import sys
import time

# ──────────────────────────────────────────────
# ANSI Colors (untuk terminal yang mendukung)
# ──────────────────────────────────────────────

class Colors:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"


def cprint(text: str, color: str = ""):
    """Print dengan warna terminal."""
    print(f"{color}{text}{Colors.RESET}")


# ──────────────────────────────────────────────
# LLM Abstraction Layer
# ──────────────────────────────────────────────

def get_api_key(provider: str) -> str:
    """Ambil API key dari environment variable."""
    key_name = f"{provider.upper()}_API_KEY"
    return os.environ.get(key_name, "")


def call_llm(prompt: str, engine: str) -> str:
    """Panggil LLM berdasarkan engine yang dipilih."""
    if engine == "groq":
        return _call_groq(prompt)
    elif engine == "gemini":
        return _call_gemini(prompt)
    else:
        return f"❌ Engine '{engine}' tidak dikenali."


def _call_groq(prompt: str) -> str:
    """Panggil Groq API menggunakan model llama3-70b-8192."""
    api_key = get_api_key("groq")
    if not api_key:
        return (
            "❌ GROQ_API_KEY belum dikonfigurasi.\n"
            "Daftar gratis di: https://console.groq.com\n"
            "Kemudian jalankan: export GROQ_API_KEY='gsk_...'"
        )
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="llama3-70b-8192",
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
        return f"❌ Gagal menghubungi Groq API: {e}"


def _call_gemini(prompt: str) -> str:
    """Panggil Google Gemini API menggunakan model gemini-1.5-flash."""
    api_key = get_api_key("gemini")
    if not api_key:
        return (
            "❌ GEMINI_API_KEY belum dikonfigurasi.\n"
            "Daftar gratis di: https://aistudio.google.com\n"
            "Kemudian jalankan: export GEMINI_API_KEY='AIza...'"
        )
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")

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
        return f"❌ Gagal menghubungi Gemini API: {e}"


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
(Parafrase langsung dengan bahasa yang lebih mudah dibaca, tetapi tetap formal.)

## (B) Parafrase Akademik
(Parafrase dengan pengayaan diksi ilmiah, struktur kalimat yang lebih kompleks, dan terminologi akademis yang tepat.)

## 📋 Catatan Perubahan
(Jelaskan secara singkat perubahan utama yang dilakukan pada masing-masing versi.)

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
(Jika ada informasi yang kurang lengkap, berikan saran field mana yang sebaiknya dilengkapi.)

Pastikan format mengikuti standar terbaru dari gaya sitasi yang dipilih."""


# ──────────────────────────────────────────────
# CLI Interface
# ──────────────────────────────────────────────

def print_banner():
    """Tampilkan banner aplikasi."""
    banner = f"""
{Colors.BOLD}{Colors.CYAN}
╔══════════════════════════════════════════════════════╗
║                                                      ║
║   🎓  SKRIPSI TOOLS  v1.0.0                         ║
║   Asisten Akademik Berbasis AI                       ║
║   Gratis untuk Mahasiswa Indonesia                   ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
{Colors.RESET}"""
    print(banner)


def select_engine() -> str:
    """Pilih engine AI."""
    cprint("\n⚙️  Pilih Engine AI:", Colors.BOLD)
    cprint("  [1] 🚀 Groq (Llama 3 70B) — Respons cepat", Colors.CYAN)
    cprint("  [2] ✨ Google Gemini Flash — Stabil & akurat", Colors.CYAN)

    while True:
        choice = input(f"\n{Colors.YELLOW}Pilihan (1/2): {Colors.RESET}").strip()
        if choice == "1":
            cprint("✅ Engine: Groq (Llama 3 70B)", Colors.GREEN)
            return "groq"
        elif choice == "2":
            cprint("✅ Engine: Google Gemini Flash", Colors.GREEN)
            return "gemini"
        else:
            cprint("❌ Pilihan tidak valid. Masukkan 1 atau 2.", Colors.RED)


def show_menu():
    """Tampilkan menu utama."""
    cprint("\n" + "═" * 50, Colors.DIM)
    cprint("📋 MENU UTAMA", Colors.BOLD)
    cprint("═" * 50, Colors.DIM)
    cprint("  [1] 📚 Pencarian & Ringkasan Referensi", Colors.CYAN)
    cprint("  [2] ✏️  Parafrase & Perbaikan Kalimat", Colors.CYAN)
    cprint("  [3] 📎 Format & Cek Sitasi", Colors.CYAN)
    cprint("  [4] ⚙️  Ganti Engine AI", Colors.CYAN)
    cprint("  [0] 🚪 Keluar", Colors.CYAN)
    cprint("═" * 50, Colors.DIM)


def fitur_referensi(engine: str):
    """Fitur 1: Pencarian & Ringkasan Referensi."""
    cprint("\n📚 PENCARIAN & RINGKASAN REFERENSI", Colors.BOLD + Colors.BLUE)
    cprint("-" * 40, Colors.DIM)

    topik = input(
        f"\n{Colors.YELLOW}Masukkan topik/pertanyaan penelitian:{Colors.RESET}\n> "
    ).strip()

    if not topik:
        cprint("⚠️  Topik tidak boleh kosong.", Colors.YELLOW)
        return

    cprint("\n🔄 Sedang mencari referensi...", Colors.DIM)
    prompt = PROMPT_REFERENSI.format(topik=topik)
    start = time.time()
    result = call_llm(prompt, engine)
    elapsed = time.time() - start

    cprint(f"\n⏱️  Waktu respons: {elapsed:.1f} detik | Engine: {engine}", Colors.DIM)
    cprint("-" * 50, Colors.DIM)
    print(f"\n{result}")
    cprint(
        "\n⚠️  Disclaimer: Hasil ini dihasilkan oleh AI. "
        "Selalu verifikasi referensi secara mandiri.",
        Colors.YELLOW,
    )


def fitur_parafrase(engine: str):
    """Fitur 2: Parafrase & Perbaikan Kalimat."""
    cprint("\n✏️  PARAFRASE & PERBAIKAN KALIMAT", Colors.BOLD + Colors.BLUE)
    cprint("-" * 40, Colors.DIM)

    cprint(f"\n{Colors.YELLOW}Masukkan teks yang ingin diparafrase (ketik END di baris baru untuk selesai):{Colors.RESET}")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    teks = "\n".join(lines).strip()
    if not teks:
        cprint("⚠️  Teks tidak boleh kosong.", Colors.YELLOW)
        return

    cprint("\n🔄 Sedang memproses parafrase...", Colors.DIM)
    prompt = PROMPT_PARAFRASE.format(teks=teks)
    start = time.time()
    result = call_llm(prompt, engine)
    elapsed = time.time() - start

    cprint(f"\n⏱️  Waktu respons: {elapsed:.1f} detik | Engine: {engine}", Colors.DIM)
    cprint("-" * 50, Colors.DIM)
    print(f"\n{result}")


def fitur_sitasi(engine: str):
    """Fitur 3: Format & Cek Sitasi."""
    cprint("\n📎 FORMAT & CEK SITASI", Colors.BOLD + Colors.BLUE)
    cprint("-" * 40, Colors.DIM)

    # Pilih gaya sitasi
    cprint("\nPilih gaya sitasi:", Colors.BOLD)
    cprint("  [1] APA 7th Edition", Colors.CYAN)
    cprint("  [2] Chicago 17th Edition", Colors.CYAN)

    while True:
        choice = input(f"{Colors.YELLOW}Pilihan (1/2): {Colors.RESET}").strip()
        if choice == "1":
            gaya = "APA 7th Edition"
            break
        elif choice == "2":
            gaya = "Chicago 17th Edition"
            break
        else:
            cprint("❌ Pilihan tidak valid.", Colors.RED)

    cprint(f"\n📝 Isi informasi sumber (kosongkan jika tidak tersedia):", Colors.BOLD)

    judul = input(f"  Judul *: ").strip()
    if not judul:
        cprint("⚠️  Judul wajib diisi.", Colors.YELLOW)
        return

    penulis = input(f"  Penulis: ").strip()
    tahun = input(f"  Tahun Terbit: ").strip()
    penerbit = input(f"  Penerbit/Jurnal: ").strip()
    kota = input(f"  Kota Terbit: ").strip()
    doi_url = input(f"  DOI/URL: ").strip()
    halaman = input(f"  Halaman: ").strip()

    cprint("\n🔄 Sedang memformat sitasi...", Colors.DIM)
    prompt = PROMPT_SITASI.format(
        judul=judul or "(tidak diisi)",
        penulis=penulis or "(tidak diisi)",
        tahun=tahun or "(tidak diisi)",
        penerbit=penerbit or "(tidak diisi)",
        kota=kota or "(tidak diisi)",
        doi_url=doi_url or "(tidak diisi)",
        halaman=halaman or "(tidak diisi)",
        gaya_sitasi=gaya,
    )
    start = time.time()
    result = call_llm(prompt, engine)
    elapsed = time.time() - start

    cprint(f"\n⏱️  Waktu respons: {elapsed:.1f} detik | Engine: {engine}", Colors.DIM)
    cprint("-" * 50, Colors.DIM)
    print(f"\n{result}")


def main():
    """Entry point CLI."""
    print_banner()
    engine = select_engine()

    while True:
        show_menu()
        choice = input(f"\n{Colors.YELLOW}Pilih menu (0-4): {Colors.RESET}").strip()

        if choice == "1":
            fitur_referensi(engine)
        elif choice == "2":
            fitur_parafrase(engine)
        elif choice == "3":
            fitur_sitasi(engine)
        elif choice == "4":
            engine = select_engine()
        elif choice == "0":
            cprint("\n👋 Terima kasih telah menggunakan Skripsi Tools. Semangat skripsinya! 🎓\n", Colors.GREEN)
            sys.exit(0)
        else:
            cprint("❌ Pilihan tidak valid. Masukkan angka 0-4.", Colors.RED)

        input(f"\n{Colors.DIM}Tekan Enter untuk kembali ke menu...{Colors.RESET}")


if __name__ == "__main__":
    main()
