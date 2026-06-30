import asyncio
from app.agents.base import BaseAgent
from app.models.domain import Job, UserProfile, Application
from sqlalchemy.orm import Session

class ApplierAgent(BaseAgent):
    """
    Agent responsible for filling out job applications automatically.
    This simulates browser automation (e.g., Playwright).
    """
    def __init__(self):
        super().__init__(name="ApplierAgent")

    async def run(self, db: Session, job_id: int, user_profile_id: int = 1) -> Application:
        """
        Simulates applying to a job.
        In a real scenario, this would use Playwright to open the URL, find input fields,
        use an LLM to map user data to form fields, and click submit.
        """
        print(f"[{self.name}] Starting application process for job {job_id}...")
        
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job or job.status != "APPROVED":
             raise ValueError("Job not found or not approved for application.")

        # Simulate Playwright interaction
        await asyncio.sleep(1)
        print(f"[{self.name}] Navigating to {job.url}...")
        await asyncio.sleep(1)
        print(f"[{self.name}] Filling out form with User Profile data...")
        await asyncio.sleep(1)
        print(f"[{self.name}] Submitting application...")
        
        # Log success
        logs = f"Successfully applied on {job.platform}. Form fields auto-filled. Submit button clicked."
        
        # Update Job Status
        job.status = "APPLIED"
        
        # Create Application Record
        application = Application(job_id=job.id, status="SUCCESS", logs=logs)
        db.add(application)
        db.commit()
        db.refresh(application)

        print(f"[{self.name}] Application complete.")
        return application
