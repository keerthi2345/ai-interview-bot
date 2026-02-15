from fastapi import FastAPI
from interview_routes import router as interview_router

app = FastAPI(title="AI Interview Bot Backend")

app.include_router(interview_router, prefix="/interview")

@app.get("/")
def root():
    return {"status": "Backend running successfully"}
