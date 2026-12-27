from fastapi import FastAPI

from opensecai.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="An open-source AI assistant and agent platform.",
    version=settings.APP_VERSION,
)


@app.get("/")
def home():
    return {
        "project": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "message": "Welcome to OpenSecAI!",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
    }
