# ! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import dash_bootstrap_components as dbc
import dash_extendable_graph as deg
from plotly.subplots import make_subplots
import datetime as dt
import plotly.graph_objects as go

fig = make_subplots(specs=[[{"secondary_y": True}]])
fig.update_yaxes(
    title_text="<b>Temperature  °C </b>",
    showgrid=False,
    nticks=30,
    gridcolor='rgba(255,255,255,0.1)',
    griddash="dash",
    gridwidth=0.5,
    secondary_y=False,
    showline=True,
    linewidth=1,
    linecolor='#FCBB00',
    zeroline=True,
    zerolinewidth=1,
    zerolinecolor='white',
    # range=[-120, 150]
)
fig.update_xaxes(
    title_text="<b>Time sec <b>",
    linecolor='black',
    showgrid=False,
)

fig.update_yaxes(
    title_text="<b>Pressure  mbar</b>",
    showgrid=False,
    secondary_y=True,
    showline=True,
    linewidth=2,
    nticks=30,
    linecolor='blue',
    tickformat='.1e',
    exponentformat='power',
    showexponent='all',
    zeroline=True,
    zerolinewidth=1,
    zerolinecolor='blue',
    # range=[0, 1],
    range = list([1e-8, 1e-4]),
    dtick = 0.5e-5,
    tick0 = 1e-8
)

fig.update_layout(
    autosize=True,
    plot_bgcolor='#0F0D0D',
    paper_bgcolor='black',
    font_color='white',
    title_text=" ",
    showlegend=True,
    legend_title_text='',
    legend=dict(
        entrywidth=70,
        orientation="h",
        yanchor='bottom',
        xanchor='left',
        y=1.02,
        x=0,
        font=dict(
            family="Cooper",
            size=20,
            color="white"
        ),
        bgcolor="black",
        bordercolor="rgba(249,249,249,0.1)",
        borderwidth=1,
    ),
    grid=dict(),
    margin=dict(
        l=0,
        r=0,
        b=0,
        pad=10
    ),
)
layout = dbc.Container(
    fluid=True,
    children=[
        dbc.Row(
            style={"backgroundColor": "black", 'height': '80vh'},
            children=[
                deg.ExtendableGraph(
                    id='live_plot',
                    animate=True,
                    style={'height': '89vh', 'color': 'red'},
                    figure=fig
                ),
            ]
        )
    ]
)
