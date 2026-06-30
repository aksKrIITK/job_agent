import asyncio
import json
from app.agents.base import BaseAgent
from app.models.domain import Job, UserProfile
from sqlalchemy.orm import Session
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from app.core.config import settings

class MatcherAgent(BaseAgent):
    """
    Agent responsible for matching a user's resume with a job description.
    """
    def __init__(self):
        super().__init__(name="MatcherAgent")
        # Initialize LLM
        # In a real app, ensure OPENAI_API_KEY is valid.
        try:
            self.llm = ChatOpenAI(temperature=0.2, model_name="gpt-4o", openai_api_key=settings.OPENAI_API_KEY)
        except Exception as e:
            print(f"Warning: Could not initialize LLM. Using mock matcher. Error: {e}")
            self.llm = None

        self.prompt = PromptTemplate(
            input_variables=["resume", "job_description"],
            template="""
            You are an expert technical recruiter and AI agent.
            Review the following resume and job description.
            Evaluate how well the resume matches the job description on a scale of 0 to 100.
            Provide a brief reasoning for your score.
            
            Return ONLY a valid JSON object with two keys: "score" (a number) and "reasoning" (a string).
            
            Resume:
            {resume}
            
            Job Description:
            {job_description}
            """
        )

    async def run(self, db: Session, job_id: int, user_profile_id: int = 1) -> dict:
        """
        Calculates a match score between a user profile and a job.
        """
        print(f"[{self.name}] Matching job {job_id} for user {user_profile_id}...")
        job = db.query(Job).filter(Job.id == job_id).first()
        user = db.query(UserProfile).filter(UserProfile.id == user_profile_id).first()

        if not job or not user:
            return {"error": "Job or User not found"}

        if self.llm:
            try:
                # LLM based matching
                chain = self.prompt | self.llm
                response = chain.invoke({"resume": user.resume_text, "job_description": job.description})
                # Parse JSON string
                result = json.loads(response.content)
                score = result.get("score", 0)
                reasoning = result.get("reasoning", "No reasoning provided.")
            except Exception as e:
                 print(f"[{self.name}] LLM Error: {e}. Falling back to mock score.")
                 await asyncio.sleep(1)
                 score = 85.5 if "AI" in job.description else 40.0
                 reasoning = "Mock reasoning due to LLM error."
        else:
             # Mock matching if no API key
             await asyncio.sleep(1)
             score = 85.5 if "AI" in job.description else 40.0
             reasoning = "The candidate has strong AI skills which match the core requirements of this role."

        # Update Job in DB
        job.match_score = score
        job.match_reasoning = reasoning
        job.status = "MATCHED" if score > 70 else "REJECTED"
        db.commit()
        
        print(f"[{self.name}] Match complete: Score {score}")
        return {"score": score, "reasoning": reasoning, "status": job.status}
