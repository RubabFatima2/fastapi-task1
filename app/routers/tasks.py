from typing import Optional

from fastapi import APIRouter, HTTPException, Response, status

from app.schemas.task import TaskCreate, TaskUpdate
from app.services.task_service import (
    get_tasks,
    get_task,
    create_task,
    edit_task,
    remove_task,
    task_statistics,
)

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"],
)


# Get all tasks
@router.get("")
async def get_all(
    search: Optional[str] = None,
    done: Optional[bool] = None,
):
    return get_tasks(search, done)


# Get task by ID
@router.get("/{task_id}")
async def get_by_id(task_id: int):

    task = get_task(task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found",
        )

    return task


# Create task
@router.post("", status_code=status.HTTP_201_CREATED)
async def create(task: TaskCreate):

    try:
        new_task = create_task(task.title, task.done)

        return {
            "message": "Task created successfully",
            "task": new_task,
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


# Update task
@router.put("/{task_id}")
async def update(task_id: int, task: TaskUpdate):

    try:
        updated_task = edit_task(
            task_id,
            task.title,
            task.done,
        )

        if updated_task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task {task_id} not found",
            )

        return {
            "message": "Task updated successfully",
            "task": updated_task,
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


# Delete task
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(task_id: int):

    deleted = remove_task(task_id)

    if deleted == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)


# Task statistics
@router.get("/stats")
async def statistics():
    return task_statistics()