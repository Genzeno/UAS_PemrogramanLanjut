import re

def clean_text(text: str) -> str:
    """Clean and preprocess text"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^\w\s.,!?;:]', '', text)
    return text.strip()

def preprocess_for_summarization(text: str) -> str:
    """Preprocess text specifically for summarization"""
    cleaned = clean_text(text)
    # Split into sentences (simple approach)
    sentences = re.split(r'[.!?]+', cleaned)
    # Filter out very short sentences
    meaningful_sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
    return ' '.join(meaningful_sentences)