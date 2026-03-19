from services.llm import LLMService

llm = LLMService()


class RouterAgent:
    """Определяет какой агент должен отвечать на запрос"""

    async def route(self, query: str) -> str:
        prompt = f"""Ты роутер запросов. Определи тип вопроса и верни ОДНО слово.

Типы:
- faq: простой фактический вопрос (что такое X, кто такой X, когда Y)
- technical: технический вопрос (как сделать X, почему не работает Y, настройка Z)
- summary: просьба кратко пересказать или объяснить тему

Вопрос: {query}

Ответ (только одно слово — faq, technical или summary):"""

        result = await llm.generate_response(prompt)
        result = result.strip().lower()

        if "technical" in result:
            return "technical"
        elif "summary" in result:
            return "summary"
        else:
            return "faq"


class FAQAgent:
    """Отвечает на простые фактические вопросы"""

    name = "FAQ Agent"

    async def answer(self, query: str, context_chunks: list[dict]) -> str:
        context = "\n\n".join(c["text"] for c in context_chunks)
        prompt = f"""Ты справочный агент. Отвечай кратко и по существу на основе контекста.
Если контекст не содержит ответа — скажи об этом честно.

Контекст:
{context}

Вопрос: {query}

Краткий ответ:"""
        return await llm.generate_response(prompt)


class TechnicalAgent:
    """Отвечает на технические вопросы с деталями"""

    name = "Technical Agent"

    async def answer(self, query: str, context_chunks: list[dict]) -> str:
        context = "\n\n".join(c["text"] for c in context_chunks)
        prompt = f"""Ты технический эксперт. Давай подробные технические ответы с примерами.
Опирайся на контекст, при необходимости добавляй технические детали.

Контекст:
{context}

Технический вопрос: {query}

Подробный технический ответ:"""
        return await llm.generate_response(prompt)


class SummaryAgent:
    """Делает краткие резюме и объяснения"""

    name = "Summary Agent"

    async def answer(self, query: str, context_chunks: list[dict]) -> str:
        context = "\n\n".join(c["text"] for c in context_chunks)
        prompt = f"""Ты агент-резюматор. Твоя задача — объяснить тему кратко и понятно, как для новичка.
Используй контекст, избегай лишних деталей.

Контекст:
{context}

Тема/вопрос: {query}

Краткое объяснение:"""
        return await llm.generate_response(prompt)


AGENTS = {
    "faq": FAQAgent(),
    "technical": TechnicalAgent(),
    "summary": SummaryAgent(),
}

router = RouterAgent()
