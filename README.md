# ☕ Jahis Coffee — AI Chatbot & Feedback Analysis Service

Layanan API berbasis **FastAPI** dan **Google Gemini API** untuk mendukung fitur *chatbot* serta analisis sentimen dan ringkasan umpan balik (*feedback*) pelanggan pada sistem pemesanan online **Jahis Coffee** (Capstone Project **Asah 2026 led by Dicoding supported by GoTo** — Tim **A26-CS269**).

- **Live API Docs (Swagger UI):** https://jahis-coffee-chatbot.vercel.app/docs
- **Frontend Web App:** https://jahis-coffe-frontend.vercel.app/
- **Repositori Forecasting ML:** https://github.com/A26-CS269/jahis-coffee-forecasting
- **Repositori Full-Stack:** https://github.com/A26-CS269/Jahis_Coffe_fullstack

---

## ✨ Fitur Utama

- **Klasifikasi Sentimen Otomatis:** Menganalisis ulasan/feedback yang diinput pelanggan (Positif, Netral, Negatif).
- **Ekstraksi Keluhan & Pujian:** Mengidentifikasi poin masukan spesifik per menu atau layanan.
- **Ringkasan & Rekomendasi Perbaikan:** Menghasilkan rangkuman *actionable* untuk membantu pengelola Jahis Coffee meningkatkan kualitas layanan.
- **RESTful API Serving:** Terintegrasi dengan layanan *frontend* dan terdokumentasi otomatis menggunakan Swagger UI (`/docs`).

---

## 🛠️ Tech Stack

- **Bahasa Pemrograman:** Python 3.x
- **Framework API:** FastAPI + Uvicorn
- **LLM / Generative AI:** Google Gemini API (`google-generativeai`)
- **Deployment:** Vercel (Serverless Python)

---

## 📁 Struktur Direktori

*(Sesuaikan dengan isi repo aktual kamu)*

```text
jahis-coffee-chatbot/
├── api/                  # Entrypoint serverless untuk Vercel
├── app/                  # Logika utama FastAPI, router, dan integrasi Gemini API
├── requirements.txt      # Daftar dependensi Python
├── vercel.json           # Konfigurasi deployment Vercel
├── .env.example          # Contoh variabel lingkungan (tanpa API key asli)
└── README.md             # Dokumentasi proyek
