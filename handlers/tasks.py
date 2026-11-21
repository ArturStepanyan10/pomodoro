

from fastapi import APIRouter


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/list", description="Get a list of tasks")
async def list_tasks():
    return {"message": "list of tasks"}


@router.post("/create", description="Create a new task")
async def create_task():
    return {"message": "task created"}
