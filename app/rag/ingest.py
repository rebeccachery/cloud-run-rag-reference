from pathlib import Path

from app.config import get_settings
from app.db import get_connection
from app.rag.embeddings import embed_texts


def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    words = text.split()
    if not words:
        return []

    chunks = []
    step = max(chunk_size - overlap, 1)
    for start in range(0, len(words), step):
        chunk = " ".join(words[start : start + chunk_size])
        if chunk:
            chunks.append(chunk)
        if start + chunk_size >= len(words):
            break
    return chunks


def ingest_file(path: Path) -> int:
    settings = get_settings()
    text = path.read_text(encoding="utf-8")
    chunks = chunk_text(text, settings.chunk_size, settings.chunk_overlap)
    if not chunks:
        return 0

    vectors = embed_texts(chunks)
    source = path.stem

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM documents WHERE source = %s", (source,))
            cur.executemany(
                """
                INSERT INTO documents (source, chunk_index, chunk_text, embedding)
                VALUES (%s, %s, %s, %s)
                """,
                [
                    (source, i, chunk, vector)
                    for i, (chunk, vector) in enumerate(zip(chunks, vectors))
                ],
            )
    return len(chunks)


def ingest_directory(directory: Path) -> dict[str, int]:
    results = {}
    for path in sorted(directory.glob("*.md")):
        results[path.stem] = ingest_file(path)
    return results
