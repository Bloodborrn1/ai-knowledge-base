"""Наполняет базу знаний тестовыми документами и сохраняет на диск"""
import sys
sys.path.append(".")

from rag.vector_store import VectorStore

store = VectorStore()

store.add_documents([
    "Щоб встановити nginx на Ubuntu, виконай: sudo apt install nginx. Потім запусти: sudo systemctl start nginx",
    "Для перевірки статусу nginx використовуй: sudo systemctl status nginx",
    "Конфігураційний файл nginx знаходиться за адресою /etc/nginx/nginx.conf",
], source="nginx.md")

store.add_documents([
    "Python віртуальне середовище створюється командою python -m venv .venv. Активація: source .venv/bin/activate",
    "FastAPI сервер запускається через uvicorn: uvicorn main:app --reload --port 8000",
    "Залежності встановлюються через pip: pip install -r requirements.txt",
    "Змінні оточення зберігаються у файлі .env і завантажуються через pydantic-settings",
], source="python-guide.md")

store.add_documents([
    "Docker контейнер запускається командою docker run. Для фонового режиму додай прапор -d",
    "docker-compose up -d запускає всі сервіси з docker-compose.yml у фоновому режимі",
    "docker ps показує список запущених контейнерів",
], source="docker.md")

store.add_documents([
    "RAG (Retrieval-Augmented Generation) — це підхід де модель отримує контекст з бази знань перед відповіддю",
    "Embeddings — це векторне представлення тексту. Схожі тексти мають схожі вектори",
    "FAISS — бібліотека для швидкого пошуку схожих векторів від Meta",
    "Мультиагентна система — це архітектура де різні агенти відповідають за різні типи задач",
], source="ai-concepts.md")

store.save()
print(f"Збережено документів: {len(store.documents)}")
print("База знань готова!")
