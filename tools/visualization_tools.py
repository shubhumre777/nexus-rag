import json
from typing import Literal

import pandas as pd
import plotly.express as px
from langchain_core.tools import tool


@tool
def Create_Graph(
    graph_type: Literal["Bar", "Line", "Scatter", "Pie", "Area", "Histogram", "Box", "Funnel"],
    x_values: list[str | int | float],
    y_values: list[int | float],
    x_label: str,
    y_label: str,
    title: str,
) -> str:
    """Create a chart from supplied data. Call this tool once per chart.
    Bar compares categories; Line shows trends; Scatter shows relationships;
    Pie shows proportions; Area shows cumulative trends; Histogram shows
    frequency distributions; Box shows distributions; Funnel shows stages.
    For multiple requested charts, call this tool separately for each chart.
    Never invent document data. Generate random data only when explicitly asked.
    """

    if len(x_values) != len(y_values):
        return "Chart error: x_values and y_values must have the same length."
    if not x_values:
        return "Chart error: at least one data point is required."
    if graph_type == "Pie" and (any(value < 0 for value in y_values) or sum(y_values) <= 0):
        return "Chart error: pie chart values must be non-negative and have a positive total."

    x_name = x_label or "X"
    y_name = y_label or "Y"
    if x_name == y_name:
        y_name = f"{y_name} (Y)"

    df = pd.DataFrame({x_name: x_values, y_name: y_values})

    if graph_type == "Bar":
        fig = px.bar(df, x=x_name, y=y_name, title=title)
    elif graph_type == "Line":
        fig = px.line(df, x=x_name, y=y_name, title=title, markers=True)
    elif graph_type == "Scatter":
        fig = px.scatter(df, x=x_name, y=y_name, title=title)
    elif graph_type == "Pie":
        fig = px.pie(df, names=x_name, values=y_name, title=title)
    elif graph_type == "Area":
        fig = px.area(df, x=x_name, y=y_name, title=title)
    elif graph_type == "Histogram":
        fig = px.histogram(df, x=x_name, title=title)
    elif graph_type == "Box":
        fig = px.box(df, x=x_name, y=y_name, title=title)
    else:
        fig = px.funnel(df, x=y_name, y=x_name, title=title)

    # Return a compact, machine-readable chart specification. The Streamlit
    # UI renders it on the main script thread; this tool never calls Streamlit.
    payload = {
        "graph_type": graph_type,
        "x": x_values,
        "y": y_values,
        "x_label": x_name,
        "y_label": y_name,
        "title": title,
    }
    return "NEXUS_CHART:" + json.dumps(payload, ensure_ascii=False)
