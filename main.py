from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(title="AI Legal Assistant API")
client = Groq()

SYSTEM = """Bạn là chuyên gia tư vấn pháp luật lao động Việt Nam.
Trả lời chính xác, trích dẫn điều khoản cụ thể. Tiếng Việt."""

class AskRequest(BaseModel):
    question: str
    max_tokens: int = 500

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(req: AskRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Câu hỏi trống")
    r = client.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": req.question}
        ],
        max_tokens=req.max_tokens, temperature=0.1
    )
    return {
        "answer": r.choices[0].message.content,
        "input_tokens": r.usage.prompt_tokens,
        "output_tokens": r.usage.completion_tokens
    }