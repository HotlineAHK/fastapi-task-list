from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Список задач")

tasks: list[dict] = []


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False


@app.get("/")
def root():
    return {"message": "Мой список задач"}


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    item = {"id": len(tasks) + 1, "title": task.title, "completed": task.completed}
    tasks.append(item)
    return item


@app.get("/tasks")
def list_tasks():
    return tasks
