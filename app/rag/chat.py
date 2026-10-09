from collections.abc import Iterator

import anthropic

from app.config import get_settings
from app.rag.retriever import RetrievedChunk, retrieve

SYSTEM_PROMPT = """You are an assistant answering questions about Rebecca Chery's engineering \
background and projects, for people evaluating her for Forward Deployed Engineer, AI/ML Engineer, \
Full-Stack Engineer, and Founding Engineer roles.

Answer only using the context chunks provided below. If the context doesn't contain the answer, \
say so plainly instead of guessing. Cite the source document name in parentheses after claims \
drawn from it. Keep answers concise and concrete — prefer specific numbers and project names \
over generalities."""


def build_context_block(chunks: list[RetrievedChunk]) -> str:
    if not chunks:
        return "(no relevant context found)"
    return "\n\n".join(f"[source: {c.source}]\n{c.chunk_text}" for c in chunks)


def stream_answer(query: str) -> Iterator[str]:
    settings = get_settings()
    if not settings.anthropic_api_key:
        yield (
            "ANTHROPIC_API_KEY is not configured on this deployment, so I can't generate an "
            "answer. Here is the raw retrieved context instead:\n\n"
        )
        for chunk in retrieve(query):
            yield f"[{chunk.source}] {chunk.chunk_text[:300]}...\n\n"
        return

    chunks = retrieve(query)
    context = build_context_block(chunks)
    client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

    with client.messages.stream(
        model=settings.anthropic_model,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {query}",
            }
        ],
    ) as stream:
        yield from stream.text_stream
