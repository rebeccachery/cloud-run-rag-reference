from pydantic import BaseModel


class ChatRequest(BaseModel):
    query: str


class HealthResponse(BaseModel):
    status: str
    documents_indexed: int
