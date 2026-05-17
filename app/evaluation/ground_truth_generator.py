class GroundTruthGenerator:

    # -----------------------------------
    # BUILD EVALUATION DATA
    # -----------------------------------
    @staticmethod
    def generate(
        chunks,
        queries
    ):

        evaluation_data = []

        limit = min(
            len(chunks),
            len(queries)
        )

        for i in range(limit):

            evaluation_data.append(
                {
                    "query": queries[i],
                    "expected": chunks[i]
                }
            )

        return evaluation_data