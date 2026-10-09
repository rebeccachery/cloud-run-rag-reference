from dataclasses import dataclass

from app.config import get_settings
from app.db import get_connection
from app.rag.embeddings import embed_query


@dataclass
class RetrievedChunk:
    source: str
    chunk_text: str
    score: float


def retrieve(query: str, top_k: int | None = None) -> list[RetrievedChunk]:
    settings = get_settings()
    k = top_k or settings.top_k
    query_vector = embed_query(query)

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT source, chunk_text, 1 - (embedding <=> %s::vector) AS score
            FROM documents
            ORDER BY embedding <=> %s::vector
            LIMIT %s
            """,
            (query_vector, query_vector, k),
        ).fetchall()

    return [RetrievedChunk(source=r[0], chunk_text=r[1], score=r[2]) for r in rows]
