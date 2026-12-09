from itertools import count
from fastapi import FastAPI, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Task Manager API",
    version="1.0.0",
)


# Esquema de entrada (lo que envía el usuario)
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100, examples=["Estudiar FastAPI"])
    description: str | None = Field(default=None, max_length=300)
    completed: bool = False


# Esquema de salida (incluye el ID generado por el servidor)
class Task(TaskCreate):
    id: int


# Base de datos temporal en memoria
tasks_db: list[Task] = []
id_counter = count(1)


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    new_task = Task(id=next(id_counter), **task_data.model_dump())
    tasks_db.append(new_task)
    return new_task


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    return tasks_db