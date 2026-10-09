# Audio Memory Map

**Problem:** personal audio memories lose place and context over time.

**What was built:** a spatial audio app for recording, transcribing, and geotagging voice memories on a map, with
unified local/cloud storage (PostgreSQL + pgvector for semantic retrieval, AWS S3 for audio blobs) behind a clean
API layer.

**Learned:** unified local/cloud storage and clean API boundaries matter as much as the map UI itself — the
unglamorous plumbing is what makes the feature reliable.

**Stack:** Python, FastAPI, PostgreSQL, pgvector, AWS S3.
