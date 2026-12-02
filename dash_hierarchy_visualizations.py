import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html


df = pd.read_csv("astronauts.csv")
df = df.fillna(
    {
        "Status": "Unknown",
        "Gender": "Unknown",
        "Military Rank": "No rank",
        "Military Branch": "No military branch",
        "Undergraduate Major": "Unknown",
        "Graduate Major": "Unknown",
        "Birth Place": "Unknown",
    }
)

visualizations = {}

visualizations["1. Status / Gender / Branch Sunburst"] = px.sunburst(
    df,
    path=["Status", "Gender", "Military Branch"],
    title="Astronaut status -> gender -> military branch",
)

visualizations["2. Major / Gender Treemap"] = px.treemap(
    df,
    path=["Undergraduate Major", "Gender"],
    title="Undergraduate majors, nested by gender",
)

visualizations["3. Status / Major / Gender Icicle"] = px.icicle(
    df,
    path=["Status", "Undergraduate Major", "Gender"],
    title="Status -> major -> gender hierarchy",
)

visualizations["4. Rank / Branch / Status Sunburst"] = px.sunburst(
    df,
    path=["Military Rank", "Military Branch", "Status"],
    title="Military rank -> branch -> status",
)

visualizations["5. Gender / Graduate Major Treemap"] = px.treemap(
    df,
    path=["Gender", "Graduate Major"],
    title="Graduate majors, nested by gender",
)

visualizations["6. Birth Place / Gender Sunburst"] = px.sunburst(
    df[df["Birth Place"] != "Unknown"]
    .groupby(["Birth Place", "Gender"])
    .size()
    .reset_index(name="Count"),
    path=["Birth Place", "Gender"],
    values="Count",
    title="Recorded birth places grouped by gender",
)

visualizations["7. Status / Rank / Gender Nested Donut"] = px.sunburst(
    df,
    path=["Status", "Military Rank", "Gender"],
    title="Status, military rank, and gender",
)

major_status = (
    df.groupby(["Undergraduate Major", "Status"])
    .size()
    .reset_index(name="Count")
)
major_status = major_status[
    major_status["Undergraduate Major"] != "Unknown"
].sort_values("Count", ascending=False)
major_status = major_status.head(150)

major_labels = sorted(major_status["Undergraduate Major"].unique())
status_labels = sorted(major_status["Status"].unique())
labels = ["All astronauts"] + major_labels + status_labels
label_index = {label: index for index, label in enumerate(labels)}
sources = []
targets = []
values = []

for major in major_labels:
    count = major_status.loc[
        major_status["Undergraduate Major"] == major, "Count"
    ].sum()
    sources.append(label_index["All astronauts"])
    targets.append(label_index[major])
    values.append(int(count))

for _, row in major_status.iterrows():
    sources.append(label_index[row["Undergraduate Major"]])
    targets.append(label_index[row["Status"]])
    values.append(int(row["Count"]))

visualizations["8. Major -> Status Sankey"] = go.Figure(
    go.Sankey(
        arrangement="snap",
        node={
            "label": labels,
            "pad": 16,
            "thickness": 18,
            "color": "lightgray",
        },
        link={
            "source": sources,
            "target": targets,
            "value": values,
            "color": "rgba(70, 130, 180, 0.25)",
        },
    )
)
visualizations["8. Major -> Status Sankey"].update_layout(
    title="Top undergraduate majors flowing into astronaut status",
    template="plotly_white",
)

visualizations["9. Gender -> Status Parallel Categories"] = go.Figure(
    go.Parcats(
        dimensions=[
            {"label": "Gender", "values": df["Gender"]},
            {"label": "Status", "values": df["Status"]},
            {"label": "Military Branch", "values": df["Military Branch"]},
        ],
        line={
            "color": df["Gender"].factorize()[0],
            "colorscale": "Portland",
            "shape": "hspline",
        },
        hoveron="color",
        hoverinfo="count+probability",
    )
)
visualizations["9. Gender -> Status Parallel Categories"].update_layout(
    title="Gender, status, and military branch category flow",
    template="plotly_white",
)

status_gender_major = (
    df.groupby(["Status", "Gender", "Undergraduate Major"])
    .size()
    .reset_index(name="Count")
)
status_gender_major = status_gender_major[
    status_gender_major["Undergraduate Major"] != "Unknown"
]
status_gender_major["label"] = (
    status_gender_major["Status"]
    + "<br>"
    + status_gender_major["Gender"]
)

visualizations["10. Status / Gender / Major Treemap"] = px.treemap(
    status_gender_major,
    path=["Status", "Gender", "Undergraduate Major"],
    values="Count",
    title="Status -> gender -> major, sized by astronaut count",
)


app = Dash(__name__)
app.title = "Astronaut Hierarchy Visualizations"

app.layout = html.Div(
    [
        html.H1("More Astronaut Hierarchy Visualizations"),
        html.P(
            "Sunburst, treemap, icicle, Sankey, and parallel-category views "
            "for exploring relationships in the astronaut dataset.",
            style={"color": "#555"},
        ),
        dcc.Dropdown(
            id="visualization",
            options=[
                {"label": name, "value": name}
                for name in visualizations
            ],
            value="1. Status / Gender / Branch Sunburst",
            clearable=False,
            style={"marginBottom": "12px"},
        ),
        dcc.Graph(
            id="chart",
            figure=visualizations["1. Status / Gender / Branch Sunburst"],
            style={"height": "700px"},
        ),
    ],
    style={"maxWidth": "1150px", "margin": "auto", "padding": "20px"},
)


@callback(Output("chart", "figure"), Input("visualization", "value"))
def show_visualization(selection):
    figure = visualizations.get(
        selection,
        visualizations["1. Status / Gender / Branch Sunburst"],
    )
    figure.update_layout(template="plotly_white")
    return figure


if __name__ == "__main__":
    app.run(debug=True, port=8052)
