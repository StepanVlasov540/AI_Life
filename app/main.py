from fastapi import FastAPI

from app.exception_handlers import transaction_not_found_handler, updated_data_not_found_handler, \
    user_not_found_handler, category_not_found_handler, goal_not_found_handler, ollama_connection_error, \
    ollama_response_error, ollama_model_not_found_error, ollama_generic_api_error, goal_already_confirmed, \
    knowledge_document_not_found_handler, knowledge_document_already_exists_handler, pdf_invalid_error, pdf_empty_error, \
    unsupported_type_error, file_too_large_error, empty_title_error, knowledge_document_not_found_by_id_handler, \
    task_broker_unavailable_error
from app.exceptions import TransactionNotFoundError, UpdatedDataNotFoundError, UserNotFoundError, CategoryNotFoundError, \
    GoalNotFoundError, OllamaConnectionError, OllamaResponseError, OllamaModelNotFoundError, OllamaGenericAPIError, \
    GoalAlreadyConfirmed, KnowledgeDocumentNotFoundError, KnowledgeDocumentAlreadyExists, PdfInvalidError, \
    PDFEmptyError, UnsupportedFileTypeError, FileTooLargeError, EmptyTitleError, KnowledgeDocumentNotFoundErrorDocId, \
    TaskBrokerUnavailableError
from app.routers import reports, transactions, users, categories, ai_reports, goals, ai_goals, knowledges

app = FastAPI()

app.include_router(reports.report)
app.include_router(transactions.transaction)
app.include_router(users.user)
app.include_router(categories.category)
app.include_router(ai_reports.ai_report)
app.include_router(goals.goal)
app.include_router(ai_goals.ai_goal)
app.include_router(knowledges.knowledge)


app.add_exception_handler(
    TransactionNotFoundError,
    transaction_not_found_handler
)

app.add_exception_handler(
    UpdatedDataNotFoundError,
    updated_data_not_found_handler
)

app.add_exception_handler(
    UserNotFoundError,
    user_not_found_handler
)

app.add_exception_handler(
    CategoryNotFoundError,
    category_not_found_handler
)

app.add_exception_handler(
    GoalNotFoundError,
    goal_not_found_handler
)

app.add_exception_handler(
    OllamaConnectionError,
    ollama_connection_error
)

app.add_exception_handler(
    OllamaResponseError,
    ollama_response_error
)

app.add_exception_handler(
    OllamaModelNotFoundError,
    ollama_model_not_found_error
)

app.add_exception_handler(
    OllamaGenericAPIError,
    ollama_generic_api_error
)

app.add_exception_handler(
    GoalAlreadyConfirmed,
    goal_already_confirmed
)

app.add_exception_handler(
    KnowledgeDocumentNotFoundError,
    knowledge_document_not_found_handler
)

app.add_exception_handler(
    KnowledgeDocumentNotFoundErrorDocId,
    knowledge_document_not_found_by_id_handler
)

app.add_exception_handler(
    KnowledgeDocumentAlreadyExists,
    knowledge_document_already_exists_handler
)

app.add_exception_handler(
    PdfInvalidError,
    pdf_invalid_error
)

app.add_exception_handler(
    PDFEmptyError,
    pdf_empty_error
)

app.add_exception_handler(
    UnsupportedFileTypeError,
    unsupported_type_error
)

app.add_exception_handler(
    FileTooLargeError,
    file_too_large_error
)

app.add_exception_handler(
    EmptyTitleError,
    empty_title_error
)

app.add_exception_handler(
    TaskBrokerUnavailableError,
    task_broker_unavailable_error
)