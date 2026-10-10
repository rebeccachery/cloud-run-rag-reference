from app.rag.ingest import chunk_text


def test_empty_text_produces_no_chunks():
    assert chunk_text("", chunk_size=100, overlap=10) == []


def test_short_text_is_a_single_chunk():
    text = "one two three four five"
    chunks = chunk_text(text, chunk_size=100, overlap=10)
    assert chunks == [text]


def test_long_text_is_split_with_overlap():
    words = [f"w{i}" for i in range(50)]
    text = " ".join(words)
    chunks = chunk_text(text, chunk_size=20, overlap=5)

    assert len(chunks) > 1
    # every word appears somewhere in the chunked output
    seen = " ".join(chunks).split()
    assert set(words) <= set(seen)
    # consecutive chunks overlap
    first_words = chunks[0].split()
    second_words = chunks[1].split()
    assert first_words[-5:] == second_words[:5]


def test_chunks_respect_requested_size():
    words = [f"w{i}" for i in range(100)]
    text = " ".join(words)
    chunks = chunk_text(text, chunk_size=30, overlap=0)
    for chunk in chunks[:-1]:
        assert len(chunk.split()) == 30
