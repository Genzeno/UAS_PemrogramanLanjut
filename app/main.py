from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from app.core.config import settings
from app.services.file_processor import process_and_summarize_file
from app.schemas.response import SummaryResponse, HealthResponse

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/summarize_file", response_model=SummaryResponse)
async def summarize_file(
    file: UploadFile = File(...),
    ratio: float = 0.2
):
    """
    Summarize uploaded file (PDF, DOCX, TXT)
    """
    return await process_and_summarize_file(file, ratio)

@app.get("/health", response_model=HealthResponse)
async def health_check():
    return {
        "status": "healthy", 
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }

@app.exception_handler(500)
async def internal_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )