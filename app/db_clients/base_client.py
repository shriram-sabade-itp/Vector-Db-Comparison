from abc import ABC, abstractmethod

class BaseVectorDB(ABC):

    @abstractmethod
    def insert(self, ids, texts, embeddings):
        pass

    @abstractmethod
    def search(self, query_embedding, top_k=5):
        pass

    @abstractmethod
    def clear(self):
        pass

    @abstractmethod
    def count(self):
        pass

    @abstractmethod
    def close(self):
        pass