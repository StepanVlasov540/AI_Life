from fastapi import APIRouter, Depends, UploadFile, File, Form, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import KnowledgeDocumentResponse, KnowledgeDocumentCreate, KnowledgeChunksQuestionResponse, \
    KnowledgeChunksQuestionCreate
from app.services.knowledge_service import get_answer_by_knowledge_chunks, create_knowledge_documents
from app.services.pdf_service import create_knowledge_document_by_pdf

knowledge = APIRouter(prefix="/knowledge")


@knowledge.post(path="", response_model=KnowledgeDocumentResponse, status_code=status.HTTP_202_ACCEPTED)
async def create_knowledge_document_router(data_knowledge: KnowledgeDocumentCreate, session : AsyncSession = Depends(get_db)):
    return await create_knowledge_documents(user_id=data_knowledge.user_id, title=data_knowledge.title, content=data_knowledge.content, session=session)

@knowledge.post(path="/ask", response_model=KnowledgeChunksQuestionResponse, status_code=status.HTTP_200_OK)
async def get_answer_by_knowledge_chunks_router(data_knowledge: KnowledgeChunksQuestionCreate, session : AsyncSession = Depends(get_db)):
    return await get_answer_by_knowledge_chunks(user_id=data_knowledge.user_id, question=data_knowledge.question, top_k=data_knowledge.top_k, session=session)

@knowledge.post(path="/upload", response_model=KnowledgeDocumentResponse, status_code=status.HTTP_202_ACCEPTED)
async def create_knowledge_document_by_pdf_router(user_id: int = Form(..., gt=0), title: str = Form(..., min_length=1), file: UploadFile = File(...), session: AsyncSession = Depends(get_db)):
    return await create_knowledge_document_by_pdf(user_id=user_id, title=title, file=file, session=session)

