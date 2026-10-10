from app.rag.chat import build_context_block
from app.rag.retriever import RetrievedChunk


def test_build_context_block_empty():
    assert build_context_block([]) == "(no relevant context found)"


def test_build_context_block_includes_source_and_text():
    chunks = [RetrievedChunk(source="polyflow", chunk_text="built an eval harness", score=0.9)]
    block = build_context_block(chunks)
    assert "[source: polyflow]" in block
    assert "built an eval harness" in block


def test_build_context_block_joins_multiple_chunks():
    chunks = [
        RetrievedChunk(source="a", chunk_text="first", score=0.9),
        RetrievedChunk(source="b", chunk_text="second", score=0.8),
    ]
    block = build_context_block(chunks)
    assert "[source: a]" in block
    assert "[source: b]" in block
