"""

Dash lab. This is by Plotly. Mostly free to use. There is an enterprise edition too.

In this example, again we use dummy data, but we populate a data frame with it before using – to represent it.




from dash import Dash
import dash_core_components as dcc
import dash_html_components as html
import plotly.express as px

import pandas as pd

app = Dash(__name__)
# see https://plotly.com/python/px-arguments/ for more options


To create a data very manually we pass in a dictionary variable (dict) key:value pair {} 
Which has lists of values:


df = pd.DataFrame(
    {
    "Fruit": ["1", "2", "3", "4", "5", "6"],
    "Amount": [1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,10,10.5,11,11.5,12],
    "City": ["SF", "SF", "SF", "Montreal", "Montreal", "Montreal"]
}
)

print (df)


#make a bar chart:

fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")

#define the html/webpage layout:

app.layout = html.Div(children=[
    html.H1(children='Hello Dash'),

    html.Div(children='''
        Dash: Displaying a Bar Chart from a Dataframe
    '''),

    dcc.Graph(
        id='example-graph',
        figure=fig
    )
])

#run and render:

if __name__ == '__main__':
    app.run_server(debug=False)

"""

from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

app = Dash(__name__)

# Creating the DataFrame correctly
df = pd.DataFrame({
    "Fruit": ["Apple", "Banana", "Cherry", "Date", "Elderberry", "Fig"],
    "Amount": [1, 1.5, 2, 2.5, 3, 3.5],  # Ensure this list has the same length as others
    "City": ["SF", "SF", "SF", "Montreal", "Montreal", "Montreal"]  # Same length here too
})

print(df)

# Create a bar chart
fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")

# Define the HTML/webpage layout
app.layout = html.Div(children=[
    html.H1(children='Hello Dash'),

    html.Div(children='''
        Dash: A Web Application Framework for Python.
    '''),

    dcc.Graph(
        id='example-graph',
        figure=fig
    )
])

# Run the server
if __name__ == '__main__':
    app.run_server(debug=True)
