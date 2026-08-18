from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class AnalysisResultBase(BaseModel):
    match_percentage: float
    matched_skills: List[str]
    missing_skills: List[str]
    resume_summary: str
    recommendations: List[str]
    interview_questions: List[str]

class AnalysisResultResponse(AnalysisResultBase):
    pass

class AnalysisHistoryResponse(AnalysisResultBase):
    id: int
    resume_filename: str
    created_at: datetime

    class Config:
        from_attributes = True
