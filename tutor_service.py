import httpx
from dotenv import load_dotenv
from openai import OpenAI

from prompts import EVALUATOR_ROLE, EXPERT_ROLE, QUIZ_ROLE
from schemas import Eval

load_dotenv(override=True)
_client: OpenAI | None = None
MODEL_NAME = "gpt-4o"

# "הפרויקט מפוצל ל-api.py, tutor_service.py, schemas.py ו-prompts.py 
# ומנוהל ב-uv. עקב חסימת SSL של 
# נטפרי מול httpx2 בסביבה המקומית, הוגדרה עקיפת אימות זמנית (verify=False) 
# ב-get_client() לצורך בדיקות — ניתן להחזיר לאימות CA מלא בסביבת ייצור."
def get_client() -> OpenAI:
    global _client
    if _client is None:
        http_client = httpx.Client(verify=False)
        _client = OpenAI(http_client=http_client)
    return _client




def ask_expert(question: str) -> str:
    resp = get_client().responses.create(
        model=MODEL_NAME,
        input=question,
        instructions=EXPERT_ROLE,
    )
    return resp.output_text


def generate_question(topic: str, difficulty: str = "medium") -> str:
    prompt = f"נושא: {topic}\nרמת קושי: {difficulty}"
    resp = get_client().responses.create(
        model=MODEL_NAME,
        input=prompt,
        instructions=QUIZ_ROLE,
    )
    return resp.output_text


def evaluate_answer(question: str, user_answer: str) -> Eval:
    prompt = f"שאלה: {question}\nתשובת המשתמש: {user_answer}"
    resp = get_client().responses.parse(
        model=MODEL_NAME,
        input=prompt,
        instructions=EVALUATOR_ROLE,
        text_format=Eval,
    )
    result = resp.output_parsed
    if result is None:
        raise RuntimeError("Failed to parse structured evaluation response.")
    if result.score >= 80:
        result.correct_answer = None
    return result
