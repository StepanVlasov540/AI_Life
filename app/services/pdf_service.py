import asyncio

from fastapi import UploadFile

from io import BytesIO
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import PdfInvalidError, FileTooLargeError, UnsupportedFileTypeError, PDFEmptyError, EmptyTitleError
from app.schemas import KnowledgeDocumentResponse
from app.services.knowledge_service import create_knowledge_documents

MAX_FILE_SIZE = 10 * 1024 * 1024

def extract_text_from_pdf(content: bytes) -> str:
    file_object = BytesIO(content)

    try:
        reader = PdfReader(file_object)

        normalized_pages = [
            text for page in reader.pages if (text := page.extract_text()).strip()
        ]

    except PdfReadError as exc:
        raise PdfInvalidError from exc

    if not normalized_pages:
        raise PDFEmptyError

    result = "\n\n".join(normalized_pages)

    return result


async def prepare_text_for_knowledge_document(
    file: UploadFile
) -> str:

    if file.content_type != "application/pdf":
        raise UnsupportedFileTypeError

    if file.size is not None and file.size > MAX_FILE_SIZE:
        raise FileTooLargeError(MAX_FILE_SIZE)

    bytes_file = await file.read(MAX_FILE_SIZE+1)

    if len(bytes_file) > MAX_FILE_SIZE:
        raise FileTooLargeError(MAX_FILE_SIZE)

    if not bytes_file:
        raise PDFEmptyError

    result_text = await asyncio.to_thread(extract_text_from_pdf, bytes_file)

    return result_text

async def create_knowledge_document_by_pdf(user_id: int, title: str, file: UploadFile, session: AsyncSession) -> KnowledgeDocumentResponse:

    if not title.strip():
         raise EmptyTitleError

    content_document = await prepare_text_for_knowledge_document(file=file)

    return await create_knowledge_documents(user_id=user_id, title=title, content=content_document, session=session)