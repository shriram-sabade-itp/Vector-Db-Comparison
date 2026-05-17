# Edge Case Matrix — Vector DB Benchmarking Tool

| Module | Edge Case | Handling Strategy |
|---|---|---|
| File Upload | No file uploaded | Show Streamlit warning and stop execution |
| File Loader | Unsupported file type | Reject non-TXT/PDF files |
| File Loader | Empty file | Skip processing and notify user |
| File Loader | Corrupted PDF | Catch extraction exception safely |
| Semantic Chunking | Very small text | Return single chunk |
| Semantic Chunking | No valid sentences found | Return empty chunk list |
| Semantic Chunking | Extremely high similarity threshold | Create smaller topic-specific chunks |
| Semantic Chunking | Extremely low similarity threshold | Merge related sentences into larger chunks |
| Embeddings | Empty chunk passed to SBERT | Skip invalid chunks |
| Embeddings | Model loading failure | Raise controlled initialization error |
| Query Generation | Fewer chunks than expected | Dynamically limit generated queries |
| Ground Truth | Query/chunk count mismatch | Use minimum valid length |
| PGVector | pgvector extension missing | Auto-create extension during setup |
| PGVector | Vector dimension mismatch | Validate embedding dimensions before insert |
| ChromaDB | Duplicate IDs | Generate unique IDs automatically |
| Qdrant | Collection already exists | Recreate or clear collection safely |
| Benchmark Runner | Database connection failure | Skip DB and continue remaining benchmarks |
| Query Benchmark | Empty search results | Return zero recall gracefully |
| Recall Evaluation | Exact text mismatch | Use partial semantic matching |
| Memory Profiling | Negative memory delta | Use peak memory monitoring instead |
| Visualization | Missing benchmark metric | Fill missing values safely |
| Streamlit UI | Large uploaded documents | Use chunk previews instead of full rendering |
| Docker | Qdrant/Postgres container not running | Show connection error with startup instructions |
| Benchmarking | Re-running benchmarks | Clear DB collections/tables before insertion |