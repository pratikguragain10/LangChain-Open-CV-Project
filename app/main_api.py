from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os

from app.routes.ingest import router as IngestRouter
from app.routes.ask import router as AskRouter

os.makedirs("upload", exist_ok=True)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def upload_form(request: Request):
    return templates.TemplateResponse(
        "upload_form.html",
        {"request": request}
    )

app.include_router(IngestRouter)
app.include_router(AskRouter)
