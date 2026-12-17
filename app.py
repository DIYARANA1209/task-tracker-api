
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI(title="Task Tracker API")

tasks = []

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["Pending", "in_progress", "completed"]

@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task)
    return {
        "message": "Task added successfully",
        "task": task
    }

@app.get("/tasks")
def get_tasks(status: str = None):
    if status:
        return [task for task in tasks if task.status == status]
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/status")
def update_status(
    task_id: int,
    status: Literal["Pending", "in_progress", "completed"]
):
    for task in tasks:
        if task.task_id == task_id:
            task.status = status
            return {"message": "Status updated", "task": task}

    raise HTTPException(status_code=404, detail="Task not found")
