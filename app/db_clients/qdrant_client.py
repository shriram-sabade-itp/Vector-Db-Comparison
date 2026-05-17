from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance,
    PointStruct
)

from db_clients.base_client import BaseVectorDB


class QdrantDBClient(BaseVectorDB):

    def __init__(self):

        self.collection_name = "benchmark_collection"

        self.client = QdrantClient(
            host="localhost",
            port=6333
        )

        self._create_collection()

    # -----------------------------------
    # CREATE COLLECTION
    # -----------------------------------
    def _create_collection(self):

        collections = self.client.get_collections()

        existing = [
            c.name
            for c in collections.collections
        ]

        if self.collection_name not in existing:

            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE
                )
            )

    # -----------------------------------
    # INSERT
    # -----------------------------------
    def insert(self, ids, texts, embeddings):

        points = []

        for idx, text, emb in zip(
            ids,
            texts,
            embeddings
        ):

            points.append(
                PointStruct(
                    id=int(idx),
                    vector=emb.tolist(),
                    payload={
                        "text": text
                    }
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    # -----------------------------------
    # SEARCH
    # -----------------------------------
    def search(self, query_embedding, top_k=5):

        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_embedding.tolist(),
            limit=top_k
        )

        return results

    # -----------------------------------
    # CLEAR
    # -----------------------------------
    def clear(self):

        self.client.delete_collection(
            self.collection_name
        )

        self._create_collection()

    # -----------------------------------
    # COUNT
    # -----------------------------------
    def count(self):

        result = self.client.count(
            collection_name=self.collection_name
        )

        return result.count

    # -----------------------------------
    # CLOSE
    # -----------------------------------
    def close(self):
        self.client.close()