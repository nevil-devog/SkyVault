from fastapi import FastAPI, Path
from fastapi import HTTPException

app = FastAPI()

files = {
    1: {"name": "lecture_notes.pdf", "size": 5000, "is_public": False},
    2: {"name": "photo.png", "size": 12000, "is_public": True},
    3: {"name": "report.docx", "size": 8500, "is_public": False}
}

@app.get("/")
def root():
    return {"message": "Welcome to SkyVault"}

@app.get("/files/{file_id}")
def get_file(file_id: int = Path(gt=0)):
    if file_id not in files:
        raise HTTPException(status_code=404, detail="File not found")
    
    return files[file_id]