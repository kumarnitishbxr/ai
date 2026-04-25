from contextlib import asynccontextmanager
from typing import Dict

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.assistant import router as assistant_router
from app.api.auth import router as auth_router
from app.api.internships import router as internships_router
from app.api.resume import router as resume_router
from app.api.users import router as users_router
from app.core.config import get_settings
from app.db.database import close_mongo_connection, connect_to_mongo
from app.db.seed import seed_database


@asynccontextmanager
async def lifespan(_app: FastAPI):
    await connect_to_mongo()
    await seed_database()
    yield
    await close_mongo_connection()


settings = get_settings()
app = FastAPI(
    title="AI-Powered Internship Recommendation Engine",
    description="FastAPI backend for internship recommendations, resume parsing, and user personalization.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(users_router, prefix="/api")
app.include_router(resume_router, prefix="/api")
app.include_router(internships_router, prefix="/api")
app.include_router(assistant_router, prefix="/api")


@app.get("/health")
async def health_check() -> Dict:
    return {"status": "ok"}
