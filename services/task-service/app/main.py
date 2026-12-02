import logging
import os
import sqlite3
from datetime import datetime, timezone
from typing import List, Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

SERVICE_NAME = os.getenv("SERVICE_NAME", "task-service")
DB_PATH = os.getenv("DB_PATH", "/data/task.db")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)
logger = logging.getLogger(SERVICE_NAME)

app = FastAPI(title="Task Service", version="0.1.0")

TaskStatus = Literal["todo", "doing", "done"]


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    owner_id: int = Field(..., ge=1)
    status: TaskStatus = "todo"


class Task(BaseModel):
    id: int
    title: str
    owner_id: int
    status: TaskStatus
    created_at: str


def get_conn() -> sqlite3.Connection:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                owner_id INTEGER NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()
    logger.info("Database initialized at %s", DB_PATH)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
    logger.info("%s started", SERVICE_NAME)


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": SERVICE_NAME,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "db_path": DB_PATH,
    }


@app.get("/", tags=["meta"])
def root() -> dict:
    return {
        "service": SERVICE_NAME,
        "message": "Task service running",
        "endpoints": ["/health", "/tasks"],
    }


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate) -> Task:
    title = payload.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="title is required")

    created_at = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, owner_id, status, created_at) VALUES (?, ?, ?, ?)",
            (title, payload.owner_id, payload.status, created_at),
        )
        conn.commit()
        task_id = cur.lastrowid

    logger.info("Task created id=%s owner_id=%s", task_id, payload.owner_id)
    return Task(
        id=task_id,
        title=title,
        owner_id=payload.owner_id,
        status=payload.status,
        created_at=created_at,
    )


@app.get("/tasks", response_model=List[Task])
def list_tasks() -> List[Task]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, title, owner_id, status, created_at FROM tasks ORDER BY id DESC"
        ).fetchall()
    return [Task(**dict(row)) for row in rows]