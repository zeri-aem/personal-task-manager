from fastapi import FastAPI, HTTPException, Response, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
import logging

# from app.database import get_db
# from app.models import Task
# from app.schemas import TaskCreate, TaskResponse, TaskUpdate

from backend.app.database import get_db
from backend.app.models import Task
from backend.app.schemas import TaskCreate, TaskResponse, TaskUpdate

# For logging (backend errors)
logger = logging.getLogger(__name__)

# Initializing FastAPI
app = FastAPI()

# Configuring CORS (This will let the frontend communicate with the backend)
app.add_middleware(
  CORSMiddleware,
  allow_origins=[
    "http://localhost:5173",
  ],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"]
)

# Temporary in-memory storage
# tasks: list[TaskResponse] = []
# next_id = 1

# READ
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
  # for task in tasks:
  #   if task.id == task_id:
  #     return task

  try:
    task = db.query(Task).filter(Task.id == task_id).first()
    
    if not task:
      raise HTTPException(status_code=404, detail="Task not found")
    
    return task
  except SQLAlchemyError:
    logger.exception("Database error while retrieving the task")
    
    raise HTTPException(
      status_code=500,
      detail="Database operation failed"
    )
    

# READ ALL
@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
  # return tasks

  try:
    tasks = db.query(Task).all()
    
    return tasks
  except SQLAlchemyError:
    logger.exception("Database error while retrieving the task")

    raise HTTPException(
      status_code=500,
      detail="Database operation failed"
    )
  
  # return {"message": "Getting all tasks"}

# CREATE
@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
  # global next_id

  # new_task = TaskResponse(
  #   # id=next_id,
  #   title=task.title,
  #   description=task.description,
  #   is_completed=False
  # )

  new_task = Task(
    title=task.title,
    description=task.description,
    is_completed=False
  )

  # tasks.append(new_task)
  # next_id += 1

  try:
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
  
    return new_task
  except IntegrityError:
    db.rollback()

    logger.exception("Input from frontend violated constraint of the database")

    raise HTTPException(
      status_code=409,
      detail="A database constraint was violated"
    )
  except SQLAlchemyError:
    db.rollback()

    logger.exception("Database error while creating the task")

    raise HTTPException(
      status_code=500,
      detail="Database operation failed"
    )

  # return {"message": "Creating a task"}

# UPDATE
@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db)):
  # Find the task
  # for index, existing_task in enumerate(tasks):
  #   if existing_task.id == task_id:

  #     # Get only the fields provided by the Client
  #     update_data = task_update.model_dump(exclude_unset=True)

  #     # Merging data
  #     merged_data = {
  #       **existing_task.model_dump(),
  #       **update_data
  #     }

  #     # Merge existing data with updated data
  #     updated_task = TaskResponse.model_validate(merged_data)

  #     # Replace the old task
  #     tasks[index] = updated_task

  #     return updated_task

  # raise HTTPException(status_code=404, detail="Task not found")

  # return {"message": f"Updating task {task_id}"}

  # Find the existing task from the database
  # Filter the task with task_id with first()
  # Get update_data from the request
  # Create a merged data: merging existing task and update_data

  try:
    existing_task = db.query(Task).filter(Task.id == task_id).first()

    if not existing_task:
      raise HTTPException(status_code=404, detail="Task not found")

    # Get only the fields provided by the Client
    update_data = task_update.model_dump(exclude_unset=True)

    # Update the existing_task directly
    for key, value in update_data.items():
      setattr(existing_task, key, value)

    db.commit()
    db.refresh(existing_task)

    return existing_task
  except IntegrityError:
    db.rollback()

    logger.exception("Input violated constraint of the database")

    raise HTTPException(
      status_code=409,
      detail="A database constraint was violated"
    )
  except SQLAlchemyError:
    db.rollback()

    logger.exception("Database operation failed")

    raise HTTPException(
      status_code=500,
      detail="Database operation failed"
    )
  

# DELETE
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):

  # for task in tasks:
  #   if task.id == task_id:
  #     tasks.remove(task)

  #     return Response(status_code=status.HTTP_204_NO_CONTENT)

  # raise HTTPException(status_code=404, detail="Task not found")

  try:
    task = db.query(Task).filter(Task.id == task_id).first()
  
    if not task:
      raise HTTPException(status_code=404, detail="Task not found")
  
    db.delete(task)
    db.commit()
  
    return Response(status_code=status.HTTP_204_NO_CONTENT)
  except SQLAlchemyError:
    db.rollback()

    raise HTTPException(
      status_code=500,
      detail="Database operation failed"
    )

  # return {"message": f"Deleting task {task_id}"}