from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
from contextlib import asynccontextmanager
from db import create_tables, delete_tables
from router import router as tasks_router



@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    print("DB is ready")
    yield
    await delete_tables()
    print("DB is deleted")
app = FastAPI(lifespan=lifespan)
app.include_router(tasks_router)


# ---- API ----
class STaskAdd(BaseModel):
    name: str
    description: str | None = None

@app.get("/")
async def home():
    return {"data":"FastApi"}

@app.post("/")
async def add_task(task:STaskAdd):
    return {"data": task}

class STask(STaskAdd):
    id: int
    model_config = ConfigDict(from_attribute=True)

class STaskId(BaseModel):
    id: int


