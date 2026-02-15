from pydantic import BaseModel

class InterviewStartRequest(BaseModel):
    interview_type: str
    duration: int

class InterviewAnswerRequest(BaseModel):
    interview_type: str
    level: int
    answer: str
