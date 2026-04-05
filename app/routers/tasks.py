from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app import models, schemas, auth
from app.database import get_db

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

# 1. CREATE A TASK
@router.post("/", response_model=schemas.Task, status_code=status.HTTP_201_CREATED)
async def create_task(
    task: schemas.TaskCreate, 
    db: AsyncSession = Depends(get_db), 
    current_user: models.User = Depends(auth.get_current_user) 
):
    new_task = models.Task(
        title=task.title,
        description=task.description,
        is_completed=task.is_completed,
        project_id=task.project_id,
        owner_id=current_user.id 
    )
    
    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)
    return new_task

# 2. GET ALL MY TASKS
@router.get("/", response_model=List[schemas.Task])
async def get_my_tasks(
    db: AsyncSession = Depends(get_db), 
    current_user: models.User = Depends(auth.get_current_user)
):
    result = await db.execute(select(models.Task).where(models.Task.owner_id == current_user.id))
    tasks = result.scalars().all()
    return tasks

# 3. UPDATE A TASK
@router.put("/{task_id}", response_model=schemas.Task)
async def update_task(
    task_id: int, 
    task_update: schemas.TaskUpdate, 
    db: AsyncSession = Depends(get_db), 
    current_user: models.User = Depends(auth.get_current_user)
):
    result = await db.execute(select(models.Task).where(models.Task.id == task_id))
    task = result.scalars().first()

    if task is None or task.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    update_data = task_update.model_dump(exclude_unset=True) 
    for key, value in update_data.items():
        setattr(task, key, value)

    await db.commit()
    await db.refresh(task)
    return task

# 4. DELETE A TASK
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int, 
    db: AsyncSession = Depends(get_db), 
    current_user: models.User = Depends(auth.get_current_user)
):
    result = await db.execute(select(models.Task).where(models.Task.id == task_id))
    task = result.scalars().first()

    if task is None or task.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    await db.delete(task)
    await db.commit()
    
    return Response(status_code=status.HTTP_204_NO_CONTENT)