import plotly.graph_objects as go
from plotly.subplots import make_subplots


def build_financial_comparison_chart() -> go.Figure:
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            "Scale Metrics (₹ Crore, FY 2025–26)",
            "Operating / EBIT Margin (%)",
        ),
        column_widths=[0.6, 0.4],
    )

    scale_labels = ["Revenue", "Net Profit", "Operating Cash Flow"]
    fig.add_trace(
        go.Bar(
            name="Infosys",
            x=scale_labels,
            y=[178650, 29440, 35500],
            marker_color="#0f4c81",
            text=["₹1,78,650 Cr", "₹29,440 Cr", "₹35,500 Cr"],
            textposition="outside",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            name="TCS",
            x=scale_labels,
            y=[267021, 52800, 52094],
            marker_color="#d97706",
            text=["₹2,67,021 Cr", "₹52,800 Cr", "₹52,094 Cr"],
            textposition="outside",
        ),
        row=1,
        col=1,
    )

    fig.add_trace(
        go.Bar(
            name="Infosys Margin",
            x=["Operating / EBIT Margin (%)"],
            y=[20.8],
            marker_color="#0f4c81",
            text=["20.8%"],
            textposition="outside",
            showlegend=False,
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Bar(
            name="TCS Margin",
            x=["Operating / EBIT Margin (%)"],
            y=[25.0],
            marker_color="#d97706",
            text=["25.0%"],
            textposition="outside",
            showlegend=False,
        ),
        row=1,
        col=2,
    )

    fig.update_layout(
        barmode="group",
        template="plotly_white",
        height=430,
        margin=dict(t=65, b=35, l=25, r=25),
    )
    fig.update_yaxes(range=[0, 320000], row=1, col=1)
    fig.update_yaxes(range=[0, 32], row=1, col=2)
    return fig