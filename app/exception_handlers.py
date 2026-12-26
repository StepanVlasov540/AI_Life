from fastapi import Request
from starlette.responses import JSONResponse

def create_exception_handler(status_code: int):
    def handler(request: Request, exc: Exception) -> JSONResponse:
        return JSONResponse(
            status_code=status_code,
            content={"detail": str(exc)}
        )
    return handler

transaction_not_found_handler = create_exception_handler(404)
updated_data_not_found_handler = create_exception_handler(400)
user_not_found_handler = create_exception_handler(404)
category_not_found_handler = create_exception_handler(404)
goal_not_found_handler = create_exception_handler(404)
goal_already_confirmed = create_exception_handler(409)

ollama_connection_error = create_exception_handler(503)
ollama_response_error = create_exception_handler(502)
ollama_model_not_found_error = create_exception_handler(503)
ollama_generic_api_error = create_exception_handler(502)

knowledge_document_not_found_handler = create_exception_handler(404)
knowledge_document_not_found_by_id_handler = create_exception_handler(404)
knowledge_document_already_exists_handler = create_exception_handler(409)

pdf_invalid_error = create_exception_handler(422)
pdf_empty_error = create_exception_handler(422)
unsupported_type_error = create_exception_handler(415)
file_too_large_error = create_exception_handler(413)
empty_title_error = create_exception_handler(422)

task_broker_unavailable_error = create_exception_handler(503)