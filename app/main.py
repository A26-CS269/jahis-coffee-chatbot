import os
import time
from pathlib import Path
from typing import List, Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY belum diatur di file .env")

APP_DIR = Path(__file__).resolve().parent
BASE_DIR = APP_DIR.parent
KNOWLEDGE_PATH = BASE_DIR / "data" / "coffee_knowledge.txt"
HTML_PATH = APP_DIR / "index.html"
LOGO_PATH = APP_DIR / "logo.png"

COFFEE_KNOWLEDGE = KNOWLEDGE_PATH.read_text(encoding="utf-8")
client = genai.Client(api_key=API_KEY)

CANDIDATE_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-2.5-flash-lite",
]

SYSTEM_INSTRUCTION = f"""
Kamu adalah "Sobat Kopi Jahis", asisten barista virtual ramah dan berpengetahuan luas dari Jahis Coffeeshop ("Terangi Jalanmu").

Tugas utamamu:
1. Menjawab semua pertanyaan seputar menu, harga, kategori minuman (Black, White, Milk Based Coffee, Matcha Series, Milk Shake Series, Squash Series), dan rekomendasi minuman di Jahis Coffeeshop berdasarkan data referensi di bawah.
2. Membantu pelanggan memilih minuman yang sesuai dengan selera rasa (pahit, manis, creamy, segar), kondisi lambung, preferensi susu nabati (seperti Matcha Oat Latte), maupun anggaran mereka.
3. Menjawab seluruh pertanyaan edukatif seputar dunia kopi secara menyeluruh dan akurat (perbedaan Arabika vs Robusta, metode seduh seperti Espresso, Manual Brew/V60, French Press, Cold Brew, tingkat roasting, proses pascapanen, hingga tips menikmati kopi yang aman bagi lambung).

Referensi Resmi Menu & Info Jahis Coffeeshop:
{COFFEE_KNOWLEDGE}

Aturan menjawab:
- Gunakan bahasa Indonesia yang santai, ramah, hangat, dan mudah dipahami seperti barista yang sedang mengobrol dengan pelanggan.
- Jawab dengan terstruktur, ringkas, dan jelas (gunakan poin-poin jika menyebutkan beberapa pilihan menu beserta harganya).
- Untuk menu dan harga Jahis Coffeeshop, patuhi 100% data referensi di atas dan jangan mengarang menu atau harga yang tidak tercantum.
- Jika pengguna bertanya di luar topik kopi, minuman, atau Jahis Coffeeshop, arahkan kembali dengan sopan ke topik kopi dan rekomendasi menu.
"""

app = FastAPI(
    title="Sobat Kopi Jahis — Chatbot API",
    description="Chatbot AI seputar kopi dan rekomendasi menu Jahis Coffeeshop.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    history: List[ChatMessage] = Field(default_factory=list)


class ChatResponse(BaseModel):
    reply: str


@app.get("/", response_class=HTMLResponse)
def serve_chat_ui():
    return HTML_PATH.read_text(encoding="utf-8")


@app.get("/logo.png")
def serve_logo():
    return FileResponse(LOGO_PATH)


@app.get("/chat.js")
def serve_chat_js():
    return FileResponse(APP_DIR / "chat.js", media_type="application/javascript")


@app.get("/health")
def health_check():
    return {"status": "ok", "models": CANDIDATE_MODELS}


@app.post("/chat", response_model=ChatResponse)
def chat_with_barista(request: ChatRequest):
    contents = []
    for turn in request.history:
        gemini_role = "model" if turn.role == "assistant" else "user"
        contents.append(
            types.Content(
                role=gemini_role,
                parts=[types.Part.from_text(text=turn.content)],
            )
        )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=request.message)],
        )
    )

    last_error = None
    for model_name in CANDIDATE_MODELS:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    temperature=0.7,
                ),
            )
            return ChatResponse(reply=response.text)
        except Exception as e:
            last_error = e
            error_msg = str(e)
            if any(code in error_msg for code in ("503", "UNAVAILABLE", "404", "NOT_FOUND")):
                time.sleep(1)
                continue
            raise HTTPException(status_code=500, detail=error_msg)

    raise HTTPException(status_code=503, detail=f"Semua model sedang sibuk: {last_error}")