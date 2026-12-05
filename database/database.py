from settings import settings
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase


engine = create_async_engine(
    url=settings.db.DATABASE_URL,
    echo=settings.debug,
    pool_pre_ping=True,
)

session_factory = async_sessionmaker(
    bind=engine,
    # Чтобы объекты не терялись после коммита, нужно установить expire_on_commit в False
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass