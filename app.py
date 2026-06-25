from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def home():
    return {
        "message": "Affordmed Backend Evaluation"
    }
@app.get("/health")
def health():
    return {
        "status": "running"
    }