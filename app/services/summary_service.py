from app.core.exceptions import SummaryError
from app.schemas.response import SummaryResponse
from app.utils.validators import validate_text_length
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words
import re

def create_summary(text: str, ratio: float, filename: str, file_type: str) -> SummaryResponse:
    """Create summary from text using Sumy library"""
    
    # Validate input text
    validate_text_length(text)
    
    try:
        # Setup Sumy summarizer
        language = "english"
        parser = PlaintextParser.from_string(text, Tokenizer(language))
        stemmer = Stemmer(language)
        summarizer = LsaSummarizer(stemmer)
        summarizer.stop_words = get_stop_words(language)
        
        # Calculate number of sentences for summary
        sentences = parser.document.sentences
        sentence_count = max(1, int(len(sentences) * ratio))
        
        # Generate summary
        summary_sentences = summarizer(parser.document, sentence_count)
        raw_summary_text = " ".join(str(sentence) for sentence in summary_sentences)
        
        if not raw_summary_text:
            raw_summary_text = "Tidak dapat menghasilkan ringkasan otomatis. Teks mungkin terlalu pendek atau kompleks."
        
        # FORMAT RINGKASAN AGAR RAPI DENGAN PARAGRAF
        formatted_summary = format_summary_text(raw_summary_text)
        
        # Calculate statistics
        original_words = len(text.split())
        summary_words = len(raw_summary_text.split()) if raw_summary_text else 0
        compression_ratio = round(summary_words / original_words, 2) if original_words > 0 else 0
        
        return SummaryResponse(
            filename=filename,
            file_type=file_type,
            original_word_count=original_words,
            summary_word_count=summary_words,
            compression_ratio=compression_ratio,
            requested_ratio=ratio,
            summary=formatted_summary,  # PAKAI YANG SUDAH DIFORMAT
            status="success"
        )
        
    except Exception as e:
        raise SummaryError(f"Summarization failed: {str(e)}")

def format_summary_text(summary_text: str) -> str:
    """
    Format summary text to be more readable with proper paragraphs
    Returns: Formatted text with paragraph breaks
    """
    if not summary_text:
        return summary_text
    
    # Clean up the text first
    cleaned_text = re.sub(r'\s+', ' ', summary_text)  # Remove extra spaces
    cleaned_text = cleaned_text.strip()
    
    # Split into sentences using multiple delimiters
    sentence_endings = r'[.!?]+'
    sentences = re.split(sentence_endings, cleaned_text)
    
    # Clean up sentences (remove empty strings, strip whitespace)
    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]
    
    # Group sentences into logical paragraphs
    paragraphs = []
    current_paragraph = []
    
    for i, sentence in enumerate(sentences):
        current_paragraph.append(sentence)
        
        # Start new paragraph in these cases:
        # 1. After 2-3 sentences
        # 2. When there's a logical break (transition words)
        # 3. When the sentence indicates a new topic
        
        transition_words = ['namun', 'selain itu', 'di sisi lain', 'selanjutnya', 
                          'kemudian', 'selain', 'lebih lanjut', 'selain dari itu',
                          'namun demikian', 'oleh karena itu', 'dengan demikian']
        
        should_break = (
            len(current_paragraph) >= 3 or  # After 3 sentences
            any(word in sentence.lower() for word in transition_words) or  # Transition words
            i == len(sentences) - 1  # Last sentence
        )
        
        if should_break and current_paragraph:
            paragraph_text = ". ".join(current_paragraph) + "."
            paragraphs.append(paragraph_text)
            current_paragraph = []
    
    # Handle any remaining sentences
    if current_paragraph:
        paragraph_text = ". ".join(current_paragraph) + "."
        paragraphs.append(paragraph_text)
    
    # Join paragraphs with double newlines for clear separation
    formatted_text = "\n\n".join(paragraphs)
    
    return formatted_text