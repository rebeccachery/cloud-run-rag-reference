#!/usr/bin/env python3
"""Ingest markdown docs from data/docs into the documents table."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.db import init_schema  # noqa: E402
from app.rag.ingest import ingest_directory  # noqa: E402

DOCS_DIR = Path(__file__).resolve().parents[1] / "data" / "docs"


def main() -> None:
    init_schema()
    results = ingest_directory(DOCS_DIR)
    total = sum(results.values())
    for source, count in results.items():
        print(f"  {source}: {count} chunks")
    print(f"Ingested {total} chunks from {len(results)} documents.")


if __name__ == "__main__":
    main()
