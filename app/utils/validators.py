from app.core.exceptions import FileProcessingError

def validate_ratio(ratio: float) -> None:
    """Validate summary ratio"""
    if ratio <= 0 or ratio >= 1:
        raise FileProcessingError("Ratio must be between 0 and 1 (exclusive)")

def validate_text_length(text: str, min_length: int = 50) -> None:
    """Validate minimum text length"""
    if not text or len(text.strip()) < min_length:
        raise FileProcessingError(f"Text too short for summarization. Minimum {min_length} characters required")