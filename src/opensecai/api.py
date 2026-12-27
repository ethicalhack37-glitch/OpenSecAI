from fastapi import FastAPI

app = FastAPI(
    title="OpenSecAI",
    description="An open-source AI assistant and agent platform.",
    version="0.1.0",
)


@app.get("/")
def home():
    return {
        "project": "OpenSecAI",
        "status": "running",
        "message": "Welcome to OpenSecAI!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
