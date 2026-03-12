from fastapi import FastAPI

app = FastAPI(title="Compliance Photo Gallery v3")

@app.get("/")
def read_root():
    return {"message": "Welcome to Compliance Photo Gallery v3"}
