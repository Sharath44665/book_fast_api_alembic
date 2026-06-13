from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import  settings
from app.core.database import engine, Base
from app.routers.book import router as book_router
from app.models import models

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Book management restful API",
    version="1.0",
    # openapi_url=f"{settings.API_V1_STR}/openapi.json",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(lambda sync_conn: Base.metadata.create_all(bind=sync_conn))
    print("✅ Database tables created successfully (if not existed)")
    try:
        yield
    finally:
        await engine.dispose()


app.include_router(book_router, tags=["book"])


@app.get("/")
async def root():
    return {"message": "Hello World", "docs": "/docs"}
