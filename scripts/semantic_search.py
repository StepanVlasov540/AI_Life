import asyncio
import math
from operator import itemgetter

from ollama import AsyncClient

def cosine_similarity(a: list[float], b: list[float]) -> float:

    dot_numbers = sum(x * y for x,y in zip(a, b))

    norm_a = math.sqrt(sum(x ** 2 for x in a))
    norm_b = math.sqrt(sum(y ** 2 for y in b))

    return dot_numbers / (norm_a * norm_b)


async def get_most_similar_texts(document_texts: list[str], request_question: str,top_k: int) -> str:
    client = AsyncClient(host="http://localhost:11434")

    if top_k <= 0 or top_k > len(document_texts):
        raise ValueError("top_k less then texts or top_k less or equal zero")

    response_texts = await client.embed(
        model="embeddinggemma-2:270m",
        input=document_texts,
    )

    response_query = await client.embed(
        model="embeddinggemma-2:270m",
        input=request_question
    )

    res_texts = response_texts.embeddings
    res_query = response_query.embeddings

    list_of_results = []

    for key, res_text in enumerate(res_texts):

        cosine = cosine_similarity(res_query[0], res_text)

        dict_result = {
            "text": document_texts[key],
            "similarity": cosine
        }



        list_of_results.append(
            dict_result
        )

    sort_list = sorted(list_of_results, key=itemgetter("similarity"), reverse=True)



    top_k_list = []

    for i in range(0, top_k):
        top_k_list.append(
            f"[источник {i+1}]\n{sort_list[i]["text"]}"
        )

    result = "\n\n".join(top_k_list)

    return result


async def get_response_by_similar_texts(document_texts: list[str], question: str,top_k: int) -> str | None:

    context = await get_most_similar_texts(document_texts=document_texts, request_question=question, top_k= top_k)

    client = AsyncClient(host="http://localhost:11434")

    response = await client.chat(
        model="qwen3:4b-instruct-2507-q4_K_M",
        messages=[
            {
                "role": "system",
                "content": (
                    "Ты AI-ассистент для поиска информации в документах. "
                    "Отвечай исключительно на основании предоставленных источников. "
                    "Не добавляй фактов, которых нет в источниках. "
                    "Если источники не содержат ответа на вопрос, "
                    "напиши: 'В предоставленных документах нет информации для ответа'. "
                    "Отвечай кратко и по существу."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Контекст:\n{context}\n\n"
                    f"Вопрос:\n{question}"
                ),
            },
        ],
        options={"temperature": 0}

    )

    return response.message.content




if __name__ == "__main__":
    texts = [
        "Python — высокоуровневый язык программирования, который часто используется для разработки серверных приложений, автоматизации и искусственного интеллекта.",

        "Асинхронное программирование позволяет приложению выполнять другие задачи, пока оно ожидает завершения операций ввода-вывода.",

        "В Python библиотека asyncio предоставляет инструменты для асинхронного выполнения задач с использованием event loop.",

        "Ключевые слова async и await позволяют создавать корутины и приостанавливать их выполнение во время ожидания результата.",

        "FastAPI — современный Python-фреймворк для разработки REST API с поддержкой асинхронных обработчиков запросов.",

        "Django — веб-фреймворк Python, который предоставляет ORM, систему авторизации и административную панель.",

        "Docker позволяет упаковывать приложения вместе с зависимостями и запускать их в изолированных контейнерах.",

        "Docker Compose позволяет запускать несколько взаимосвязанных контейнеров, например Backend, PostgreSQL и Redis.",

        "Docker Volume используется для постоянного хранения данных, чтобы информация сохранялась после удаления контейнера.",

        "Kubernetes помогает управлять контейнеризированными приложениями, масштабировать их и автоматически восстанавливать после сбоев.",

        "PostgreSQL — реляционная система управления базами данных, которая поддерживает SQL, транзакции и различные типы индексов.",

        "Индексы в базе данных позволяют ускорять поиск записей, но могут увеличивать расходы на запись и занимать дополнительное место.",

        "SQLAlchemy — библиотека Python для взаимодействия с реляционными базами данных с помощью SQL и ORM.",

        "Alembic используется для управления миграциями базы данных, позволяя изменять структуру таблиц между версиями приложения.",

        "Redis — быстрое хранилище данных в памяти, которое часто используется для кеширования, очередей и хранения временных значений.",

        "JWT — формат токена, который позволяет передавать подписанные утверждения, например идентификатор пользователя и срок действия токена.",

        "Embeddings преобразуют текст в числовые векторы, позволяя сравнивать документы по их семантической близости.",

        "Косинусное сходство измеряет близость направлений двух векторов и часто применяется при семантическом поиске.",

        "RAG — подход, при котором языковая модель получает дополнительный контекст из найденных документов перед генерацией ответа.",

        "Векторные базы данных позволяют эффективно искать наиболее похожие embeddings среди большого количества документов."
    ]

    query = "Как Python может обрабатывать множество запросов одновременно, не блокируя выполнение программы во время ожидания ответа от базы данных или внешнего API?"

    print(asyncio.run(get_response_by_similar_texts(document_texts=texts, question=query, top_k=3)))

