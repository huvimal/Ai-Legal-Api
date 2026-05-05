🚀 AI Legal Assistant API

An advanced AI-powered Legal Assistant API built with FastAPI and LLM (Groq), designed to provide accurate legal consultation for Vietnamese labor law.

This project demonstrates how to build and deploy a lightweight LLM-based backend service with clean API design, production-ready structure, and cloud deployment compatibility (Railway, Docker).

📌 Features
⚖️ Legal Q&A focused on Vietnam Labor Law
🤖 Powered by LLM (qwen/qwen3-32b via Groq API)
🚀 FastAPI-based RESTful API
🐳 Docker & Docker Compose support
☁️ Ready for deployment (Railway, etc.)
📊 Token usage tracking (input/output)
🏗️ Project Structure
.
├── main.py              # FastAPI application
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker build config
├── docker-compose.yml  # Multi-container setup
├── Procfile            # Deployment config (Railway)
└── .gitignore

⚙️ Tech Stack
Backend: FastAPI
LLM Provider: Groq API
Model: qwen/qwen3-32b
Deployment: Docker / Railway
Environment: Python 3.10+
🚀 Getting Started
1. Clone repository
git clone https://github.com/huvimal/Ai-Legal-Api.git
cd Ai-Legal-Api
2. Install dependencies
pip install -r requirements.txt
3. Setup environment variables

Tạo file .env:

GROQ_API_KEY=your_api_key_here
4. Run locally
python main.py

Server sẽ chạy tại:

http://localhost:8000
🐳 Run with Docker
Build & run
docker-compose up --build
📡 API Endpoints
🔹 Health Check
GET /health

Response:

{
  "status": "ok"
}
🔹 Ask Legal Question
POST /ask

Request Body:

{
  "question": "Người lao động nghỉ việc cần báo trước bao lâu?",
  "max_tokens": 500
}

Response:

{
  "answer": "...",
  "input_tokens": 120,
  "output_tokens": 300
}
🧠 System Behavior

The assistant is configured with a system prompt:

Acts as a Vietnamese labor law expert
Provides accurate and structured answers
Encourages legal citations when possible
Responds in Vietnamese
☁️ Deployment

Project hỗ trợ deploy nhanh với:

Railway (Procfile)
Docker-based platforms
Any cloud supporting FastAPI
📈 Future Improvements
🔍 Add RAG (Retrieval-Augmented Generation)
📚 Legal document database integration
🧪 Evaluation & benchmarking system
🌐 Multi-language support
🔐 Authentication & rate limiting


👨‍💻 Author

Huvimal
