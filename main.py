
from fastapi import FastAPI
from handlers import routers
from lifespan import lifespan


app = FastAPI(
    title="Pomodoro API",
    lifespan=lifespan,
)


for router in routers:
    app.include_router(router)