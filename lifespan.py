
from fastapi import FastAPI

from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI
from sqlalchemy import text

from database.database import engine
from database.dependencies import DBSession


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))

        print("PostgreSQL connected successfully")

        yield

    finally:
        await engine.dispose()