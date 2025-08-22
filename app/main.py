from fastapi import FastAPI
from app.core.config import settings
from app.api.routers import health as health_router

app = FastAPI(title=settings.app_name)

app.include_router(health_router.router, prefix="/api")

@app.get("/")
def root():
    return {"app": settings.app_name, "env": settings.app_env}
