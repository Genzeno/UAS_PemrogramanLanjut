from pydantic import BaseModel, Field

class SummaryRequest(BaseModel):
    ratio: float = Field(0.2, ge=0.1, le=0.9, description="Summary ratio between 0.1 and 0.9")