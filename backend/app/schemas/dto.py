from pydantic import BaseModel
from typing import Optional, List

class JobBase(BaseModel):
    title: str
    company: str
    location: Optional[str] = None
    description: str
    url: str
    platform: str

class JobCreate(JobBase):
    pass

class JobOut(JobBase):
    id: int
    match_score: Optional[float] = None
    match_reasoning: Optional[str] = None
    status: str

    class Config:
        from_attributes = True

class ApplicationBase(BaseModel):
    job_id: int
    status: str
    logs: Optional[str] = None

class ApplicationOut(ApplicationBase):
    id: int
    class Config:
        from_attributes = True

class MatchRequest(BaseModel):
    job_id: int
    
class ApplyRequest(BaseModel):
    job_id: int
