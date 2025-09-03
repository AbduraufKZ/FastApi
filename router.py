from fastapi import APIRouter
from repository import TaskRepository
from main import  STask, STaskAdd, STaskId
from typing import List

router = APIRouter(
    prefix="/tasks",
    tags=["Tasklar"]
)

@router.post("")
async def add_task(task: STaskAdd ) -> STaskId:
    new_task_id = await TaskRepository.add_task(task)
    return {"id" : new_task_id}

@router.get("")
async def get_tasks() -> List[STask]:
    tasks = await TaskRepository.get_tasks()
    return tasks
