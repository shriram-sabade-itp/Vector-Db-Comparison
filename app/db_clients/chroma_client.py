import chromadb

from db_clients.base_client import BaseVectorDB


class ChromaDBClient(BaseVectorDB):

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./chroma_storage"
        )

        self.collection = self.client.get_or_create_collection(
            name="benchmark_collection"
        )

    # -----------------------------------
    # INSERT
    # -----------------------------------
    def insert(self, ids, texts, embeddings):

        self.collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings.tolist()
        )

    # -----------------------------------
    # SEARCH
    # -----------------------------------
    def search(self, query_embedding, top_k=5):

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

        return results

    # -----------------------------------
    # CLEAR
    # -----------------------------------
    def clear(self):

        all_items = self.collection.get()

        if all_items["ids"]:

            self.collection.delete(
                ids=all_items["ids"]
            )

    # -----------------------------------
    # COUNT
    # -----------------------------------
    def count(self):

        return self.collection.count()

    # -----------------------------------
    # CLOSE
    # -----------------------------------
    def close(self):
        pass