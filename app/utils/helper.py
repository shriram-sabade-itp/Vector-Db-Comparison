import pandas as pd

def benchmark_to_dataframe(results):

    rows = []

    for db_name, metrics in results.items():

        row = {
            "Database": db_name,

            "Embedding Time":
                metrics["ingestion"]["embedding_time"],

            "Insertion Time":
                metrics["ingestion"]["insertion_time"],

            "Total Ingestion":
                metrics["ingestion"]["total_time"],

            "Avg Latency":
                metrics["query"]["avg_latency"],

            "Recall@K":
                metrics["recall"]["recall_at_k"],

            "Memory Usage":
                metrics["memory_usage_mb"]
        }

        rows.append(row)

    return pd.DataFrame(rows)