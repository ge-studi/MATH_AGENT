from fastapi import APIRouter
from models.question import QuestionRequest, QuestionResponse
from models.feedback import FeedbackRequest
from services.rag_service import get_answer
from services.feedback_service import store_feedback

router = APIRouter()

@router.post("/ask", response_model=QuestionResponse)
async def ask_question(req: QuestionRequest):
    answer = await get_answer(req.question)
    return {"answer": answer}

@router.post("/feedback")
async def feedback(req: FeedbackRequest):
    store_feedback(req.question, req.feedback)
    return {"message": "Feedback received"}

