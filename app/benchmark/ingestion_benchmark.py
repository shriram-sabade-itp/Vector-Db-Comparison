import time


class IngestionBenchmark:

    def __init__(self, db_client, embedder):

        self.db = db_client
        self.embedder = embedder

    # -----------------------------------
    # RUN BENCHMARK
    # -----------------------------------
    def run(self, texts):

        results = {}

        ids = [
            str(i)
            for i in range(len(texts))
        ]

        # -----------------------------------
        # EMBEDDING TIME
        # -----------------------------------

        embedding_start = time.perf_counter()

        embeddings = self.embedder.encode(texts)

        embedding_end = time.perf_counter()

        embedding_time = (
            embedding_end - embedding_start
        )

        # -----------------------------------
        # INSERTION TIME
        # -----------------------------------

        insertion_start = time.perf_counter()

        self.db.insert(
            ids=ids,
            texts=texts,
            embeddings=embeddings
        )

        insertion_end = time.perf_counter()

        insertion_time = (
            insertion_end - insertion_start
        )

        # -----------------------------------
        # RESULTS
        # -----------------------------------

        results["embedding_time"] = embedding_time
        results["insertion_time"] = insertion_time
        results["total_time"] = (
            embedding_time + insertion_time
        )

        results["documents_inserted"] = len(texts)

        return results