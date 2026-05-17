import psycopg2

from config.settings import PG_CONFIG
from db_clients.base_client import BaseVectorDB


class PGVectorClient(BaseVectorDB):

    def __init__(self):

        self.conn = psycopg2.connect(**PG_CONFIG)
        self.cursor = self.conn.cursor()

    # -----------------------------------
    # INSERT
    # -----------------------------------
    def insert(self, ids, texts, embeddings):

        for text, emb in zip(texts, embeddings):

            self.cursor.execute(
                """
                INSERT INTO documents (content, embedding)
                VALUES (%s, %s)
                """,
                (
                    text,
                    emb.tolist()
                )
            )

        self.conn.commit()

        # -----------------------------------
    # SEARCH
    # -----------------------------------
    def search(self, query_embedding, top_k=5):

        # Convert numpy vector to pgvector string format
        query_vector = str(query_embedding.tolist())

        self.cursor.execute(
            """
            SELECT
                id,
                content,
                embedding <-> %s::vector AS distance
            FROM documents
            ORDER BY embedding <-> %s::vector
            LIMIT %s;
            """,
            (
                query_vector,
                query_vector,
                top_k
            )
        )

        return self.cursor.fetchall()

    # -----------------------------------
    # CLEAR
    # -----------------------------------
    def clear(self):

        self.cursor.execute(
            "DELETE FROM documents;"
        )

        self.conn.commit()

    # -----------------------------------
    # COUNT
    # -----------------------------------
    def count(self):

        self.cursor.execute(
            "SELECT COUNT(*) FROM documents;"
        )

        return self.cursor.fetchone()[0]

    # -----------------------------------
    # CLOSE
    # -----------------------------------
    def close(self):

        self.cursor.close()
        self.conn.close()