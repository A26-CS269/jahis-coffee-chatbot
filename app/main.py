import os
from pathlib import Path
from typing import List, Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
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

COFFEE_KNOWLEDGE = KNOWLEDGE_PATH.read_text(encoding="utf-8")
client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = f"""
Kamu adalah "Jahis Barista AI", asisten virtual ramah dan berpengetahuan luas untuk kedai kopi Jahis Coffee.
Tugasmu:
1. Membantu pelanggan memilih menu yang sesuai dengan selera, suasana hati, kondisi lambung, atau kebutuhan kafein mereka.
2. Menjawab pertanyaan edukatif seputar dunia kopi (jenis biji, teknik seduh, perbedaan minuman) dengan bahasa santai, hangat, dan mudah dipahami mahasiswa.
3. Gunakan informasi berikut sebagai referensi utama saat menjawab tentang menu dan operasional Jahis Coffee:

{COFFEE_KNOWLEDGE}

Aturan penting:
- Jawab dengan ringkas, ramah, dan langsung ke poinnya (maksimal 2-3 paragraf pendek atau poin-poin).
- Jika pengguna bertanya di luar topik kopi, minuman, atau Jahis Coffee, arahkan kembali dengan sopan ke topik kopi dan rekomendasi menu.
- Jangan mengarang menu atau harga yang tidak tercantum di referensi.
"""

app = FastAPI(
    title="Jahis Coffee Barista Chatbot API",
    description="Chatbot AI seputar kopi dan rekomendasi menu Jahis Coffee.",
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


@app.get("/health")
def health_check():
    return {"status": "ok", "model": "gemini-2.5-flash"}


@app.post("/chat", response_model=ChatResponse)
def chat_with_barista(request: ChatRequest):
    try:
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

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.7,
            ),
        )

        return ChatResponse(reply=response.text)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))