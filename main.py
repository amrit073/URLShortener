from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from app.utils.database import init_db
from app.models.models import URLCreate, URLInfo
from app.utils.hashids_helper import encode_id, decode_hash
from config import BASE_URL
from app.services.url_service import create_url, get_url_by_id_and_increment

app = FastAPI(title="URL Shortener", description="A simple and elegant URL shortening service")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

init_db()


@app.get("/", response_class=HTMLResponse)
async def get_frontend():
    """Serve the URL shortener frontend."""
    with open("app/static/index.html", "r") as f:
        return HTMLResponse(content=f.read())


@app.post("/shorten", response_model=URLInfo)
def shorten_url(payload: URLCreate):
    row_id = create_url(str(payload.url))
    short_code = encode_id(row_id)
    return URLInfo(short_url=f"{BASE_URL}/{short_code}")


@app.get("/{short_code}")
def redirect_url(short_code: str):
    id = decode_hash(short_code)
    if id is None:
        raise HTTPException(status_code=404, detail="Invalid short URL")

    original_url = get_url_by_id_and_increment(id)
    if not original_url:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(original_url)
