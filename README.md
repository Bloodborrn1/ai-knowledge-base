# AI Knowledge Base — Multi-Agent System

Прототип мультиагентної бази знань з маршрутизацією запитів та RAG pipeline.

---

## Агенти

| Агент | Роль | Тип запитів |
|-------|------|-------------|
| **Router Agent** | Визначає який агент має відповідати | Всі запити |
| **FAQ Agent** | Коротка довідкова відповідь | "Що таке X?", "Хто такий Y?" |
| **Technical Agent** | Детальна технічна відповідь з прикладами | "Як зробити X?", "Чому не працює Y?" |
| **Summary Agent** | Коротке пояснення теми | "Поясни коротко", "Що означає X?" |

Кожен агент має свій system prompt та роль, але всі використовують **один vector store**.

---

## Схема флоу

```
Користувач вводить запит
        │
        ▼
  [Router Agent]
  LLM класифікує запит → faq / technical / summary
        │
        ▼
  [Vector Store]
  FAISS шукає top-3 релевантних чанки
        │
        ▼
  [Обраний агент]
  Формує відповідь на основі контексту
        │
        ▼
  Відповідь + назва агента + джерела
```

---

## Структура проекту

```
├── main.py                  # FastAPI, ендпоінти /api/chat та /api/health
├── config.py                # налаштування з .env (pydantic-settings)
├── services/
│   ├── llm.py               # клієнт OpenRouter API
│   └── agents.py            # RouterAgent, FAQAgent, TechnicalAgent, SummaryAgent
├── rag/
│   ├── embeddings.py        # sentence-transformers → вектори
│   └── vector_store.py      # FAISS: збереження, пошук, метадані джерел
├── frontend/
│   └── index.html           # UI: поле вводу, відповідь, бейдж агента, джерела
├── scripts/
│   └── seed_knowledge.py    # наповнення бази знань
├── data/
│   └── faiss_index/         # збережений індекс (gitignore)
├── .env.example
└── requirements.txt
```

---

## Як запустити

### 1. Встановити залежності

```bash
python -m venv .venv
.venv\Scripts\activate       # Windows
source .venv/bin/activate    # Linux/Mac

pip install -r requirements.txt
```

### 2. Налаштувати .env

```bash
cp .env.example .env
# Вказати OPENROUTER_API_KEY та BOT_TOKEN
```

### 3. Наповнити базу знань

```bash
python scripts/seed_knowledge.py
```

### 4. Запустити сервер

```bash
uvicorn main:app --port 8001
```

### 5. Відкрити UI

Перейти на `http://localhost:8001`

---

## API

### `POST /api/chat`

```json
// Request
{ "message": "Як встановити nginx?" }

// Response
{
  "response": "Щоб встановити nginx...",
  "agent": "Technical Agent",
  "sources": [
    { "source": "nginx.md", "chunk_id": 0, "text": "..." }
  ]
}
```

### `GET /api/health`

```json
{ "status": "ok", "documents_in_store": 14 }
```

---

## Технічний стек

- **Backend:** Python 3.12, FastAPI, httpx
- **LLM:** Google Gemini 2.5 Flash via OpenRouter
- **Embeddings:** `paraphrase-multilingual-MiniLM-L12-v2` (sentence-transformers)
- **Vector DB:** FAISS (faiss-cpu)
- **Frontend:** HTML + CSS + Vanilla JS

---

## Як масштабувати до 10+ агентів

Поточна архітектура готова до масштабування:

1. **Новий агент** — додати клас з атрибутом `name` та методом `answer()` в `agents.py`
2. **Реєстрація** — додати в словник `AGENTS` з ключем-типом
3. **Router** — розширити prompt з новим типом

```python
# Приклад нового агента
class CodeAgent:
    name = "Code Agent"
    async def answer(self, query, chunks):
        # свій prompt для коду
        ...

AGENTS["code"] = CodeAgent()
```

Router автоматично почне маршрутизувати на нього після оновлення промпту.

---

## .env змінні

| Змінна | Опис |
|--------|------|
| `OPENROUTER_API_KEY` | API ключ OpenRouter |
| `LLM_MODEL` | Модель (за замовч. `google/gemini-2.5-flash-lite-preview-09-2025`) |
| `EMBEDDINGS_MODEL` | Модель ембедингів (за замовч. `paraphrase-multilingual-MiniLM-L12-v2`) |
| `FAISS_INDEX_PATH` | Шлях до індексу (за замовч. `./data/faiss_index`) |
| `BOT_TOKEN` | Telegram bot token (опціонально) |
