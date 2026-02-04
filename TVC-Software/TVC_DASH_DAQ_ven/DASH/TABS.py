# ! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import main_tab
import plot_tab
import device_tab
import dash_bootstrap_components as dbc
from dash import dcc, html

tabs_styles = {"background": "",
               }

tab_style = {
    "background": "#232222",
    'text-transform': 'uppercase',
    'color': 'rgba(0,176,240,1)',
    'font-size': '17px',
    'font-weight': 'bold',
    'opacity': "0.5",
    'width': '10%',
    'line-height': '0.5vh',
    'height': '2vh',
}

tab_selected_style = {
    "background": 'rgba(0,12,255,0.1)',
    'text-transform': 'uppercase',
    'color': 'white',
    'font-size': '20px',
    'font-weight': 'bold',
    'opacity': "",
    'width': '10%',
    'line-height': '0.5vh',
    'height': '2vh',
}

layout = dbc.Container(
    fluid=True,
    children=[
        dbc.Row(
            style={"backgroundColor": "", },
            children=[
                dcc.Tabs(
                    style=tabs_styles,
                    id='main_tab',
                    value='main',
                    children=[
                        dcc.Tab(
                            value='devices',
                            style=tab_style,
                            selected_style=tab_selected_style,
                            className="border border-success rounded",
                            label="DEVICE STATE",
                            children=[
                                html.Div(
                                    style={"backgroundColor": "", },
                                    children=[
                                        html.Hr(style={"color": "red", "height": '1px'}),
                                        html.Div(
                                            children=device_tab.layout
                                        )
                                    ]
                                )
                            ]
                        ),
                        dcc.Tab(
                            value='main',
                            selected_style=tab_selected_style,
                            className="border border-success rounded",
                            style=tab_style,
                            label="Main",
                            children=[
                                html.Div(
                                    style={"backgroundColor": "black", },
                                    children=[
                                        html.Hr(style={"color": "red", "height": '1px'}),
                                        html.Div(
                                            children=main_tab.layout
                                        )
                                    ]
                                )
                            ]
                        ),
                        dcc.Tab(
                            value='plot',
                            style=tab_style,
                            selected_style=tab_selected_style,
                            className="border border-success rounded",
                            label="Plot",
                            children=[
                                html.Div(
                                    style={"backgroundColor": "", },
                                    children=[
                                        html.Hr(style={"color": "red", "height": '1px'}),
                                        html.Div(
                                            children=plot_tab.layout
                                        )
                                    ]
                                )
                            ]
                        ),
                    ]
                )
            ]
        )
    ]
)
