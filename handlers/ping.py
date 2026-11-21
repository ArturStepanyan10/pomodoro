

from fastapi import APIRouter


router = APIRouter(prefix="/ping", tags=["ping"])


@router.get("/db", description="Check if the database is working")
async def ping_db():
    return {"message": "db is working"}


@router.get("/app", description="Check if the app is working")
async def ping_app():
    return {"message": "app is working"}
