from fastapi import FastAPI

from app.routers.auth_router import router as auth_router

app = FastAPI(
    title="MediAssist AI"
)

app.include_router(auth_router)


@app.get("/")
def home():

    return {
        "message": "MediAssist AI is running"
    }
