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
    style={},
    children=[
        dbc.Row(
            align="center",
            style={
                "background": 'rgba(155,166,15,0.5)',
                'height': '5vh',
                'border-top-left-radius': '4px',
                'border-top-right-radius': '4px',
            },
            children=[
                html.Span(
                    children=[
                        html.Img(
                            src=Image.open(file_path + 'database-storage.png'),
                            style={
                                'height': '30%',
                                'width': '10%',
                            }),
                        'Database',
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
                                html.Span('Host')
                            ]
                        ),
                        dbc.Row(
                            style={
                                'margin-top': '10px',
                            },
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
                                                            src=Image.open(file_path + 'database_connect.png'),
                                                            style={
                                                                'height': '80%',
                                                                'width': '40%',
                                                            }
                                                        )
                                                    ]
                                                )
                                            ],
                                            id='database_conn_host',
                                            n_clicks=None,
                                            className='btn btn-outline-success btn-rounded',
                                            style={
                                                "color": "",
                                                'font-size': '15px',
                                                'width': '160px',
                                                'height': '5vh',
                                            },
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={
                                        "backgroundColor": '',
                                    },
                                    children=[
                                        dcc.Input(
                                            className='rounded',
                                            id="create_table_input",
                                            style={
                                                "backgroundColor": 'rgba(155,166,15,0.1)',
                                                "color": "lightgreen",
                                                'font-size': '20px',
                                                'width': '160px',
                                                'height': '5vh',
                                                "border": "2px rgba(155,166,15,0.1) solid",

                                            },
                                            type="text",
                                            size='15',
                                            value='',
                                            disabled=False,
                                            placeholder="data base name",
                                            debounce=True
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
                                                        'Create',
                                                        html.Img(
                                                            src=Image.open(file_path + 'create_table.png'),
                                                            style={
                                                                'height': '70%',
                                                                'width': '35%',
                                                            }
                                                        )
                                                    ]
                                                ),
                                            ],
                                            id='create-table',
                                            n_clicks=None,
                                            outline=True,
                                            disabled=True,
                                            color="info",
                                            className='btn btn-outline-warning rounded  ',
                                            style={
                                                'font-size': '15px',
                                                'width': '160px',
                                                'height': '5vh',
                                            },
                                        ),
                                    ]
                                ),
                                dbc.Row(
                                    style={"background": "", 'height': '', 'margin-top': '10px', 'margin-right': '', },
                                    children=[
                                        dbc.Col(
                                            width=4,
                                            children=[
                                                dbc.Row(
                                                    style={"background": "", 'height': '5vh', 'margin-top': '10px',
                                                           'margin-bottom': '10px', },
                                                    children=[
                                                        dbc.Col(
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
                                                                    src=Image.open(file_path + 'host.png'),
                                                                    style={
                                                                        'height': '100%',
                                                                        'width': '80%',
                                                                        'margin-left': '30px',
                                                                    }
                                                                )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            id='host-db-status',
                                                            style={"background": "", 'margin-top': '',
                                                                   'marginBottom': ''},
                                                            children=[
                                                                html.Img(src=Image.open(file_path + 'offline.png'))
                                                            ]
                                                        ),
                                                    ]
                                                )
                                            ]
                                        ),
                                        dbc.Col(
                                            width=8,
                                            style={"backgroundColor": "", },
                                            children=[
                                                dbc.Row(
                                                    className='rounded',
                                                    style={
                                                        "backgroundColor": 'rgba(4,7,0,1)',
                                                        "color": "rgba(52,91,15,1)",
                                                        'font-size': '17px',
                                                        'font-weight': 'bold',
                                                        'width': '380px',
                                                        'height': '6vh',
                                                        "border": "5px rgba(79,174,47,0.3) solid",
                                                        'justify': 'center',
                                                        'margin-left': '',
                                                        'margin-top': '',
                                                    },
                                                    children=[
                                                        html.Div(
                                                            id='db_host_display',
                                                            style={'margin-top': '5px'},
                                                            children=[]
                                                        )
                                                    ]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                            ]
                        ),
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
                                'border-bottom': '1px white solid',
                            },
                            children=[
                                html.Span('DAQ-System')
                            ]
                        ),
                        dbc.Row(
                            style={'height': '8vh'},
                            children=[
                                dbc.Col(
                                    width=3,
                                    style={"backgroundColor": "", 'margin-left': '60px', 'margin-top': '15px', },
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
                                                            src=Image.open(file_path + 'database_connect.png'),
                                                            style={
                                                                'height': '80%',
                                                                'width': '40%',
                                                            }
                                                        )
                                                    ]
                                                )
                                            ],
                                            id='database_conn_RPI',
                                            n_clicks=None,
                                            disabled=True,
                                            className='btn btn-outline-success btn-rounded',
                                            style={
                                                "color": "",
                                                'font-size': '15px',
                                                'width': '160px',
                                                'height': '5vh',
                                            },
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=3,
                                    style={
                                        "background": "",
                                        'margin-top': '5px',
                                        'margin-left': '',
                                        'margin-bottom': '15px',
                                        "color": "rgba(0,176,240,1)",
                                        'height': '7vh',
                                        'text-Align': 'center',
                                    },
                                    children=[
                                        html.Img(
                                            src=Image.open(file_path + 'raspberrypi.png'),
                                            style={
                                                'height': '100%',
                                                'width': '80%',
                                                'margin-left': '40%',
                                            }
                                        )
                                    ]
                                ),
                                dbc.Col(
                                    width=3,
                                    id='RPI-db-status',
                                    style={"background": "", 'margin-top': '15px', 'height': '20%',
                                           'width': '20%', 'margin-left': '0px', },
                                    children=[
                                        html.Img(src=Image.open(file_path + 'offline.png'))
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
