from typing import Sequence, Any, Coroutine

import httpx
from ollama import AsyncClient, ResponseError
from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import OllamaConnectionError, OllamaModelNotFoundError, OllamaGenericAPIError, OllamaResponseError
from app.models import KnowledgeChunk
from app.repositories.knowledge_repository import create_knowledge_chunks_repository
from app.schemas import KnowledgeChunksResponse
from app.services.chunking_service import split_text
from app.services.user_service import get_user_by_id


async def get_chunks_with_embeddings(text: str) -> list[tuple[str, Sequence[float]]]:

    chunks = split_text(text=text, chunk_size=400, overlap=100)
    client = AsyncClient(host="http://localhost:11434")

    try:
        response = await client.embed(
            model="embeddinggemma-2:270m",
            input=chunks
        )
    except (httpx.TimeoutException, ConnectionError) as exc:
        raise OllamaConnectionError


    except ResponseError as exc:
        if exc.status_code == 404:
            raise OllamaModelNotFoundError from exc
        else:
            raise OllamaGenericAPIError(f"Ошибка Ollama API") from exc

    except ValidationError:
        raise OllamaResponseError

    return list(zip(chunks, response.embeddings, strict=True))

async def create_knowledge_chunks(user_id: int, text: str, session: AsyncSession) -> KnowledgeChunksResponse:
    user = await get_user_by_id(user_id=user_id, session=session)

    list_chunks = await get_chunks_with_embeddings(text)

    knowledge_chunks = [
        KnowledgeChunk(
            content=content_chunk,
            embedding=embedding_chunk,
            user_id=user.id
        )
        for content_chunk, embedding_chunk in list_chunks
    ]

    await create_knowledge_chunks_repository(knowledge_chunks = knowledge_chunks, session = session)

    return KnowledgeChunksResponse(
        user_id=user_id,
        chunks_created=len(knowledge_chunks)
    )