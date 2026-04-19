import fastapi
app = fastapi.FastAPI()
@app.get("/")
def home():
    return {"message":"smart-resume starts working"}