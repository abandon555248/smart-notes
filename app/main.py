from fastapi import FastAPI

app = FastAPI(title="智能笔记检索系统")


@app.get("/")
def health():
    return {"status": "ok"}
