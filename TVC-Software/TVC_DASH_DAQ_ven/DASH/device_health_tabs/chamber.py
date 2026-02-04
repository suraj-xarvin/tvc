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

import os

file_path = os.path.join(os.path.dirname(__file__), '../images/')

layout = html.Div(
    style={},
    children=[
        dbc.Row(
            align="",
            style={
                "background": 'rgba(8,143,147,0.5)',
                'height': '5vh',
                'border-top-left-radius': '4px',
                'border-top-right-radius': '4px',
            },
            children=[
                html.Span(
                    children=[
                        html.Img(
                            src=Image.open(file_path + 'vacuum-chamber.png'),
                            style={
                                'height': '82%',
                                'width': '5%',
                            }),
                        'Chamber',
                    ],
                    style={
                        'color': 'rgba(0,176,240,1)',
                        'font-size': '30px',
                        'font-weight': 'bold'
                    }
                )
            ]
        ),
    ]
)
