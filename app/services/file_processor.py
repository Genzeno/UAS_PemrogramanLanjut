import tempfile
import os
from fastapi import UploadFile
from app.utils.file_reader import read_pdf, read_docx, read_txt
from app.utils.validators import validate_ratio
from app.services.summary_service import create_summary
from app.schemas.response import SummaryResponse
from app.core.exceptions import FileTypeError, FileProcessingError

async def process_and_summarize_file(file: UploadFile, ratio: float) -> SummaryResponse:
    """Process uploaded file and generate summary"""
    
    # Validate file type
    allowed_types = {
        'application/pdf': read_pdf,
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': read_docx,
        'text/plain': read_txt
    }
    
    if file.content_type not in allowed_types:
        raise FileTypeError("File type not supported. Please upload PDF, DOCX, or TXT.")
    
    # Validate ratio
    validate_ratio(ratio)
    
    # Create temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as temp_file:
        temp_path = temp_file.name
        content = await file.read()
        temp_file.write(content)
    
    try:
        # Extract text based on file type
        reader_function = allowed_types[file.content_type]
        text = reader_function(temp_path)
        
        # Generate summary
        result = create_summary(text, ratio, file.filename, file.content_type)
        return result
        
    finally:
        # Cleanup temporary file
        if os.path.exists(temp_path):
            os.unlink(temp_path)