import PyPDF2
from docx import Document
from app.core.exceptions import FileProcessingError

def read_pdf(file_path: str) -> str:
    """Extract text from PDF file"""
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            return text.strip()
    except Exception as e:
        raise FileProcessingError(f"Error reading PDF: {str(e)}")

def read_docx(file_path: str) -> str:
    """Extract text from DOCX file"""
    try:
        doc = Document(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text + "\n"
        return text.strip()
    except Exception as e:
        raise FileProcessingError(f"Error reading DOCX: {str(e)}")

def read_txt(file_path: str) -> str:
    """Read text from TXT file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            return content.strip()
    except Exception as e:
        raise FileProcessingError(f"Error reading TXT: {str(e)}")