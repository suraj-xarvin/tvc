# ! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import dash_bootstrap_components as dbc
import dash_daq as daq
from dash import dcc, html
from device_health_tabs import chamber, chiller, DAQ_system, data_base
from APP.App import app
from PIL import Image

layout = dbc.Container(
    fluid=True,
    style={},
    children=[
        dbc.Row(
            style={"background": "", 'height': '49vh', 'margin-left': '5px', 'margin-right': '5px'},
            children=[
                dbc.Col(
                    width=8,
                    style={"background": "", 'margin-right': ''},
                    children=[
                        dbc.Row(
                            style={
                                "background": " ",
                                'margin-right': '',
                                'height': '35vh',
                            },
                            children=[
                                dbc.Col(
                                    className=' rounded ',
                                    width=6,
                                    style={
                                        "background": "rgba(93,102,90,0.2)",
                                        'width': '49%',
                                        'margin-right': '9px',
                                        "border": "0.5px rgba(2,4,23,0.5) solid",
                                    },
                                    children=[
                                        DAQ_system.layout
                                    ]
                                ),
                                dbc.Col(
                                    className='rounded',
                                    width=6,
                                    style={
                                        "background": "rgba(93,102,90,0.2)",
                                        'width': '48.9%',
                                        'margin-right': '',
                                        "border": "0.5px rgba(2,4,23,0.5) solid",
                                    },
                                    children=[
                                        data_base.layout
                                    ]
                                ),
                            ]
                        ),
                        dbc.Row(
                            className='rounded',
                            style={
                                "background": "rgba(93,102,90,0.2)",
                                'width': '100.6%',
                                'margin-top': '10px',
                                'height': '52vh',
                                "border": "0.5px rgba(2,4,23,0.5) solid",
                            },
                            children=[
                                chamber.layout
                            ]
                        )
                    ]
                ),
                dbc.Col(
                    width=4,
                    className=' rounded ',
                    style={
                        "background": "rgba(93,102,90,0.2)",
                        'margin-right': '',
                        "border": "0.5px rgba(2,4,23,0.5) solid",
                    },
                    children=[
                        chiller.layout
                    ]
                )
            ]
        )
    ]
)

if __name__ == '__main__':
    app.run_server(host='0.0.0.0', port=8050, debug=True, use_reloader=True)
