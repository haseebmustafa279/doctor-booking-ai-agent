from fastapi import APIRouter

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)

@router.get("/test")
def test():
    return {
        "message": "Authentication Router Working"
    }