class RecallEvaluator:

    def __init__(self, db_client, embedder):

        self.db = db_client
        self.embedder = embedder

    # -----------------------------------
    # RECALL@K
    # -----------------------------------
    def recall_at_k(
        self,
        evaluation_data,
        top_k=5
    ):

        total = 0
        correct = 0

        for item in evaluation_data:

            query = item["query"]

            expected_text = item["expected"]

            query_embedding = self.embedder.encode(
                query
            )[0]

            results = self.db.search(
                query_embedding=query_embedding,
                top_k=top_k
            )

            retrieved_texts = []

            # -----------------------------------
            # HANDLE DIFFERENT DB FORMATS
            # -----------------------------------

            # PGVECTOR
            if isinstance(results, list):

                for r in results:

                    if len(r) >= 2:
                        retrieved_texts.append(r[1])

            # CHROMADB
            elif isinstance(results, dict):

                retrieved_texts = (
                    results["documents"][0]
                )

            # QDRANT
            else:

                for r in results.points:
                    retrieved_texts.append(
                        r.payload["text"]
                    )

            # -----------------------------------
            # MATCH
            # -----------------------------------

            match_found = False

            for retrieved in retrieved_texts:

                if expected_text[:100] in retrieved:

                    match_found = True
                    break

            if match_found:
                correct += 1

            total += 1

        recall = correct / total if total else 0

        return {
            "recall_at_k": recall,
            "total_queries": total,
            "correct_matches": correct
        }