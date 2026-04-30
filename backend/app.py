from fastapi import FastAPI
from api.task_api import router as task_router
from database.db import engine
from database.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="多Agent协同运营自动化系统")

app.include_router(task_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "system running"}
