import logging
import os
import sqlite3
from datetime import datetime, timezone
from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

SERVICE_NAME = os.getenv("SERVICE_NAME", "user-service")
DB_PATH = os.getenv("DB_PATH", "/data/user.db")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)
logger = logging.getLogger(SERVICE_NAME)

app = FastAPI(title="User Service", version="0.1.0")


class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., min_length=3, max_length=200)


class User(BaseModel):
    id: int
    name: str
    email: str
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
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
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
        "message": "User service running",
        "endpoints": ["/health", "/users"],
    }


@app.post("/users", response_model=User, status_code=201)
def create_user(payload: UserCreate) -> User:
    name = payload.name.strip()
    email = payload.email.strip().lower()
    if not name:
        raise HTTPException(status_code=400, detail="name is required")
    if "@" not in email:
        raise HTTPException(status_code=400, detail="email must contain @")

    created_at = datetime.now(timezone.utc).isoformat()
    try:
        with get_conn() as conn:
            cur = conn.execute(
                "INSERT INTO users (name, email, created_at) VALUES (?, ?, ?)",
                (name, email, created_at),
            )
            conn.commit()
            user_id = cur.lastrowid
    except sqlite3.IntegrityError:
        logger.warning("Duplicate email rejected: %s", email)
        raise HTTPException(status_code=409, detail="email already exists")

    logger.info("User created id=%s email=%s", user_id, email)
    return User(id=user_id, name=name, email=email, created_at=created_at)


@app.get("/users", response_model=List[User])
def list_users() -> List[User]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, name, email, created_at FROM users ORDER BY id DESC"
        ).fetchall()
    return [User(**dict(row)) for row in rows]