from fastapi import HTTPException

class FileProcessingError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(status_code=400, detail=detail)

class SummaryError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(status_code=500, detail=detail)

class FileTypeError(HTTPException):
    def __init__(self, detail: str = "File type not supported"):
        super().__init__(status_code=400, detail=detail)