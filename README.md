# מורה פרטי חכם לתכנות (FastAPI + OpenAI API)

מערכת שרת מבוססת **FastAPI** ו-**Python 3.12** המנוהלת באמצעות **uv**, ומספקת מורה פרטי לתכנות עם פלט מובנה (Structured Outputs) ובדיקת /docs אינטראקטיבית.

## מבנה הפרויקט

- `api.py` — הגדרת ה-Endpoints והחיבור לשכבת השירות.
- `tutor_service.py` — הלוגיקה העסקית, ניהול לקוח OpenAI והקריאות למודל (`gpt-4o`).
- `schemas.py` — מודלי Pydantic לקלטים ולפלט המובנה (כולל `Eval`).
- `prompts.py` — הנחיות המערכת הייעודיות (`EXPERT_ROLE`, `QUIZ_ROLE`, `EVALUATOR_ROLE`).
- `pyproject.toml` / `uv.lock` — הגדרות הפרויקט והתלויות.

## Endpoints

- `POST /ask` — מענה לשאלות בתחומי תכנות (וסירוב קצר ומנומס לשאלות מחוץ לתחום).
- `POST /question` — יצירת שאלת תרגול לפי נושא (ורמת קושי אופציונלית).
- `POST /evaluate` — הערכת תשובת משתמש (ציון `0-100`, משוב מילולי, והחזרת `correct_answer` כאשר הציון מתחת ל-`80`).

## התקנה והפעלה

1. יצירת קובץ `.env` בתיקיית הפרויקט והוספת מפתח ה-API:
   ```env
   OPENAI_API_KEY=your_api_key_here

הערת רשת ו-SSL (פיתוח מקומי)

בסביבות עבודה עם סינון HTTPS (כגון נטפרי) שעלולות להחזיר CERTIFICATE_VERIFY_FAILED, הוגדרה לצורך בדיקות מקומיות התאמה ב-get_client() ב-tutor_service.py. לפני העלאה לייצור מומלץ להחזיר אימות תעודות מלא.