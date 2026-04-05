from fastapi import FastAPI
from app.routes.slack import router
from app.config.settings import validate_settings

# Validate config BEFORE app starts
validate_settings()

app = FastAPI()

app.include_router(router)


@app.get("/")
async def root():
    return {"message": "OpsBot server is running"}


@app.get("/health")
def health():
    return {"status": "ok"}