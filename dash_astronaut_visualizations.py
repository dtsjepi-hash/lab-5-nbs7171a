import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html


df = pd.read_csv("astronauts.csv")

status_counts = df["Status"].fillna("Unknown").value_counts().reset_index()
status_counts.columns = ["Status", "Count"]

gender_counts = df["Gender"].fillna("Unknown").value_counts().reset_index()
gender_counts.columns = ["Gender", "Count"]

major_counts = (
    df["Undergraduate Major"]
    .fillna("Unknown")
    .value_counts()
    .head(15)
    .reset_index()
)
major_counts.columns = ["Major", "Count"]

branch_counts = (
    df["Military Branch"]
    .fillna("No military branch")
    .value_counts()
    .head(12)
    .reset_index()
)
branch_counts.columns = ["Military Branch", "Count"]

birth_place_counts = (
    df["Birth Place"]
    .fillna("Unknown")
    .value_counts()
    .head(15)
    .reset_index()
)
birth_place_counts.columns = ["Birth Place", "Count"]

year_counts = (
    df.dropna(subset=["Year"])
    .groupby("Year")
    .size()
    .cumsum()
    .reset_index(name="Cumulative Astronauts")
)

sunburst_data = df.fillna({"Status": "Unknown", "Gender": "Unknown"})

visualizations = {
    "1. Status bar chart": px.bar(
        status_counts,
        x="Status",
        y="Count",
        color="Status",
        text="Count",
        title="Astronauts by status",
    ).update_layout(showlegend=False),

    "2. Gender pie chart": px.pie(
        gender_counts,
        names="Gender",
        values="Count",
        title="Gender distribution",
        hole=0.35,
    ),

    "3. Major horizontal bar": px.bar(
        major_counts.sort_values("Count"),
        x="Count",
        y="Major",
        orientation="h",
        color="Count",
        title="Top undergraduate majors",
    ),

    "4. Flight scatter plot": px.scatter(
        df,
        x="Space Flights",
        y="Space Flight (hr)",
        size="Space Walks (hr)",
        color="Status",
        hover_name="Name",
        title="Flights versus total flight hours",
        labels={
            "Space Flights": "Number of space flights",
            "Space Flight (hr)": "Flight time (hours)",
            "Space Walks (hr)": "Spacewalk time (hours)",
        },
    ),

    "5. Flight-hours histogram": px.histogram(
        df,
        x="Space Flight (hr)",
        nbins=20,
        color="Gender",
        marginal="box",
        title="Distribution of astronaut flight time",
    ),

    "6. Gender box plot": px.box(
        df,
        x="Gender",
        y="Space Flight (hr)",
        color="Gender",
        points="all",
        hover_name="Name",
        title="Flight-time distribution by gender",
    ),

    "7. Selection-year area chart": px.area(
        year_counts,
        x="Year",
        y="Cumulative Astronauts",
        title="Cumulative astronauts by selection year",
        markers=True,
    ),

    "8. Birth-place treemap": px.treemap(
        birth_place_counts,
        path=["Birth Place"],
        values="Count",
        title="Most common recorded birth places",
    ),

    "9. Military branch bar": px.bar(
        branch_counts,
        x="Military Branch",
        y="Count",
        color="Count",
        title="Astronauts by military branch",
        text="Count",
    ).update_layout(xaxis_tickangle=-35),

    "10. Status/gender sunburst": px.sunburst(
        sunburst_data,
        path=["Status", "Gender"],
        title="Status and gender hierarchy",
    ),
}

app = Dash(__name__)
app.title = "Astronaut Data Visualizations"

app.layout = html.Div(
    [
        html.H1("Astronaut CSV Visualizations"),
        html.P(
            f"Explore {len(df)} astronaut records across 10 chart types.",
            style={"color": "#555"},
        ),
        dcc.Dropdown(
            id="visualization",
            options=[
                {"label": name, "value": name}
                for name in visualizations
            ],
            value="1. Status bar chart",
            clearable=False,
            style={"marginBottom": "12px"},
        ),
        dcc.Graph(
            id="chart",
            figure=visualizations["1. Status bar chart"],
            style={"height": "650px"},
        ),
    ],
    style={"maxWidth": "1100px", "margin": "auto", "padding": "20px"},
)


@callback(Output("chart", "figure"), Input("visualization", "value"))
def show_visualization(selection):
    figure = visualizations.get(selection, visualizations["1. Status bar chart"])
    figure.update_layout(template="plotly_white")
    return figure


if __name__ == "__main__":
    app.run(debug=True, port=8051)
