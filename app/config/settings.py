PG_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "vector_db",
    "user": "postgres",
    "password": "postgres"
}

QDRANT_CONFIG = {
    "host": "localhost",
    "port": 6333
}

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

VECTOR_DIMENSION = 384

TOP_K = 5

SIMILARITY_THRESHOLD = 0.65