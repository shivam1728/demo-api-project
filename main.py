from fastapi import FastAPI

app = FastAPI(title="Demo API Project")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/greet")
def greet(name: str = "world"):
    return {"message": f"Hello, {name}!"}

# Run with: uvicorn main:app --reload
