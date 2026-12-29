import json
import threading
import uuid
from typing import Literal

import pandas as pd
import plotly.express as px
from langchain_core.tools import tool


_ARTIFACTS = {}
_ARTIFACTS_LOCK = threading.Lock()


@tool
def Create_Graph(
    graph_type: Literal["Bar", "Line", "Scatter", "Pie", "Area", "Histogram", "Box", "Funnel"],
    x_values: list[str | int | float],
    y_values: list[int | float],
    x_label: str,
    y_label: str,
    title: str,
) -> str:
    """Create a Plotly chart from supplied data.

    Use this tool when the user requests one or more charts or visualizations.
    For multiple charts, call this tool once per chart. Use only values supported
    by the retrieved document context, unless the user explicitly requests random
    or example data. Never invent document values.
    """

    if graph_type != "Histogram" and len(x_values) != len(y_values):
        return "Chart not created: x_values and y_values must have equal lengths."
    if not x_values:
        return "Chart not created: x_values cannot be empty."
    if graph_type != "Histogram" and not y_values:
        return "Chart not created: y_values cannot be empty."

    if x_label == y_label:
        y_label = f"{y_label} (Y)"

    if graph_type == "Histogram":
        df = pd.DataFrame({x_label: x_values})
        fig = px.histogram(df, x=x_label, title=title)
    else:
        df = pd.DataFrame({x_label: x_values, y_label: y_values})
        if graph_type == "Bar":
            fig = px.bar(df, x=x_label, y=y_label, title=title)
        elif graph_type == "Line":
            fig = px.line(df, x=x_label, y=y_label, title=title, markers=True)
        elif graph_type == "Scatter":
            fig = px.scatter(df, x=x_label, y=y_label, title=title)
        elif graph_type == "Pie":
            if any(value < 0 for value in y_values) or sum(y_values) <= 0:
                return "Chart not created: pie values must be non-negative and have a positive total."
            fig = px.pie(df, names=x_label, values=y_label, title=title)
        elif graph_type == "Area":
            fig = px.area(df, x=x_label, y=y_label, title=title)
        elif graph_type == "Box":
            fig = px.box(df, x=x_label, y=y_label, title=title)
        elif graph_type == "Funnel":
            fig = px.funnel(df, x=y_label, y=x_label, title=title)
        else:
            return f"Chart not created: unsupported graph type {graph_type}."

    artifact_id = uuid.uuid4().hex
    with _ARTIFACTS_LOCK:
        _ARTIFACTS[artifact_id] = fig

    # Return only a small reference; never send the Plotly JSON to the LLM.
    return json.dumps({
        "artifact_type": "plotly",
        "artifact_id": artifact_id,
        "message": f"{graph_type} chart '{title}' generated."
    })


def get_artifact(artifact_id: str):
    with _ARTIFACTS_LOCK:
        return _ARTIFACTS.pop(artifact_id, None)
