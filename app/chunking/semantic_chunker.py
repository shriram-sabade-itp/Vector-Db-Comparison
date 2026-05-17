import re
import numpy as np

from sklearn.metrics.pairwise import (
    cosine_similarity
)


class SemanticChunker:

    def __init__(
        self,
        embedder,
        similarity_threshold=0.70,
        min_chunk_size=2
    ):

        self.embedder = embedder

        self.similarity_threshold = (
            similarity_threshold
        )

        self.min_chunk_size = min_chunk_size

    # -----------------------------------
    # SPLIT INTO SENTENCES
    # -----------------------------------
    def split_sentences(self, text):

        sentences = re.split(
            r'(?<=[.!?])\s+',
            text
        )

        cleaned = []

        for s in sentences:

            s = s.strip()

            if len(s) > 15:
                cleaned.append(s)

        return cleaned

    # -----------------------------------
    # SEMANTIC CHUNKING
    # -----------------------------------
    def chunk(self, text):

        sentences = self.split_sentences(text)

        if not sentences:
            return []

        embeddings = self.embedder.encode(
            sentences
        )

        chunks = []

        current_chunk = [
            sentences[0]
        ]

        for i in range(1, len(sentences)):

            prev_embedding = (
                embeddings[i - 1]
            ).reshape(1, -1)

            current_embedding = (
                embeddings[i]
            ).reshape(1, -1)

            similarity = cosine_similarity(
                prev_embedding,
                current_embedding
            )[0][0]

            # -----------------------------------
            # SAME TOPIC
            # -----------------------------------

            if similarity >= self.similarity_threshold:

                current_chunk.append(
                    sentences[i]
                )

            # -----------------------------------
            # NEW TOPIC
            # -----------------------------------

            else:

                chunks.append(
                    " ".join(current_chunk)
                )

                current_chunk = [
                    sentences[i]
                ]

        # last chunk
        if current_chunk:

            chunks.append(
                " ".join(current_chunk)
            )

        # -----------------------------------
        # MERGE VERY SMALL CHUNKS
        # -----------------------------------

        final_chunks = []

        buffer = ""

        for chunk in chunks:

            sentence_count = len(
                chunk.split(".")
            )

            if sentence_count < self.min_chunk_size:

                buffer += " " + chunk

            else:

                if buffer:

                    final_chunks.append(
                        buffer.strip()
                    )

                    buffer = ""

                final_chunks.append(chunk)

        if buffer:
            final_chunks.append(
                buffer.strip()
            )

        return final_chunks