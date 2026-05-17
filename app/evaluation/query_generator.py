class QueryGenerator:

    # -----------------------------------
    # GENERATE QUERIES
    # -----------------------------------
    @staticmethod
    def generate(chunks, max_queries=10):

        queries = []

        for chunk in chunks[:max_queries]:

            words = chunk.split()

            if len(words) < 8:
                continue

            topic = " ".join(words[:8])

            query = (
                f"Explain {topic}"
            )

            queries.append(query)

        return queries