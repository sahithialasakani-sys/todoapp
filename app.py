from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from pydantic import BaseModel
from typing import List

from backend.service import TaskService

app = FastAPI(title="ToDo API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

svc = TaskService()

class TaskIn(BaseModel):
    title: str

class TaskOut(BaseModel):
    id: int
    title: str
    done: bool

@app.get("/api/tasks", response_model=List[TaskOut])
def list_tasks():
    return svc.list()

@app.post("/api/tasks", response_model=TaskOut)
def add_task(task: TaskIn):
    return svc.add(task.title)

@app.patch("/api/tasks/{task_id}", response_model=TaskOut)
def toggle_task(task_id: int):
    try:
        return svc.toggle(task_id)
    except ValueError as e:
        raise HTTPException(404, str(e))

@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: int):
    try:
        svc.delete(task_id)
        return {"ok": True}
    except ValueError as e:
        raise HTTPException(404, str(e))

# ---- Dash frontend ----
from dash import Dash
from frontend.layout import build_layout
from frontend.callbacks import register_callbacks

dash_app = Dash(__name__, requests_pathname_prefix="/")
dash_app.layout = build_layout()
register_callbacks(dash_app)

app.mount("/dash", WSGIMiddleware(dash_app.server))
