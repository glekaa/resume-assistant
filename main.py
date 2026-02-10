from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from app.api.resume import router
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    Path(settings.app.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
    Path(settings.chroma.PERSIST_DIR).mkdir(parents=True, exist_ok=True)
    yield


app = FastAPI(title="Resume Assistant", lifespan=lifespan)
app.include_router(router)
