from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import engine, Base
from app import models
from app.routers import users # <-- NEW IMPORT
from app.routers import tasks
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="Complex Todo API", lifespan=lifespan)

# <-- REGISTER THE ROUTER HERE -->
app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Database and API are running!"}