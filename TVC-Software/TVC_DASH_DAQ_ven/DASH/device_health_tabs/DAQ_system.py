# ! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import os
import dash_bootstrap_components as dbc
from dash import dcc, html
from PIL import Image

file_path = os.path.join(os.path.dirname(__file__), '../images/')
layout = html.Div(
    children=[
        dbc.Row(
            align="center",
            style={
                "background": " rgba(168,29,39,0.5)",
                'height': '5vh',
                'border-top-left-radius': '4px',
                'border-top-right-radius': '4px',
            },
            children=[
                html.Span(
                    children=[
                        'DAQ System'
                    ],
                    style={
                        'color': 'rgba(0,176,240,1)',
                        'font-size': '30px',
                        'font-weight': 'bold',
                        'textAlign': 'center',
                    }
                )
            ]
        ),
        dbc.Row(
            style={"background": "", 'margin-top': '15px'},
            children=[
                dbc.Col(
                    width=4,
                    style={"backgroundColor": "", },
                    children=[
                        dbc.Button(
                            outline=True,
                            children=[
                                html.Span(
                                    style={
                                        'font-size': '15px',
                                        'width': '150px',
                                        'font-weight': 'bold',
                                        'height': '5vh', },
                                    children=[
                                        'Connect',
                                        html.Img(
                                            src=Image.open(file_path + 'rj45.png'),
                                            style={
                                                'height': '80%',
                                                'width': '40%',
                                            }
                                        )
                                    ]
                                )
                            ],
                            id='Lan_conn',
                            n_clicks=None,
                            className='btn btn-outline-success btn-rounded',
                            style={
                                "color": "",
                                'font-size': '15px',
                                'width': '160px',
                                'height': '5vh',
                                'marginBottom': '2vh',
                            },
                        ),
                        dbc.Spinner(
                            html.Div(
                                id='Lan_conn_indicator',
                                children=[
                                ],
                                style={'color': 'green', 'font-size': 20},
                            ),
                            color='green',
                        ),
                    ]
                ),
                dbc.Col(
                    width=4,
                    style={"backgroundColor": "", },
                    children=[
                        dbc.Button(
                            children=[
                                html.Span(
                                    style={
                                        'font-size': '15px',
                                        'font-weight': 'bold',
                                        'width': '150px',
                                        'height': '5vh', },
                                    children=[
                                        'Load settings',
                                        html.Img(
                                            src=Image.open(file_path + 'settings.png'),
                                            style={
                                                'height': '70%',
                                                'width': '30%',
                                            }
                                        )
                                    ]
                                ),
                            ],
                            id='load-settings',
                            n_clicks=None,
                            outline=True,
                            color="info",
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
                    width=2,
                    style={
                        "background": "",
                        'margin-top': '',
                        'marginBottom': '',
                        "color": "rgba(0,176,240,1)",
                        'font-weight': 'bold',
                        'font-size': '20px',
                    },
                    children=[
                        html.Img(
                            src=Image.open(file_path + 'raspberrypi.png'),
                            style={
                                'height': '80%',
                                'width': '80%',
                                'margin-left': '20px',
                                'margin-top': '',
                            }
                        )
                    ]
                ),
                dbc.Col(
                    width=2,
                    style={"background": "", 'margin-top': '', 'marginBottom': ''},
                    id='RPI-connect-status',
                    children=[
                        html.Img(src=Image.open(file_path + 'offline.png'))
                    ]
                ),
            ]
        ),
        dbc.Row(
            children=[
                dbc.Col(
                    width=4,
                    children=[html.Div(id='hidden-raspberrypi-display', style={'display': 'none'})]
                ),
            ]
        ),
        dbc.Row(
            className='rounded',
            style={
                "backgroundColor": 'rgba(4,7,0,1)',
                "color": "rgba(52,91,15,1)",
                'font-size': '17px',
                'font-weight': 'bold',
                'width': '550px',
                'height': '20vh',
                "border": "5px rgba(79,174,47,0.3) solid",
                'justify': 'center',
                'margin-left': '2px',
            },
            children=[
                html.Span(
                    id='RPI-connection-display',
                    style={'margin-top': '5px'},
                    children=[]
                )
            ]
        ),
    ]
)
