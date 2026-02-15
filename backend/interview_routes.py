from fastapi import APIRouter
from schemas import InterviewStartRequest, InterviewAnswerRequest

router = APIRouter()

@router.post("/start")
def start_interview(data: InterviewStartRequest):
    return {
        "message": f"{data.interview_type} interview started",
        "question": "Tell me about yourself"
    }

@router.post("/answer")
def submit_answer(data: InterviewAnswerRequest):
    return {
        "feedback": "Good answer. Be more concise.",
        "next_question": "What is your strength?"
    }
