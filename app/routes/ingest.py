from fastapi import APIRouter, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import shutil
import os

router = APIRouter()
templates = Jinja2Templates(directory="templates")

UPLOAD_DIR = "upload"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/ingest", response_class=HTMLResponse)
async def ingest_form(request: Request, file: UploadFile = File(...)):
    try:
        file_location = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return templates.TemplateResponse(
            "upload_success.html",
            {"request": request, "filename": file.filename}
        )

    except Exception as e:
        return templates.TemplateResponse(
            "upload_error.html",
            {"request": request, "error": str(e)}
        )

    finally:
        await file.close()