from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import KnowledgeDocumentResponse, KnowledgeDocumentCreate, KnowledgeChunksQuestionResponse, \
    KnowledgeChunksQuestionCreate
from app.services.knowledge_service import get_answer_by_knowledge_chunks, create_knowledge_documents

knowledge = APIRouter(prefix="/knowledge")


@knowledge.post(path="", response_model=KnowledgeDocumentResponse)
async def create_knowledge_document_router(data_knowledge: KnowledgeDocumentCreate, session : AsyncSession = Depends(get_db)):
    return await create_knowledge_documents(user_id=data_knowledge.user_id, title=data_knowledge.title, content=data_knowledge.content, session=session)

@knowledge.post(path="ask", response_model=KnowledgeChunksQuestionResponse)
async def get_answer_by_knowledge_chunks_router(data_knowledge: KnowledgeChunksQuestionCreate, session : AsyncSession = Depends(get_db)):
    return await get_answer_by_knowledge_chunks(user_id=data_knowledge.user_id, question=data_knowledge.question, top_k=data_knowledge.top_k, session=session)