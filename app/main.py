from fastapi import FastAPI, UploadFile, File, Form, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import os

from app.db.database import engine, Base, get_db
from app.models.analysis import AnalysisHistory
from app.models.user import User
from app.schemas.analysis import AnalysisResultResponse, AnalysisHistoryResponse
from app.schemas.user import UserCreate, UserResponse, Token
from app.services.pdf_service import extract_text_from_pdf_bytes
from app.services.ml_service import analyze_resume_against_jd
from app.services.llm_service import chat_with_candidate
from app.services.auth import get_password_hash, verify_password, create_access_token, get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Resume Screening & Job Matching System",
    description="Production-ready API for analyzing resumes against job descriptions.",
    version="1.0.0"
)

# CORS configuration
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "AI Resume Screening API is running. Visit /docs for API documentation."}

@app.post("/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = get_password_hash(user.password)
    new_user = User(email=user.email, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/analyze", response_model=AnalysisHistoryResponse)
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not resume.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    
    if not job_description or len(job_description.strip()) < 10:
        raise HTTPException(status_code=400, detail="Job description is too short or missing.")

    # Process PDF
    try:
        pdf_bytes = await resume.read()
        resume_text = extract_text_from_pdf_bytes(pdf_bytes)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process PDF: {str(e)}")
        
    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from the PDF.")

    # ML Analysis
    analysis_results = analyze_resume_against_jd(resume_text, job_description)

    # Save to database
    db_analysis = AnalysisHistory(
        user_id=current_user.id,
        resume_filename=resume.filename,
        job_description=job_description,
        **analysis_results
    )
    db.add(db_analysis)
    db.commit()
    db.refresh(db_analysis)

    return db_analysis

@app.post("/resume/upload")
async def upload_resume(resume: UploadFile = File(...)):
    # This endpoint can be used if uploading and analyzing are split
    if not resume.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    return {"filename": resume.filename, "message": "Resume uploaded successfully. Proceed to analysis."}

@app.post("/job-description")
async def submit_job_description(job_description: str = Form(...)):
    if len(job_description.strip()) < 10:
        raise HTTPException(status_code=400, detail="Job description is too short.")
    return {"message": "Job description received."}

@app.get("/analysis/{analysis_id}", response_model=AnalysisHistoryResponse)
def get_analysis(analysis_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    analysis = db.query(AnalysisHistory).filter(AnalysisHistory.id == analysis_id, AnalysisHistory.user_id == current_user.id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    return analysis

@app.get("/analysis/history/", response_model=List[AnalysisHistoryResponse])
def get_analysis_history(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    history = db.query(AnalysisHistory).filter(AnalysisHistory.user_id == current_user.id).order_by(AnalysisHistory.created_at.desc()).offset(skip).limit(limit).all()
    return history

class ChatRequest(BaseModel):
    question: str
    user_answer: str

@app.post("/analysis/{analysis_id}/chat")
def chat_endpoint(analysis_id: int, req: ChatRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Verify ownership
    analysis = db.query(AnalysisHistory).filter(AnalysisHistory.id == analysis_id, AnalysisHistory.user_id == current_user.id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    response_text = chat_with_candidate(req.question, req.user_answer)
    return {"reply": response_text}