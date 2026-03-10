"""
Autonomous Document Processor Agent
Main FastAPI application for document processing with LLM-powered analysis
"""

from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import logging
import uuid
from datetime import datetime
import asyncio

from processors.document_processor import DocumentProcessor
from processors.ocr_engine import OCREngine
from agents.doc_agent import DocumentAnalysisAgent
from utils.logger import setup_logger
from config.settings import settings

# Setup logging
logger = setup_logger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Autonomous Document Processor",
    description="AI-powered document processing with OCR and LLM analysis",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class DocumentProcessingRequest(BaseModel):
    document_type: str
    extract_metadata: bool = True
    perform_analysis: bool = True
    language: str = "en"

class DocumentProcessingResponse(BaseModel):
    request_id: str
    status: str
    extracted_text: str
    metadata: dict
    analysis_results: Optional[dict]
    processing_time: float
    timestamp: datetime

class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: datetime

# Global instances
doc_processor = DocumentProcessor()
ocr_engine = OCREngine()
doc_agent = DocumentAnalysisAgent()
processing_jobs = {}

@app.on_event("startup")
async def startup_event():
    """Initialize resources on startup"""
    logger.info("Starting Autonomous Document Processor...")
    await doc_processor.initialize()
    await ocr_engine.initialize()
    await doc_agent.initialize()
    logger.info("All services initialized successfully")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup resources on shutdown"""
    logger.info("Shutting down services...")
    await doc_processor.cleanup()
    await ocr_engine.cleanup()
    await doc_agent.cleanup()

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        timestamp=datetime.now()
    )

@app.post("/process-document", response_model=DocumentProcessingResponse)
async def process_document(
    file: UploadFile = File(...),
    request: DocumentProcessingRequest = None,
    background_tasks: BackgroundTasks = None
):
    """Process a document with OCR and LLM analysis"""
    request_id = str(uuid.uuid4())
    start_time = datetime.now()
    
    try:
        # Read file
        file_content = await file.read()
        
        # Extract text using OCR
        extracted_text = await ocr_engine.process(file_content)
        
        # Extract metadata
        metadata = {}
        if request and request.extract_metadata:
            metadata = await doc_processor.extract_metadata(
                file_content, 
                extracted_text
            )
        
        # Perform LLM analysis
        analysis_results = None
        if request and request.perform_analysis:
            analysis_results = await doc_agent.analyze_document(
                text=extracted_text,
                metadata=metadata,
                language=request.language if request else "en"
            )
        
        processing_time = (datetime.now() - start_time).total_seconds()
        
        response = DocumentProcessingResponse(
            request_id=request_id,
            status="completed",
            extracted_text=extracted_text,
            metadata=metadata,
            analysis_results=analysis_results,
            processing_time=processing_time,
            timestamp=datetime.now()
        )
        
        logger.info(f"Document processed successfully: {request_id}")
        return response
        
    except Exception as e:
        logger.error(f"Error processing document {request_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/batch-process")
async def batch_process_documents(
    files: List[UploadFile] = File(...),
    background_tasks: BackgroundTasks = None
):
    """Process multiple documents in batch"""
    batch_id = str(uuid.uuid4())
    batch_results = []
    
    for file in files:
        try:
            file_content = await file.read()
            extracted_text = await ocr_engine.process(file_content)
            batch_results.append({
                "filename": file.filename,
                "status": "processed",
                "text_length": len(extracted_text)
            })
        except Exception as e:
            batch_results.append({
                "filename": file.filename,
                "status": "failed",
                "error": str(e)
            })
    
    logger.info(f"Batch processing completed: {batch_id}")
    return {
        "batch_id": batch_id,
        "total_documents": len(files),
        "results": batch_results
    }

@app.get("/job-status/{request_id}")
async def get_job_status(request_id: str):
    """Get status of a processing job"""
    if request_id in processing_jobs:
        return processing_jobs[request_id]
    return {"status": "not_found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.HOST,
        port=settings.PORT,
        log_level=settings.LOG_LEVEL
    )
