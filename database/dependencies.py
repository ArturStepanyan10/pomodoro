from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import session_factory



async def get_db() -> AsyncIterator[AsyncSession]:
    async with session_factory() as session:
        yield session


DBSession = Annotated[AsyncSession, Depends(get_db)]