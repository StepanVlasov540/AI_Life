import asyncio
import time
from app.celery_app import celery_app
from app.services.knowledge_processing_service import process_knowledge_document


@celery_app.task(name="analyze_text")
def analyze_text(content: str):
    time.sleep(5)

    list_words = content.split()

    return {
        "cnt_words" : len(list_words),
        "cnt_chars": len(content)
    }

@celery_app.task(name="process_knowledge_document")
def process_knowledge_document_task(document_id: int):
    asyncio.run(process_knowledge_document(document_id=document_id))

    return {
        "document_id": document_id,
        "status": "ready"
    }