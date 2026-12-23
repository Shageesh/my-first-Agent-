import sys
from pathlib import Path

# Ensure project root is on sys.path when running this module as a script
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from backend.database import db_session, init_db
from backend.models import ChatMessage, ChatSession
from backend.schemas import ChatRequest, ChatResponse, MessageResponse, SessionResponse
from chat_service import ask_graph


app = FastAPI(title="LangGraph Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5175",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db_ready = False


@app.on_event("startup")
def startup():
    global db_ready

    try:
        init_db()
        db_ready = True
    except Exception as exc:
        # Log the exception so it's easier to debug startup failures
        try:
            import traceback

            traceback.print_exc()
        except Exception:
            pass

        # Mark database as unavailable on any startup error
        db_ready = False


@app.get("/health")
def health():
    return {
        "status": "ok",
        "database": "connected" if db_ready else "unavailable",
    }


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    if not db_ready:
        raise HTTPException(status_code=503, detail="Database is not available.")

    message = payload.message.strip()

    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    try:
        with db_session() as db:
            session = db.scalar(
                select(ChatSession).where(ChatSession.thread_id == payload.thread_id)
            )

            if session is None:
                session = ChatSession(
                    thread_id=payload.thread_id,
                    title=message[:80],
                )
                db.add(session)
                db.flush()

            db.add(
                ChatMessage(
                    session_id=session.id,
                    role="user",
                    content=message,
                )
            )

            answer = ask_graph(message, thread_id=payload.thread_id)

            db.add(
                ChatMessage(
                    session_id=session.id,
                    role="assistant",
                    content=answer,
                )
            )

        return ChatResponse(answer=answer, thread_id=payload.thread_id)
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=503, detail="Database is not available.") from exc


@app.get("/sessions", response_model=list[SessionResponse])
def sessions():
    if not db_ready:
        raise HTTPException(status_code=503, detail="Database is not available.")

    with db_session() as db:
        return db.scalars(
            select(ChatSession).order_by(ChatSession.updated_at.desc())
        ).all()


@app.get("/sessions/{thread_id}/messages", response_model=list[MessageResponse])
def messages(thread_id: str):
    if not db_ready:
        raise HTTPException(status_code=503, detail="Database is not available.")

    with db_session() as db:
        session = db.scalar(select(ChatSession).where(ChatSession.thread_id == thread_id))

        if session is None:
            return []

        return db.scalars(
            select(ChatMessage)
            .where(ChatMessage.session_id == session.id)
            .order_by(ChatMessage.created_at.asc())
        ).all()
