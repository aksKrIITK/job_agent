from sqlalchemy.orm import Session
from app.agents.crawler_agent import CrawlerAgent
from app.agents.matcher_agent import MatcherAgent
from app.agents.applier_agent import ApplierAgent
from app.models.domain import Job

class AgentOrchestrator:
    """
    Service layer that orchestrates the flow between different agents.
    """
    def __init__(self):
        self.crawler = CrawlerAgent()
        self.matcher = MatcherAgent()
        self.applier = ApplierAgent()

    async def run_hunt_pipeline(self, db: Session, query: str, location: str, user_profile_id: int = 1):
        """
        Runs the Crawler and Matcher pipeline.
        """
        # 1. Crawl Jobs
        raw_jobs = await self.crawler.run(query=query, location=location)
        
        # 2. Save raw jobs to DB
        saved_jobs = []
        for j_in in raw_jobs:
            # Check if exists
            existing = db.query(Job).filter(Job.url == j_in.url).first()
            if not existing:
                new_job = Job(**j_in.dict())
                db.add(new_job)
                db.commit()
                db.refresh(new_job)
                saved_jobs.append(new_job)
            else:
                saved_jobs.append(existing)

        # 3. Run Matcher Agent on new jobs
        for job in saved_jobs:
            if job.status == "NEW":
                await self.matcher.run(db=db, job_id=job.id, user_profile_id=user_profile_id)
                
        return {"status": "success", "jobs_processed": len(saved_jobs)}

    async def apply_to_job(self, db: Session, job_id: int, user_profile_id: int = 1):
        """
        Runs the Applier Agent for a specific job.
        """
        application = await self.applier.run(db=db, job_id=job_id, user_profile_id=user_profile_id)
        return application
