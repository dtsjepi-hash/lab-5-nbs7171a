"""
Dash lab. This is by Plotly. Mostly free to use. There is an enterprise edition too.

This script uses the same gap minder dataset but the rendering i.e. visualisation is different.
It is more interactive and therefore more powerful.
"""

from dash import Dash, Input, Output, callback, dcc, html
import plotly.express as px

df = px.data.gapminder()
continent_population = (
    df.groupby(["year", "continent"], as_index=False, observed=True)["pop"]
    .sum()
)

animations = {
    "Scatter": px.scatter(
        df,
        x="gdpPercap",
        y="lifeExp",
        animation_frame="year",
        animation_group="country",
        size="pop",
        color="continent",
        hover_name="country",
        log_x=True,
        size_max=55,
        range_x=[100, 100000],
        range_y=[25, 90],
    ),
    "Bar": px.bar(
        continent_population,
        x="continent",
        y="pop",
        color="continent",
        animation_frame="year",
        range_y=[0, 4000000000],
    ),
    "Line": px.line(
        continent_population,
        x="continent",
        y="pop",
        color="continent",
        animation_frame="year",
        range_y=[0, 4000000000],
    ),
}

app = Dash(__name__)
app.title = "Gapminder Animations"

app.layout = html.Div(
    [
        html.P("Select an animation:"),
        dcc.RadioItems(
            id="selection",
            options=[
                {"label": animation, "value": animation}
                for animation in animations
            ],
            value="Scatter",
        ),
        dcc.Graph(id="graph", figure=animations["Scatter"]),
    ]
)


@callback(Output("graph", "figure"), Input("selection", "value"))
def display_animated_graph(selection):
    return animations.get(selection, animations["Scatter"])


if __name__ == "__main__":
    app.run(debug=True)
