import streamlit as st

from pprint import pprint

from utils.data_loader import DataLoader
from utils.helper import (
    benchmark_to_dataframe
)

from chunking.semantic_chunker import (
    SemanticChunker
)

from evaluation.query_generator import (
    QueryGenerator
)

from evaluation.ground_truth_generator import (
    GroundTruthGenerator
)

from embeddings.sbert_model import (
    SBERTEmbedder
)

from db_clients.pgvector_client import (
    PGVectorClient
)

from db_clients.chroma_client import (
    ChromaDBClient
)

from db_clients.qdrant_client import (
    QdrantDBClient
)

from benchmark.benchmark_runner import (
    BenchmarkRunner
)

from visualization.plots import (
    ingestion_chart,
    latency_chart,
    recall_chart,
    memory_chart,
    grouped_metric_chart
)

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Vector DB Benchmark",
    layout="wide"
)

st.title(
    "📊 Vector Database Benchmark Tool"
)

st.markdown(
"""
PGVector vs ChromaDB vs Qdrant
using semantic embeddings.
"""
)

# -----------------------------------
# FILE UPLOAD
# -----------------------------------

uploaded_file = st.file_uploader(
    "Upload TXT or PDF",
    type=["txt", "pdf"]
)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.header("Benchmark Settings")

top_k = st.sidebar.slider(
    "Top K",
    1,
    10,
    5
)

# -----------------------------------
# RUN BENCHMARK
# -----------------------------------

if uploaded_file:

    raw_text = DataLoader.load_file(
        uploaded_file
    )

    embedder = SBERTEmbedder()

    semantic_chunker = SemanticChunker(
        embedder=embedder,
        similarity_threshold=0.70
    )

    chunks = semantic_chunker.chunk(
        raw_text
    )

    st.success(
        f"Loaded {len(chunks)} chunks"
    )

    chunk_lengths = [
        len(chunk.split())
        for chunk in chunks
    ]

    avg_chunk_size = (
        sum(chunk_lengths)
        / len(chunk_lengths)
    )

    st.info(
        f"Average Chunk Size: "
        f"{avg_chunk_size:.2f} words"
    )

    st.write("Sample Chunks:")

    with st.expander("Semantic Chunks"):
        for idx, chunk in enumerate(chunks[:5]):
            st.markdown(
                f"### Chunk {idx + 1}"
            )
            st.write(chunk[:1000])

    # -----------------------------------
    # QUERIES
    # -----------------------------------

    queries = QueryGenerator.generate(
        chunks
    )

    with st.expander("Generated Queries"):
        for q in queries[:10]:
            st.write(q)

    evaluation_data = []

    if len(chunks) >= 2:

        evaluation_data = (
            GroundTruthGenerator.generate(
                chunks,
                queries
            )
        )

    # -----------------------------------
    # DATABASES
    # -----------------------------------

    databases = {
        "PGVector":
            PGVectorClient(),

        "ChromaDB":
            ChromaDBClient(),

        "Qdrant":
            QdrantDBClient()
    }

    # -----------------------------------
    # RUN BUTTON
    # -----------------------------------

    if st.button("Run Benchmark"):

        results = {}

        progress = st.progress(0)

        for idx, (db_name, db_client) in enumerate(
            databases.items()
        ):

            st.write(
                f"Running benchmark for {db_name}..."
            )

            db_client.clear()

            runner = BenchmarkRunner(
                db_client=db_client,
                embedder=embedder
            )

            benchmark_results = runner.run(
                texts=chunks,
                queries=queries,
                evaluation_data=evaluation_data
            )

            results[db_name] = benchmark_results

            progress.progress(
                (idx + 1) / len(databases)
            )

            db_client.close()

        # -----------------------------------
        # DATAFRAME
        # -----------------------------------

        df = benchmark_to_dataframe(
            results
        )

        st.subheader("Benchmark Results")

        st.dataframe(df)

        # -----------------------------------
        # VISUALIZATIONS
        # -----------------------------------
        st.subheader("Visualizations")

        # -----------------------------------
        # TOP ROW
        # -----------------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.plotly_chart(
                ingestion_chart(df),
                use_container_width=True
            )

        with col2:

            st.plotly_chart(
                latency_chart(df),
                use_container_width=True
            )

        # -----------------------------------
        # SECOND ROW
        # -----------------------------------

        col3, col4 = st.columns(2)

        with col3:

            st.plotly_chart(
                recall_chart(df),
                use_container_width=True
            )

        with col4:

            st.plotly_chart(
                memory_chart(df),
                use_container_width=True
            )


        # -----------------------------------
        # GROUPED METRICS
        # -----------------------------------

        st.plotly_chart(
            grouped_metric_chart(df),
            use_container_width=True
        )