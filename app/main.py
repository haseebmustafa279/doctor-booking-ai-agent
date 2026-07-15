from fastapi import FastAPI
from app.routers import auth_router

app = FastAPI(
    title="Doctor Booking AI",
    version="1.0.0"
)

app.include_router(auth_router.router)


@app.get("/")
def home():
    return {
        "message": "Doctor Booking AI Running"
    }