from fastapi import APIRouter
from services.task_service import TaskService

router = APIRouter()
service = TaskService()


@router.post("/run-task")
def run_task(task_name: str):
    result = service.create_task(task_name)
    return {
        "success": True,
        "data": result
    }
