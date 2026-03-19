from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from rag.vector_store import VectorStore
from services.agents import router as agent_router, AGENTS

app = FastAPI(title="AI Knowledge Base", description="Multi-agent AI system with RAG")

vector_store = VectorStore()
vector_store.load()


class ChatRequest(BaseModel):
    message: str


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "documents_in_store": len(vector_store.documents)}


@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        # 1. Router определяет какой агент отвечает
        agent_type = await agent_router.route(request.message)
        agent = AGENTS[agent_type]

        # 2. Ищем релевантные чанки в базе знаний
        chunks = vector_store.search(request.message, top_k=3)

        # 3. Агент формирует ответ
        response = await agent.answer(request.message, chunks)

        # 4. Формируем источники для UI
        sources = [
            {"source": c["source"], "chunk_id": c["chunk_id"], "text": c["text"][:100] + "..."}
            for c in chunks
        ]

        return {
            "response": response,
            "agent": agent.name,
            "sources": sources,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Раздаём фронтенд (создадим позже)
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
