from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Untuk future database implementation
class SummaryResult(BaseModel):
    id: Optional[str] = None
    filename: str
    file_type: str
    original_word_count: int
    summary_word_count: int
    compression_ratio: float
    requested_ratio: float
    summary: str
    created_at: datetime = datetime.now()
    
    class Config:
        from_attributes = True