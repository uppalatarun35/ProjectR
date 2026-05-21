from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str
    document: str

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:1b"

@app.get("/")
def home():
    return {"message": "Backend Running"}

@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        question = req.question.strip()
        document = req.document.strip()

        greetings = {"hi", "hello", "hey", "good morning", "good evening", "good afternoon"}
        if question.lower() in greetings:
            return {"answer": "Hello! How can I help you with this document?"}

        if not document:
            return {"answer": "No document content provided. Please upload a document first."}

        doc_preview = document[:12000]

        prompt = f"""You are DocuChat AI. Answer the user's question based ONLY on the document below.
If the answer is not in the document, say so clearly. Be concise and helpful.

Document:
---
{doc_preview}
---

Question: {question}"""

        payload = {
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False
        }

        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        answer = result["message"]["content"]
        return {"answer": answer}

    except requests.exceptions.ConnectionError:
        return {"answer": "❌ Ollama is not running. Please start Ollama from the Start Menu."}
    except requests.exceptions.Timeout:
        return {"answer": "⏳ Model is taking too long. Try again."}
    except Exception as e:
        return {"answer": f"Error: {str(e)}"}