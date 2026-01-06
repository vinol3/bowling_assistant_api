from fastapi import APIRouter, UploadFile, File
from app.analysis import analyze_video_file
import shutil
from pathlib import Path

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/analyze")
async def analyze(video: UploadFile = File(...)):
    video_path = UPLOAD_DIR / video.filename

    with open(video_path, "wb") as buffer:
        shutil.copyfileobj(video.file, buffer)

    result = analyze_video_file(video_path)

    video_path.unlink(missing_ok=True)

    return result
