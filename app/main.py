from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Virtual Library API is running"}