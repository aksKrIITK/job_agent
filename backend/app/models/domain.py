from sqlalchemy import Column, Integer, String, Boolean, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    resume_text = Column(Text)
    skills = Column(String) # Comma separated for simplicity
    experience_years = Column(Integer)

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    company = Column(String, index=True)
    location = Column(String)
    description = Column(Text)
    url = Column(String, unique=True)
    platform = Column(String) # e.g., LinkedIn, Indeed
    match_score = Column(Float, nullable=True) # Score from Matcher Agent
    match_reasoning = Column(Text, nullable=True)
    status = Column(String, default="NEW") # NEW, MATCHED, APPROVED, APPLIED, REJECTED
    
    applications = relationship("Application", back_populates="job")

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    status = Column(String) # PENDING, SUCCESS, FAILED
    logs = Column(Text) # Logs from the Applier Agent

    job = relationship("Job", back_populates="applications")
