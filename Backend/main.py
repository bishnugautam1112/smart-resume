import fastapi
import fitz
app = fastapi.FastAPI()
@app.get("/")
def home():
    return {"message":"smart-resume starts working"}
    
@app.post("/upload-resume")
async def Upload(file:fastapi.UploadFile):
    byte =  await file.read()
    content = fitz.open(stream=byte , filetype="pdf")
    text = ""
    for page in content:
        text = text + page.get_text()
    return {" filename  ": file.filename , "Content":text}
    