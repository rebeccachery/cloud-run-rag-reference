from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles

from app.db import get_connection, init_schema
from app.models import ChatRequest, HealthResponse
from app.rag.chat import stream_answer


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_schema()
    yield


app = FastAPI(title="Ask About Rebecca", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", include_in_schema=False)
def index():
    return StreamingResponse(
        open("app/static/index.html", "rb"), media_type="text/html"
    )


@app.get("/api/health", response_model=HealthResponse)
def health() -> HealthResponse:
    with get_connection() as conn:
        count = conn.execute("SELECT count(*) FROM documents").fetchone()[0]
    return HealthResponse(status="ok", documents_indexed=count)


@app.post("/api/chat")
def chat(request: ChatRequest) -> StreamingResponse:
    def event_stream():
        for token in stream_answer(request.query):
            yield token

    return StreamingResponse(event_stream(), media_type="text/plain")
