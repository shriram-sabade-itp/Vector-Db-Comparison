import plotly.express as px
import plotly.graph_objects as go

import pandas as pd


# -----------------------------------
# INGESTION CHART
# Horizontal Bar Chart
# -----------------------------------
def ingestion_chart(df):

    fig = px.bar(
        df,
        x="Total Ingestion",
        y="Database",
        orientation="h",
        text="Total Ingestion",
        title="Ingestion Time Comparison"
    )

    fig.update_layout(
        xaxis_title="Seconds",
        yaxis_title="Database"
    )

    return fig


# -----------------------------------
# LATENCY CHART
# Scatter + Line
# -----------------------------------
def latency_chart(df):

    fig = px.line(
        df,
        x="Database",
        y="Avg Latency",
        markers=True,
        title="Average Query Latency"
    )

    fig.update_layout(
        yaxis_title="Latency (s)"
    )

    return fig


# -----------------------------------
# RECALL CHART
# Radar Chart
# -----------------------------------
def recall_chart(df):

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=df["Recall@K"],
            theta=df["Database"],
            fill="toself",
            name="Recall"
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )
        ),
        title="Recall Quality Comparison"
    )

    return fig


# -----------------------------------
# MEMORY CHART
# Donut Chart
# -----------------------------------
def memory_chart(df):

    fig = px.pie(
        df,
        names="Database",
        values="Memory Usage",
        hole=0.5,
        title="Memory Usage Distribution"
    )

    return fig



# -----------------------------------
# MULTI-METRIC GROUPED BAR
# -----------------------------------
def grouped_metric_chart(df):

    melted = pd.melt(
        df,
        id_vars=["Database"],
        value_vars=[
            "Total Ingestion",
            "Avg Latency",
            "Recall@K"
        ],
        var_name="Metric",
        value_name="Value"
    )

    fig = px.bar(
        melted,
        x="Database",
        y="Value",
        color="Metric",
        barmode="group",
        title="Overall Benchmark Comparison"
    )

    return fig
