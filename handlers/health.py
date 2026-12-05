

from fastapi import APIRouter
from sqlalchemy import text
from database.dependencies import DBSession

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/")
async def health():
    return {"status": "ok"}


@router.get("/health/db")
async def health_db(db: DBSession):
    await db.execute(text("SELECT 1"))

    return {"database": "connected"}
