# Backend

FastAPI service for authentication, resume parsing, internship search, activity tracking, and hybrid recommendations.

## Run

1. Create a virtual environment.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and adjust values.
4. Start MongoDB locally.
5. Run the API:
   `uvicorn app.main:app --reload`

Docs will be available at `http://localhost:8000/docs`.
