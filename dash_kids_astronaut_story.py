import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html


df = pd.read_csv("astronauts.csv")
df = df.fillna(
    {
        "Status": "Unknown",
        "Gender": "Unknown",
        "Undergraduate Major": "Unknown",
        "Military Branch": "No military branch",
        "Space Flight (hr)": 0,
        "Space Flights": 0,
        "Space Walks": 0,
    }
)


def astronaut_count_text(count):
    return f"{int(count):,}"


total_astronauts = len(df)
total_flights = int(df["Space Flights"].sum())
total_flight_hours = int(df["Space Flight (hr)"].sum())
total_spacewalks = int(df["Space Walks"].sum())

status_counts = (
    df["Status"]
    .value_counts()
    .head(5)
    .rename_axis("Status")
    .reset_index(name="Astronauts")
)
status_counts["Status"] = status_counts["Status"].replace(
    {"Retired": "Finished", "Deceased": "Remembered", "Active": "Flying now"}
)

gender_counts = (
    df["Gender"]
    .value_counts()
    .rename_axis("Group")
    .reset_index(name="Astronauts")
)

flight_df = df.nlargest(
    10, "Space Flight (hr)"
)[["Name", "Space Flight (hr)", "Status"]]
flight_df["Name"] = flight_df["Name"].str.replace(
    r"^(.+?),.*$", r"\1", regex=True
)

major_counts = (
    df[df["Undergraduate Major"] != "Unknown"]
    .groupby("Undergraduate Major")
    .size()
    .nlargest(8)
    .rename_axis("What they studied")
    .reset_index(name="Astronauts")
)

status_figure = px.bar(
    status_counts,
    x="Astronauts",
    y="Status",
    orientation="h",
    text="Astronauts",
    color="Status",
    title="Where are the astronauts now?",
)
status_figure.update_traces(
    textposition="outside",
    marker_line_width=0,
)
status_figure.update_layout(
    template="plotly_white",
    showlegend=False,
    height=390,
    margin={"l": 100, "r": 30, "t": 70, "b": 30},
)

gender_figure = px.pie(
    gender_counts,
    names="Group",
    values="Astronauts",
    hole=0.55,
    title="How many astronauts are men or women?",
)
gender_figure.update_traces(
    textposition="inside",
    textinfo="label+percent",
)
gender_figure.update_layout(
    template="plotly_white",
    height=390,
    margin={"l": 20, "r": 20, "t": 70, "b": 20},
)

flight_figure = px.bar(
    flight_df.sort_values("Space Flight (hr)"),
    x="Space Flight (hr)",
    y="Name",
    orientation="h",
    color="Status",
    text="Space Flight (hr)",
    title="Top 10: astronauts who spent the longest in space",
)
flight_figure.update_traces(texttemplate="%{text:,} hrs", textposition="outside")
flight_figure.update_layout(
    template="plotly_white",
    height=520,
    margin={"l": 150, "r": 55, "t": 70, "b": 40},
)

major_figure = px.bar(
    major_counts,
    x="What they studied",
    y="Astronauts",
    color="Astronauts",
    text="Astronauts",
    title="What subjects did astronauts study?",
)
major_figure.update_traces(
    textposition="outside",
    marker_line_width=0,
)
major_figure.update_layout(
    template="plotly_white",
    showlegend=False,
    height=420,
    margin={"l": 40, "r": 30, "t": 70, "b": 130},
)
major_figure.update_xaxes(tickangle=-35)


app = Dash(__name__)
app.title = "Meet the Astronauts"

card_style = {
    "background": "white",
    "borderRadius": "24px",
    "padding": "22px",
    "boxShadow": "0 10px 30px rgba(42, 52, 125, 0.10)",
}


def number_card(emoji, label, value, color):
    return html.Div(
        [
            html.Div(
                emoji,
                style={
                    "fontSize": "38px",
                    "lineHeight": "1",
                    "marginBottom": "10px",
                },
            ),
            html.Div(
                value,
                style={
                    "fontSize": "36px",
                    "fontWeight": "800",
                    "color": color,
                },
            ),
            html.Div(
                label,
                style={
                    "fontSize": "17px",
                    "color": "#536079",
                    "marginTop": "4px",
                },
            ),
        ],
        style={**card_style, "textAlign": "center"},
    )


app.layout = html.Div(
    [
        html.Div(
            [
                html.Div(
                    "SPACE STORY",
                    style={
                        "letterSpacing": "3px",
                        "fontSize": "13px",
                        "fontWeight": "800",
                        "color": "#7578d8",
                    },
                ),
                html.H1(
                    "Meet the Astronauts!",
                    style={
                        "fontSize": "48px",
                        "lineHeight": "1",
                        "margin": "10px 0",
                        "color": "#24245a",
                    },
                ),
                html.P(
                    "A simple picture-book look at people who travelled beyond Earth.",
                    style={
                        "fontSize": "20px",
                        "color": "#68728a",
                        "margin": "0",
                    },
                ),
            ],
            style={"padding": "28px 8px 24px"},
        ),
        html.Div(
            [
                number_card("🧑‍🚀", "astronauts in this story", astronaut_count_text(total_astronauts), "#6258be"),
                number_card("🚀", "space flights", astronaut_count_text(total_flights), "#f26b7a"),
                number_card("⏱️", "hours spent in space", astronaut_count_text(total_flight_hours), "#3e9fb8"),
                number_card("🌍", "spacewalks", astronaut_count_text(total_spacewalks), "#6caa82"),
            ],
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(4, 1fr)",
                "gap": "16px",
                "marginBottom": "16px",
            },
        ),
        html.Div(
            [
                html.Div(
                    dcc.Graph(figure=status_figure, config={"displayModeBar": False}),
                    style=card_style,
                ),
                html.Div(
                    dcc.Graph(figure=gender_figure, config={"displayModeBar": False}),
                    style=card_style,
                ),
            ],
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, 1fr)",
                "gap": "16px",
                "marginBottom": "16px",
            },
        ),
        html.Div(
            [
                html.Div(
                    dcc.Graph(figure=flight_figure, config={"displayModeBar": False}),
                    style=card_style,
                ),
                html.Div(
                    dcc.Graph(figure=major_figure, config={"displayModeBar": False}),
                    style=card_style,
                ),
            ],
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, 1fr)",
                "gap": "16px",
            },
        ),
    ],
    style={
        "maxWidth": "1320px",
        "margin": "auto",
        "padding": "0 24px 40px",
        "fontFamily": "Trebuchet MS, Arial, sans-serif",
    },
)

app.server

if __name__ == "__main__":
    app.run(debug=True, port=8053)
