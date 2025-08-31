from fastapi import FastAPI
from app.config import settings
from app.db import engine, Base
from app.api.routes import router as movies_router

app = FastAPI(title=settings.APP_NAME, version="1.0.0")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(movies_router)

@app.get("/")
def root():
    return {"status": "ok", "service": settings.APP_NAME}
