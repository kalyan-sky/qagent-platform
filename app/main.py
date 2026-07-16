from fastapi import FastAPI

from app.api.v1.database import router as database_router
from app.api.v1.health import router as health_router
from app.config.settings import settings
from app.core.logging import logger
from app.db.init_db import init_db
from app.api.v1.users import router as users_router
from app.api.v1.conversations import router as conversation_router
from app.api.v1.messages import router as message_router
from app.api.v1.chat import router as chat_router
from app.api.v1.memory import router as memory_router

logger.info("Starting QAgent Platform...")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Production-ready Agentic AI Platform",
)

app.include_router(
    health_router,
    prefix="/api/v1",
)

app.include_router(
    users_router,
    prefix="/api/v1",
    tags=["Users"],
)

app.include_router(
    conversation_router,
    prefix="/api/v1",
)

app.include_router(
    message_router,
    prefix="/api/v1",
    tags=["Messages"],
)

app.include_router(
    chat_router,
    prefix="/api/v1",
)

app.include_router(
    memory_router,
    prefix="/api/v1",
)

app.include_router(
    database_router,
    prefix="/api/v1",
    tags=["Database"]
)
init_db()

@app.get("/")
async def root():
    logger.info("Root endpoint called")

    return {
        "message": f"Welcome to {settings.app_name}",
        "environment": settings.app_env,
        "version": settings.app_version,
    }
