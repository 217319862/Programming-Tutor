from fastapi import FastAPI

from schemas import AskRequest, Eval, EvaluateRequest, QuestionRequest
from tutor_service import ask_expert, evaluate_answer, generate_question

app = FastAPI(title="Smart Programming Tutor API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(req: AskRequest):
    return {"answer": ask_expert(req.question)}


@app.post("/question")
def question(req: QuestionRequest):
    difficulty = req.difficulty or "medium"
    return {"question": generate_question(req.topic, difficulty)}


@app.post("/evaluate", response_model=Eval)
def evaluate(req: EvaluateRequest):
    return evaluate_answer(req.question, req.user_answer)
