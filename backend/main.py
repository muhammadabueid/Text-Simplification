import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from backend import config
from backend.api.routes import router
from backend.services.simplifier import service

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

@asynccontextmanager
async def lifespan(app):
    service.load()  # once, at startup
    yield

app = FastAPI(title="SimpleText API", version="1.0.0", lifespan=lifespan,
              description="English text simplification for non-native readers.")
app.add_middleware(CORSMiddleware, allow_origins=config.CORS_ORIGINS, allow_methods=["*"], allow_headers=["*"])

@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    msg = "; ".join(e["msg"].replace("Value error, ", "") for e in exc.errors())
    return JSONResponse(status_code=422, content={"detail": msg})

app.include_router(router)
if config.FRONTEND_DIR.exists():  # serve the UI from the same origin: http://127.0.0.1:8000/
    app.mount("/", StaticFiles(directory=config.FRONTEND_DIR, html=True), name="frontend")
