from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI(title="AI Code Review Agent")

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "title": "AI Code Review Dashboard"
        }
    )

@app.get("/api/reviews")
async def get_reviews():
    # Fetch review history from database
    return {"reviews": []}

@app.post("/api/trigger-review")
async def trigger_review(repo: str, pr: int):
    # Manually trigger review
    return {"status": "started"}
