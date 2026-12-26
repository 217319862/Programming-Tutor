from typing import Optional
from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str


class QuestionRequest(BaseModel):
    topic: str
    difficulty: Optional[str] = "medium"


class EvaluateRequest(BaseModel):
    question: str
    user_answer: str


class Eval(BaseModel):
    score: int = Field(..., ge=0, le=100)
    feedback: str
    correct_answer: Optional[str] = None
