from fastapi import FastAPI

from . import models  # noqa: F401  确保模型在 create_all 前被加载
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="智能笔记检索系统")


@app.get("/")
def health():
    return {"status": "ok"}
