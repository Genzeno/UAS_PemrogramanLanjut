from pydantic import BaseModel

class SummaryResponse(BaseModel):
    filename: str
    file_type: str
    original_word_count: int
    summary_word_count: int
    compression_ratio: float
    requested_ratio: float
    summary: str
    status: str

class HealthResponse(BaseModel):
    status: str
    service: str
    version: str = "1.0.0"