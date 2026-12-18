from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import KnowledgeChunksResponse, KnowledgeChunksCreate, KnowledgeChunksQuestionResponse, \
    KnowledgeChunksQuestionCreate
from app.services.knowledge_service import create_knowledge_chunks, get_answer_by_knowledge_chunks

knowledge = APIRouter(prefix="/knowledge")


@knowledge.post(path="", response_model=KnowledgeChunksResponse)
async def create_knowledge_router(data_knowledge: KnowledgeChunksCreate, session : AsyncSession = Depends(get_db)):
    return await create_knowledge_chunks(user_id=data_knowledge.user_id, text= data_knowledge.content, session=session)

@knowledge.post(path="ask", response_model=KnowledgeChunksQuestionResponse)
async def get_answer_by_knowledge_chunks_router(data_knowledge: KnowledgeChunksQuestionCreate, session : AsyncSession = Depends(get_db)):
    return await get_answer_by_knowledge_chunks(user_id=data_knowledge.user_id, question=data_knowledge.question, top_k=data_knowledge.top_k, session=session)