# ! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import dash_bootstrap_components as dbc
from dash import dcc, html
from PIL import Image
import dash_extendable_graph as deg
import os
import plotly.graph_objects as go
import datetime as dt
file_path = os.path.join(os.path.dirname(__file__), '../images/')

set_points = [
    {'label': html.Span(['set point1'], style={'color': 'rgba(0,176,240,1)', 'font-size': 20}), 'value': 'sp1'},
    {'label': html.Span(['set point2'], style={'color': 'rgba(0,176,240,1)', 'font-size': 20}), 'value': 'sp2'},
    {'label': html.Span(['set point3'], style={'color': 'rgba(0,176,240,1)', 'font-size': 20}), 'value': 'sp3'},
]
t = dt.datetime.now()
fig = go.Figure()
fig.update_yaxes(
    title_text="<b>Temperature  °C </b>",
    showgrid=True,
    nticks=11,
    gridcolor='rgba(255,255,255,0.1)',
    griddash="longdash",
    gridwidth=1,
    showline=True,
    linewidth=2,
    linecolor='#FCBB00',
    zeroline=True,
    zerolinewidth=2,
    zerolinecolor='white',
    range=[-50, 150]
)
fig.update_xaxes(
    title_text="<b>Time sec <b>",
    linecolor='black',
    showgrid=False,
)
fig.update_layout(
    autosize=True,
    plot_bgcolor='#0F0D0D',
    paper_bgcolor='black',
    font_color='white',
    showlegend=True,
    grid=dict(),
    margin=dict(
        l=10,
        r=50,
        b=10,
        t=10,
        pad=0
    ),
    legend=dict(
        entrywidth=40,
        orientation="h",
        yanchor='bottom',
        xanchor='right',
        x=0.45,
        y=1.05,
        font=dict(
            family="Courier",
            size=12,
            color="white"
        ),
        bgcolor="#393B38",
        bordercolor="white",
        borderwidth=1,
    ),
)

