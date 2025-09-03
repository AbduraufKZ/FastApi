from db import TaskOrm, new_session
from sqlalchemy import select
from main import STaskAdd, STask
from typing import List
class TaskRepository:
    @classmethod
    async def add_task(cls, task: STaskAdd) -> int:
        async with new_session() as session:
            data = task.model_dump()
            new_task = TaskOrm(**data)
            session.add(new_task)
            await session.flush()
            await session.commit()
            return new_task.id
    @classmethod
    async def get_tasks(cls) -> List[STask]:
        async with new_session() as session:
            query = select(TaskOrm)
            result = await session.execute(query)
            task_model = result.scalars().all()
            tasks = [STask.model_validate(task_model)]
            return task_model