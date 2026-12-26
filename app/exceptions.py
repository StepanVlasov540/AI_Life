class TransactionNotFoundError(Exception):
    def __init__(self, transaction_id: int):
        self.transaction_id = transaction_id
        super().__init__(
            f"Transaction with id {transaction_id} not found"
        )

class UpdatedDataNotFoundError(Exception):
    def __init__(self):
        super().__init__(
            f"No fields to update were provided"
        )

class UserNotFoundError(Exception):
    def __init__(self, user_id: int):
        self.user_id = user_id
        super().__init__(
            f"User with id {user_id} not found"
        )

class CategoryNotFoundError(Exception):
    def __init__(self, category_id: int):
        self.category_id = category_id
        super().__init__(
            f"Category with id {category_id} not found"
        )

class GoalNotFoundError(Exception):
    def __init__(self, goal_id: int):
        self.goal_id = goal_id
        super().__init__(
            f"Goal with id {goal_id} not found"
        )

class OllamaConnectionError(Exception):
    def __init__(self):
        super().__init__(
            "Ollama not available"
        )

class OllamaResponseError(Exception):
    def __init__(self):
        super().__init__(
            "Invalid ollama response "
        )

class OllamaModelNotFoundError(Exception):
    def __init__(self):
        super().__init__(
            "Запрошенная модель не найдена в Ollama"
        )

class OllamaGenericAPIError(Exception):
    def __init__(self):
        super().__init__(
            f"Ошибка Ollama API"
        )

class GoalAlreadyConfirmed(Exception):
    def __init__(self, goal_id: int):
        self.goal_id = goal_id
        super().__init__(
            f"Goal with id {goal_id} already confirmed"
        )

class KnowledgeDocumentAlreadyExists(Exception):
    def __init__(self):
        super().__init__(
            f"Document with this content already exists"
        )

class KnowledgeDocumentNotFoundError(Exception):
    def __init__(self, user_id: int ):
        self.user_id = user_id
        super().__init__(
            f"User document with user {user_id}"
        )

class KnowledgeDocumentNotFoundErrorDocId(Exception):
    def __init__(self, doc_id: int ):
        self.doc_id = doc_id
        super().__init__(
            f"User document with user {doc_id}"
        )

class PdfInvalidError(Exception):
    def __init__(self):
        super().__init__(
            "Can't open the file"
        )


class PDFEmptyError(Exception):
    def __init__(self):
        super().__init__(
            "Empty PDF"
        )

class UnsupportedFileTypeError(Exception):
    def __init__(self):
        super().__init__(
            "Unsupported Type of file"
        )

class FileTooLargeError(Exception):
    def __init__(self, file_size: int):
        self.file_size = file_size
        super().__init__(
            f"File is large then {file_size}"
        )

class EmptyTitleError(Exception):
    def __init__(self):
        super().__init__(
            f"Title pdf is empty"
        )

class TaskBrokerUnavailableError(Exception):
    def __init__(self):
        super().__init__(
            f"Task broker unavailable"
        )