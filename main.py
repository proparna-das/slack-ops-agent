from fastapi import FastAPI
from app.routes.slack import router

app = FastAPI()

app.include_router(router)


@app.get("/")
async def root():
    return {"message": "OpsBot server is running"}