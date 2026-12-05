from fastapi import FastAPI


app = FastAPI()

# READ
@app.get("/tasks")
def get_tasks():
  return {"message": "Getting all tasks"}

# CREATE
@app.post("/tasks")
def create_task():
  return {"message": "Creating a task"}

# UPDATE
@app.put("/tasks/{task_id}")
def update_task(task_id: int):
  return {"message": f"Updating task {task_id}"}

# DELETE
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
  return {"message": f"Deleting task {task_id}"}