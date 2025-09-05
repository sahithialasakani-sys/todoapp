from typing import List
from sqlmodel import select
from backend.db import get_session
from backend.models import Task

class TaskService:
    def list(self) -> List[Task]:
        with get_session() as s:
            return list(s.exec(select(Task).order_by(Task.id.desc())))

    def add(self, title: str) -> Task:
        title = (title or "").strip()
        if not title:
            raise ValueError("title required")
        with get_session() as s:
            t = Task(title=title)
            s.add(t)
            s.commit()
            s.refresh(t)
            return t

    def toggle(self, task_id: int) -> Task:
        with get_session() as s:
            t = s.get(Task, task_id)
            if not t:
                raise ValueError("not found")
            t.done = not t.done
            s.add(t)
            s.commit()
            s.refresh(t)
            return t

    def delete(self, task_id: int) -> None:
        with get_session() as s:
            t = s.get(Task, task_id)
            if not t:
                raise ValueError("not found")
            s.delete(t)
            s.commit()
