import time
import statistics


class QueryBenchmark:

    def __init__(self, db_client, embedder):

        self.db = db_client
        self.embedder = embedder

    # -----------------------------------
    # RUN BENCHMARK
    # -----------------------------------
    def run(self, queries, top_k=5):

        latencies = []

        for query in queries:

            # -----------------------------
            # QUERY EMBEDDING
            # -----------------------------

            query_embedding = self.embedder.encode(
                query
            )[0]

            # -----------------------------
            # SEARCH TIMING
            # -----------------------------

            start = time.perf_counter()

            self.db.search(
                query_embedding=query_embedding,
                top_k=top_k
            )

            end = time.perf_counter()

            latency = end - start

            latencies.append(latency)

        # -----------------------------------
        # METRICS
        # -----------------------------------

        return {
            "avg_latency": statistics.mean(latencies),
            "min_latency": min(latencies),
            "max_latency": max(latencies),
            "total_queries": len(queries)
        }