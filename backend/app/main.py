from fastapi import FastAPI, HTTPException, Response, status
from schemas import TaskCreate, TaskResponse, TaskUpdate


app = FastAPI()

# Temporary in-memory storage
tasks: list[TaskResponse] = []
next_id = 1

# READ
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
  for task in tasks:
    if task.id == task_id:
      return task

  raise HTTPException(status_code=404, detail="Task not found")

# READ ALL
@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
  return tasks
  
  # return {"message": "Getting all tasks"}

# CREATE
@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate):
  global next_id

  new_task = TaskResponse(
    id=next_id,
    title=task.title,
    description=task.description,
    is_completed=False
  )

  tasks.append(new_task)
  next_id += 1

  return new_task

  # return {"message": "Creating a task"}

# UPDATE
@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate):
  # Find the task
  for index, existing_task in enumerate(tasks):
    if existing_task.id == task_id:

      # Get only the fields provided by the Client
      update_data = task_update.model_dump(exclude_unset=True)

      # Merging data
      merged_data = {
        **existing_task.model_dump(),
        **update_data
      }

      # Merge existing data with updated data
      updated_task = TaskResponse.model_validate(merged_data)

      # Replace the old task
      tasks[index] = updated_task

      return updated_task

  raise HTTPException(status_code=404, detail="Task not found")

  # return {"message": f"Updating task {task_id}"}

# DELETE
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):

  for task in tasks:
    if task.id == task_id:
      tasks.remove(task)

      return Response(status_code=status.HTTP_204_NO_CONTENT)

  raise HTTPException(status_code=404, detail="Task not found")

  # return {"message": f"Deleting task {task_id}"}