from benchmark.ingestion_benchmark import (
    IngestionBenchmark
)

from benchmark.query_benchmark import (
    QueryBenchmark
)


from benchmark.recall_evaluator import (
    RecallEvaluator
)

from benchmark.memory_profiler import (
    MemoryMonitor
)


class BenchmarkRunner:

    def __init__(
        self,
        db_client,
        embedder
    ):

        self.db = db_client
        self.embedder = embedder

    # -----------------------------------
    # RUN ALL BENCHMARKS
    # -----------------------------------
    def run(
        self,
        texts,
        queries,
        evaluation_data
    ):

        results = {}

        # -----------------------------------
        # MEMORY BEFORE
        # -----------------------------------

        memory_monitor = MemoryMonitor()
        memory_monitor.start()

        # -----------------------------------
        # INGESTION
        # -----------------------------------

        ingestion = IngestionBenchmark(
            self.db,
            self.embedder
        )

        ingestion_results = ingestion.run(
            texts
        )

        # -----------------------------------
        # QUERY LATENCY
        # -----------------------------------

        query_benchmark = QueryBenchmark(
            self.db,
            self.embedder
        )

        query_results = query_benchmark.run(
            queries
        )

        # -----------------------------------
        # RECALL
        # -----------------------------------

        recall = RecallEvaluator(
            self.db,
            self.embedder
        )

        recall_results = recall.recall_at_k(
            evaluation_data
        )

        # -----------------------------------
        # MEMORY AFTER
        # -----------------------------------

        memory_monitor.stop()

        results["memory_usage_mb"] = (
            memory_monitor.get_peak_memory()
        )
        
        # -----------------------------------
        # FINAL RESULTS
        # -----------------------------------

        results["ingestion"] = ingestion_results
        results["query"] = query_results
        results["recall"] = recall_results

        return results