layout = html.Div(
    style={},
    children=[
        dbc.Row(
            align="",
            className='border-radius 2px',
            style={
                "background": 'rgba(14,137,79,0.5)',
                'height': '5vh',
                'border-top-left-radius': '4px',
                'border-top-right-radius': '4px',
            },
            children=[
                html.Span(
                    children=[
                        html.Img(
                            src=Image.open(file_path + 'chiller.png'),
                            style={
                                'height': '100%',
                                'width': '8%',
                            }),
                        'Chiller',
                    ],
                    style={
                        'color': 'rgba(0,176,240,1)',
                        'font-size': '30px',
                        'font-weight': 'bold'
                    }
                )
            ]
        ),
        dbc.Row(
            style={'margin-top': "10px"},
            children=[
                dbc.Col(
                    className='rounded',
                    style={
                        'margin-right': '8px',
                        'margin-left': '10px',
                        "backgroundColor": 'rgba(7,6,11,0.5)',
                        "border": "0.5px rgba(2,4,23,0.5) solid",
                        'border-top-left-radius': '4px',
                        'border-top-right-radius': '4px',
                    },
                    children=[
                        dbc.Row(
                            children=[
                                deg.ExtendableGraph(
                                    id='chiller_live_plot',
                                    animate=True,
                                    style={'height': '28vh', "backgroundColor": 'black', },
                                    figure=fig,
                                ),
                            ]
                        )
                    ]
                ),
            ]
        ),
        dbc.Row(
            style={'margin-top': '10px'},
            children=[
                dbc.Col(
                    className='rounded',
                    style={
                        'margin-right': '8px',
                        'margin-left': '10px',
                        "backgroundColor": 'rgba(7,6,11,1)',
                        "border": "0.5px rgba(2,4,23,0.5) solid",
                        'border-top-left-radius': '4px',
                        'border-top-right-radius': '4px',
                    },
                    children=[
                        dbc.Row(
                            style={
                                "backgroundColor": 'rgba(0,0,0,0.8)',
                                'border-top-left-radius': '4px',
                                'border-top-right-radius': '4px',
                                'border-bottom': '1px white solid'
                            },
                            children=[
                                html.Span('Machine Indicators')
                            ]
                        ),
                        dbc.Row(
                            style={
                                'margin-top': '20px',
                            },
                            children=[
                                dbc.Col(
                                    className='rounded',
                                    width=6,
                                    style={
                                        "backgroundColor": 'rgba(8,20,35,1)',
                                        "color": "rgba(205,83,4,0.8)",
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'margin-bottom': '10px',
                                        'margin-left': '13px',
                                        'margin-right': '10px',
                                        'width': '260px',
                                        "border": "2px rgba(0,0,0,1) solid",
                                    },
                                    children=[
                                        'Set tmp',
                                        html.Span(
                                            style={
                                                "backgroundColor": '',
                                                "color": "rgba(205,83,4,1)",
                                                'font-size': '27px',
                                                'font-weight': 'bold',
                                                'textAlign': 'center',
                                                'margin-left': '10px',
                                                'margin-right': '10px',
                                            },
                                            id='set_temperature',
                                            children=['000.00']
                                        ),
                                        '°C'

                                    ]
                                ),
                                dbc.Col(
                                    width=6,
                                    className='rounded',
                                    style={
                                        "backgroundColor": 'rgba(8,20,35,1)',
                                        "color": "rgba(203,17,17,0.8)",
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'margin-bottom': '10px',
                                        'margin-left': '13px',
                                        'margin-right': '10px',
                                        'width': '260px',
                                        "border": "2px rgba(0,0,0,1) solid",
                                    },
                                    children=[
                                        'High limit',
                                        html.Span(
                                            style={
                                                "backgroundColor": '',
                                                "color": "rgba(203,17,17,1)",
                                                'font-size': '25px',
                                                'font-weight': 'bold',
                                                'textAlign': 'center',
                                                'margin-left': '10px',
                                                'margin-right': '10px',
                                            },
                                            id='chiller_high_temperature',
                                            children=['000.00']
                                        ),
                                        '°C'
                                    ]
                                ),
                            ]
                        ),
                        dbc.Row(
                            style={'margin-top': '5px', },
                            children=[
                                dbc.Col(
                                    className='rounded',
                                    width=6,
                                    style={
                                        "backgroundColor": 'rgba(8,20,35,0.8)',
                                        "color": "rgba(205,83,4,1)",
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'margin-bottom': '10px',
                                        'margin-left': '13px',
                                        'margin-right': '10px',
                                        'width': '260px',
                                        "border": "2px rgba(0,0,0,1) solid",
                                    },
                                    children=[
                                        'Current',
                                        html.Span(
                                            style={
                                                "backgroundColor": '',
                                                "color": "rgba(205,83,4,1)",
                                                'font-size': '27px',
                                                'font-weight': 'bold',
                                                'textAlign': 'center',
                                                'margin-left': '10px',
                                                'margin-right': '10px',
                                            },
                                            id='curr_temperature',
                                            children=['000.00']
                                        ),
                                        '°C',
                                    ]
                                ),
                                dbc.Col(
                                    width=6,
                                    className='rounded',
                                    style={
                                        "backgroundColor": 'rgba(8,20,35,1)',
                                        "color": "rgba(88,112,2246,1)",
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'margin-bottom': '10px',
                                        'margin-left': '13px',
                                        'margin-right': '10px',
                                        'width': '260px',
                                        "border": "2px rgba(0,0,0,1) solid",
                                    },
                                    children=[
                                        'Low limit',
                                        html.Span(
                                            style={
                                                "backgroundColor": '',
                                                "color": "rgba(88,112,2246,1)",
                                                'font-size': '27px',
                                                'font-weight': 'bold',
                                                'textAlign': 'center',
                                                'margin-left': '10px',
                                                'margin-right': '10px',
                                            },
                                            id='chiller_low_temperature',
                                            children=['000.00']
                                        ),
                                        '°C'
                                    ]
                                ),
                            ]
                        ),
                        dbc.Row(
                            style={'margin-top': '5px'},
                            children=[
                                dbc.Col(
                                    width=6,
                                    className='rounded',
                                    style={
                                        "backgroundColor": 'rgba(8,20,35,1)',
                                        "color": "rgba(91,123,6,0.8)",
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'margin-bottom': '10px',
                                        'margin-left': '13px',
                                        'margin-right': '10px',
                                        'width': '260px',
                                        "border": "2px rgba(0,0,0,1) solid",
                                    },
                                    children=[
                                        'set point',
                                        html.Span(
                                            style={
                                                "backgroundColor": '',
                                                "color": "rgba(91,123,6,1)",
                                                'font-size': '27px',
                                                'font-weight': 'bold',
                                                'textAlign': 'center',
                                                'margin-left': '10px',
                                                'margin-right': '10px',
                                            },
                                            id='chiller_set_point_indicator',
                                            children=['sp1']
                                        )
                                    ]
                                ),
                                dbc.Col(
                                    width=6,
                                    className='rounded ',
                                    style={
                                        "backgroundColor": 'rgba(8,20,35,1)',
                                        "color": "rgba(91,123,6,0.8)",
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'margin-bottom': '10px',
                                        'margin-left': '13px',
                                        'margin-right': '10px',
                                        'width': '260px',
                                        "border": "2px rgba(0,0,0,1) solid",
                                    },
                                    children=[
                                        'Ext temp',
                                        html.Span(
                                            style={
                                                "backgroundColor": '',
                                                "color": "rgba(91,123,6,1)",
                                                'font-size': '27px',
                                                'font-weight': 'bold',
                                                'textAlign': 'center',
                                                'margin-left': '10px',
                                                'margin-right': '10px',
                                            },
                                            id='chiller_ext_temperature',
                                            children=['000.00']
                                        ), '°C'
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
            ]
        ),
        dbc.Row(
            children=[
                dbc.Col(
                    className='rounded',
                    style={
                        'margin-top': '10px',
                        'margin-right': '8px',
                        'margin-left': '10px',
                        'height': '26vh',
                        "backgroundColor": 'rgba(7,6,11,1)',
                        "border": "0.5px rgba(2,4,23,0.5) solid",
                        'border-top-left-radius': '4px',
                        'border-top-right-radius': '4px',
                    },
                    children=[
                        dbc.Row(
                            style={
                                "backgroundColor": 'rgba(0,0,0,1)',
                                'border-top-left-radius': '4px',
                                'border-top-right-radius': '4px',
                                'border-bottom': '1px white solid',
                            },
                            children=[html.Span('Machine Controls')]
                        ),
                        dbc.Row(
                            style={'margin-top': '20px'},
                            children=[
                                dbc.Col(
                                    width=4,
                                    children=[
                                        dbc.Row(
                                            style={'margin-left': '5px', },
                                            children=[
                                                dbc.Button(
                                                    outline=True,
                                                    children=[
                                                        html.Span(
                                                            style={
                                                                'font-size': '25px',
                                                                'width': '140px',
                                                                'font-weight': 'bold',
                                                                'height': '5vh',
                                                            },
                                                            children=[
                                                                'Start',
                                                            ]
                                                        )
                                                    ],
                                                    id='chiller_run',
                                                    n_clicks=None,
                                                    disabled=True,
                                                    className='btn btn-outline-success btn-rounded',
                                                    style={
                                                        'font-size': '15px',
                                                        'width': '160px',
                                                        'height': '5vh',
                                                    },
                                                ),
                                            ]
                                        ),
                                        dbc.Row(
                                            className='rounded',
                                            id='chiller-run-status_text_indicator',
                                            style={
                                                'margin-top': '20px',
                                                "backgroundColor": 'rgba(8,20,35,1)',
                                                "border": "2px rgba(0,0,0,1) solid",
                                                'width': '160px',
                                                'height': '5vh',
                                                'textAlign': 'center',
                                                'margin-left': '5px',
                                            },
                                            children=[
                                            ]
                                        )
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    children=[
                                        dbc.Row(
                                            style={
                                                'textAlign': 'center',
                                                'margin-right': '20px',
                                                'height': '5vh',
                                            },
                                            children=[
                                                dcc.Dropdown(
                                                    id='chiller_set_point',
                                                    disabled=False,
                                                    clearable=False,
                                                    options=set_points,
                                                    style={
                                                        "backgroundColor": 'rgba(7,6,11,1)',
                                                        'font-weight': 'bold',
                                                        'height': '4vh',
                                                    },
                                                    optionHeight=40,
                                                    maxHeight=150,
                                                    value='sp1',
                                                ),
                                            ]
                                        ),
                                        dbc.Row(
                                            style={
                                                'margin-top': '20px', },
                                            children=[
                                                dcc.Input(
                                                    className='rounded',
                                                    style={
                                                        "backgroundColor": 'rgba(255,155,2,0.1)',
                                                        "border": "2px rgba(255,155,2,0.2) solid",
                                                        'width': '150px',
                                                        'color': 'rgba(255,155,2,0.8)',
                                                        'height': '5vh',
                                                        'textAlign': 'center',
                                                        'font-size': '25px',
                                                        'font-weight': 'bold',
                                                        'margin-left': '10px',
                                                    },
                                                    id='initial_set_temp',
                                                    placeholder='startup_temp',
                                                )
                                            ]
                                        )
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    className='rounded',
                                    children=[
                                        dbc.Row(
                                            children=[
                                                dcc.Input(
                                                    className='rounded',
                                                    style={
                                                        "backgroundColor": 'rgba(203,17,17,0.2)',
                                                        "border": "2px rgba(203,17,17,0.3) solid",
                                                        'width': '160px',
                                                        'height': '5vh',
                                                        'color': 'rgba(203,17,17,1)',
                                                        'textAlign': 'center',
                                                        'font-size': '25px',
                                                        'font-weight': 'bold',
                                                    },
                                                    id='high_limit_input',
                                                    value='Nan',
                                                    disabled=True,
                                                    placeholder='high_limit',

                                                )
                                            ]
                                        ),
                                        dbc.Row(
                                            style={
                                                'margin-top': '20px', },
                                            children=[
                                                dcc.Input(
                                                    className='rounded',
                                                    style={
                                                        "backgroundColor": 'rgba(88,112,2246,0.2)',
                                                        "border": "2px rgba(88,112,2246,0.3) solid",
                                                        'width': '160px',
                                                        'height': '5vh',
                                                        'color': 'rgba(88,112,2246,1)',
                                                        'textAlign': 'center',
                                                        'font-size': '25px',
                                                        'font-weight': 'bold',
                                                    },
                                                    id='low_limit_input',
                                                    value='Nan',
                                                    disabled=True,
                                                    placeholder='low_limit',
                                                )
                                            ]
                                        ),
                                    ]
                                )
                            ]
                        ),
                        dbc.Row(
                            style={
                                'margin-top': '10px',
                                'margin-left': '10px',
                                'margin-right': '10px',
                                'border-top': "1px red solid",
                            },
                            children=[
                                dbc.Col(
                                    width=4,
                                    style={'margin-top': '15px'},
                                    children=[
                                        dbc.Button(
                                            outline=True,
                                            children=[
                                                html.Span(
                                                    style={
                                                        'font-size': '25px',
                                                        'width': '140px',
                                                        'font-weight': 'bold',
                                                        'height': '5vh', },
                                                    children=[
                                                        'Check',
                                                    ]
                                                )
                                            ],
                                            id='chiller_check',
                                            n_clicks=None,
                                            disabled=True,
                                            className='btn btn-outline-info btn-rounded',
                                            style={
                                                'font-size': '15px',
                                                'width': '160px',
                                                'height': '5vh',
                                            },
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={'margin-top': '15px'},
                                    children=[
                                        dbc.Button(
                                            outline=True,
                                            children=[
                                                html.Span(
                                                    style={
                                                        'font-size': '25px',
                                                        'width': '140px',
                                                        'font-weight': 'bold',
                                                        'height': '5vh', },
                                                    children=[
                                                        'Load',
                                                    ]
                                                )
                                            ],
                                            id='chiller_load_settings',
                                            n_clicks=None,
                                            disabled=True,
                                            className='btn btn-outline-warning btn-rounded',
                                            style={
                                                'font-size': '15px',
                                                'width': '160px',
                                                'height': '5vh',
                                            },
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={'margin-top': '15px'},
                                    children=[
                                        dbc.Button(
                                            outline=True,
                                            children=[
                                                html.Span(
                                                    style={
                                                        'font-size': '25px',
                                                        'width': '140px',
                                                        'font-weight': 'bold',
                                                        'height': '5vh', },
                                                    children=[
                                                        'Write',
                                                    ]
                                                )
                                            ],
                                            id='chiller_write_settings',
                                            n_clicks=None,
                                            disabled=True,
                                            className='btn btn-outline-success btn-rounded',
                                            style={
                                                'font-size': '15px',
                                                'width': '160px',
                                                'height': '5vh',
                                            },
                                        ),
                                    ]
                                ),
                            ]
                        )
                    ]
                )
            ]
        ),
    ]
)
