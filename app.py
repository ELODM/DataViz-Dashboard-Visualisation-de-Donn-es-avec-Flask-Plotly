import os
import json
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.utils import PlotlyJSONEncoder
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB max
ALLOWED_EXTENSIONS = {"csv", "xlsx", "json"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def generate_demo_data():
    """Generate random demo time-series data."""
    np.random.seed(42)
    dates = pd.date_range(start="2024-01-01", periods=30, freq="D")
    data = {
        "date": dates.strftime("%Y-%m-%d").tolist(),
        "sales": (np.random.randn(30).cumsum() * 10 + 100).tolist(),
        "revenue": (np.random.randn(30).cumsum() * 5 + 50).tolist(),
        "users": (np.random.randint(200, 800, 30)).tolist(),
    }
    return data


def build_line_chart(data):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=data["date"],
            y=data["sales"],
            mode="lines+markers",
            name="Sales",
            line=dict(color="#6366f1", width=2),
            marker=dict(size=5),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=data["date"],
            y=data["revenue"],
            mode="lines+markers",
            name="Revenue",
            line=dict(color="#22d3ee", width=2),
            marker=dict(size=5),
        )
    )
    fig.update_layout(
        title="Sales & Revenue Over Time",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e2e8f0"),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=40, r=20, t=50, b=40),
        xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
    )
    return json.dumps(fig, cls=PlotlyJSONEncoder)


def build_bar_chart(data):
    fig = go.Figure(
        go.Bar(
            x=data["date"][::3],
            y=data["users"][::3],
            marker_color="#6366f1",
            name="Active Users",
        )
    )
    fig.update_layout(
        title="Active Users (every 3 days)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e2e8f0"),
        margin=dict(l=40, r=20, t=50, b=60),
        xaxis=dict(showgrid=False, tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
    )
    return json.dumps(fig, cls=PlotlyJSONEncoder)


def build_pie_chart(data):
    categories = ["Sales", "Revenue", "Other"]
    values = [
        sum(data["sales"]),
        sum(data["revenue"]),
        abs(sum(data["sales"])) * 0.2,
    ]
    fig = go.Figure(
        go.Pie(
            labels=categories,
            values=values,
            hole=0.45,
            marker=dict(colors=["#6366f1", "#22d3ee", "#f472b6"]),
        )
    )
    fig.update_layout(
        title="Revenue Distribution",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e2e8f0"),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return json.dumps(fig, cls=PlotlyJSONEncoder)


def build_scatter_chart(data):
    fig = go.Figure(
        go.Scatter(
            x=data["sales"],
            y=data["revenue"],
            mode="markers",
            marker=dict(
                size=10,
                color=data["users"],
                colorscale="Viridis",
                showscale=True,
                colorbar=dict(title="Users", tickfont=dict(color="#e2e8f0")),
            ),
            text=data["date"],
            hovertemplate="Date: %{text}<br>Sales: %{x:.1f}<br>Revenue: %{y:.1f}<extra></extra>",
        )
    )
    fig.update_layout(
        title="Sales vs Revenue (colored by Users)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e2e8f0"),
        margin=dict(l=40, r=20, t=50, b=40),
        xaxis=dict(
            title="Sales", showgrid=True, gridcolor="rgba(255,255,255,0.08)"
        ),
        yaxis=dict(
            title="Revenue", showgrid=True, gridcolor="rgba(255,255,255,0.08)"
        ),
    )
    return json.dumps(fig, cls=PlotlyJSONEncoder)


def compute_kpis(data):
    return {
        "total_sales": round(sum(data["sales"]), 2),
        "avg_revenue": round(sum(data["revenue"]) / len(data["revenue"]), 2),
        "peak_users": max(data["users"]),
        "data_points": len(data["date"]),
    }


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------


@app.route("/")
def index():
    data = generate_demo_data()
    kpis = compute_kpis(data)
    charts = {
        "line": build_line_chart(data),
        "bar": build_bar_chart(data),
        "pie": build_pie_chart(data),
        "scatter": build_scatter_chart(data),
    }
    return render_template("index.html", kpis=kpis, charts=charts)


@app.route("/api/refresh")
def api_refresh():
    """Return freshly randomised chart data (simulates real-time update)."""
    np.random.seed(None)
    dates = pd.date_range(start="2024-01-01", periods=30, freq="D")
    data = {
        "date": dates.strftime("%Y-%m-%d").tolist(),
        "sales": (np.random.randn(30).cumsum() * 10 + 100).tolist(),
        "revenue": (np.random.randn(30).cumsum() * 5 + 50).tolist(),
        "users": (np.random.randint(200, 800, 30)).tolist(),
    }
    return jsonify(
        {
            "kpis": compute_kpis(data),
            "charts": {
                "line": build_line_chart(data),
                "bar": build_bar_chart(data),
                "pie": build_pie_chart(data),
                "scatter": build_scatter_chart(data),
            },
        }
    )


@app.route("/api/upload", methods=["POST"])
def api_upload():
    """Accept CSV / Excel / JSON uploads and render charts from them."""
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file type. Use CSV, XLSX or JSON"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    try:
        ext = filename.rsplit(".", 1)[1].lower()
        if ext == "csv":
            df = pd.read_csv(filepath)
        elif ext == "xlsx":
            df = pd.read_excel(filepath)
        else:
            df = pd.read_json(filepath)

        # Try to map columns automatically
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        date_col = next(
            (
                c
                for c in df.columns
                if any(k in c.lower() for k in ("date", "time", "day", "month"))
            ),
            None,
        )

        if len(numeric_cols) < 1:
            return jsonify({"error": "No numeric columns found in file"}), 400

        if date_col:
            dates = df[date_col].astype(str).tolist()
        else:
            dates = [str(i) for i in range(len(df))]

        col1 = numeric_cols[0]
        col2 = numeric_cols[1] if len(numeric_cols) > 1 else numeric_cols[0]
        col3 = numeric_cols[2] if len(numeric_cols) > 2 else numeric_cols[0]

        data = {
            "date": dates,
            "sales": df[col1].fillna(0).tolist(),
            "revenue": df[col2].fillna(0).tolist(),
            "users": df[col3].fillna(0).tolist(),
        }

        return jsonify(
            {
                "kpis": compute_kpis(data),
                "charts": {
                    "line": build_line_chart(data),
                    "bar": build_bar_chart(data),
                    "pie": build_pie_chart(data),
                    "scatter": build_scatter_chart(data),
                },
                "columns": {
                    "sales": col1,
                    "revenue": col2,
                    "users": col3,
                },
            }
        )

    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    app.run(debug=True, host="0.0.0.0", port=5000)
