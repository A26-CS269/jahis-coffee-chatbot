# ☕ Jahis Coffee — AI Chatbot & Knowledge Assistant

Layanan API dan antarmuka *chatbot* berbasis **FastAPI** dan **Google Gemini API** untuk mendukung asisten virtual pelanggan serta tanya jawab seputar menu dan layanan **Jahis Coffee** (Capstone Project **Asah 2026 led by Dicoding supported by GoTo** — Tim **A26-CS269**).

- **Live API Docs (Swagger UI):** https://jahis-coffee-chatbot.vercel.app/docs
- **Frontend Web App:** https://jahis-coffe-frontend.vercel.app/
- **Repositori Forecasting ML:** https://github.com/A26-CS269/jahis-coffee-forecasting
- **Repositori Full-Stack:** https://github.com/A26-CS269/Jahis_Coffe_fullstack
- **Repositori Data Analysis:** https://github.com/A26-CS269/JahisCoffee-DataAnalysis

---

## ✨ Fitur Utama

- **Asisten Virtual Berbasis Knowledge Base:** Menjawab pertanyaan pelanggan seputar menu, harga, dan informasi kafe menggunakan referensi dari `data/coffee_knowledge.txt`.
- **Integrasi LLM (Google Gemini API):** Menghasilkan respons percakapan yang natural dan relevan sesuai konteks Jahis Coffee.
- **Antarmuka Chat Interaktif:** Dilengkapi halaman web sederhana (`app/index.html`, `app/chat.js`, `app/chat.ts`) untuk pengujian percakapan secara langsung.
- **RESTful API Serving:** Layanan *backend* berbasis FastAPI yang terdokumentasi otomatis melalui Swagger UI (`/docs`) dan terintegrasi dengan aplikasi *frontend* utama.

---

## 🛠️ Tech Stack

- **Bahasa Pemrograman:** Python 3.x, JavaScript / TypeScript, HTML
- **Framework API:** FastAPI + Uvicorn
- **LLM / Generative AI:** Google Gemini API
- **Deployment:** Vercel

---

## 📁 Struktur Direktori

```text
jahis-coffee-chatbot/
├── app/
│   ├── main.py              # Entrypoint FastAPI & integrasi Gemini API
│   ├── index.html           # Antarmuka web chatbot
│   ├── chat.js              # Logika interaksi chat (JavaScript)
│   ├── chat.ts              # Sumber logika interaksi chat (TypeScript)
│   └── logo.png             # Aset logo Jahis Coffee
├── data/
│   └── coffee_knowledge.txt # Basis pengetahuan (menu & info Jahis Coffee)
├── .env.example             # Template variabel lingkungan (tanpa API key asli)
├── .gitignore               # Daftar file yang diabaikan Git
├── requirements.txt         # Daftar dependensi Python
└── vercel.json              # Konfigurasi deployment Vercel
