from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401
from app.database import Base, engine
from app.routers import prompts


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Prompt Library API",
    description="Store, tag and filter reusable AI prompts.",
    version="0.1.0",
    lifespan=lifespan,
)
app.include_router(prompts.router)
