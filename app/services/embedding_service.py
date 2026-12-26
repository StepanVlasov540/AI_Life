from typing import Sequence
import os
import httpx
from ollama import AsyncClient, ResponseError
from pydantic import ValidationError

from app.exceptions import OllamaConnectionError, OllamaModelNotFoundError, OllamaGenericAPIError, OllamaResponseError
from app.services.chunking_service import split_text

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

async def get_chunks_with_embeddings(text: str) -> list[tuple[str, Sequence[float]]]:

    chunks = split_text(text=text, chunk_size=400, overlap=100)
    client = AsyncClient(host=OLLAMA_HOST)


    try:
        response = await client.embed(
            model="embeddinggemma-2:270m",
            input=chunks
        )
    except (httpx.TimeoutException, ConnectionError) as exc:
        raise OllamaConnectionError from exc


    except ResponseError as exc:
        if exc.status_code == 404:
            raise OllamaModelNotFoundError from exc
        else:
            raise OllamaGenericAPIError() from exc

    except ValidationError as exc:
        raise OllamaResponseError from exc

    return list(zip(chunks, response.embeddings, strict=True))