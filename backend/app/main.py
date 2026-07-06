from fastapi import FastAPI

app = FastAPI(
    title="Enterprise AI Business Intelligence Copilot",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Enterprise AI Business Intelligence Copilot 🚀"
    }