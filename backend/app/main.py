from fastapi import FastAPI

app = FastAPI(
    title="IntervueAI API",
    version="1.0.0",
    description="AI Interview Platform"
)

@app.get("/")
def root():
    return {
        "message": "IntervueAI Backend Running 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }