from app.core.database import SessionLocal
from app.models.domain import UserProfile

def seed_db():
    db = SessionLocal()
    existing = db.query(UserProfile).first()
    if not existing:
        profile = UserProfile(
            name="Alice Engineer",
            email="alice@example.com",
            skills="Python, React, Machine Learning, Fastapi",
            experience_years=5,
            resume_text="""
            Alice Engineer
            Senior AI Software Engineer
            
            Experience:
            - 5 years building scalable web backends with Python and FastAPI.
            - Built multiple autonomous AI agents using LangChain and OpenAI.
            - Proficient in vector databases (Chroma, Pinecone).
            - Solid frontend skills with React and TailwindCSS.
            """
        )
        db.add(profile)
        db.commit()
        print("Database seeded with mock user profile.")
    else:
        print("Profile already exists.")
    db.close()

if __name__ == "__main__":
    seed_db()
