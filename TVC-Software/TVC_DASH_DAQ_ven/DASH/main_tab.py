#! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import dash_bootstrap_components as dbc

from sub_tabs import monitor_sub_tab
from sub_tabs import project_input_sub_tab
from sub_tabs import sensor_settings_sub_tab
from sub_tabs import test_plan_sub_tab

from dash import dcc, html
from dash.dependencies import Input, Output
from main_tab_AOD import AOD

tabs_styles = {"background": "black", }

tab_style = {
    "background": "#232222",
    'text-transform': 'uppercase',
    'color': 'rgba(0,176,240,1)',
    'font-size': '15px',
    'opacity': "0.5",
    'height': '2vh',
    "textAlign": "center",
    'font-weight': 'bold',
    'line-height': '0.5vh',
}

tab_selected_style = {
    "background": 'rgba(0,12,255,0.1)',
    'text-transform': 'uppercase',
    'color': 'white',
    'font-size': '20px',
    'font-weight': 'bold',
    'opacity': "",
    'height': '2vh',
    "textAlign": "center",
    'line-height': '0.5vh',
}

layout = dbc.Container(
    fluid=True,
    children=[
        dbc.Row(
            children=[
                dbc.Col(
                    style={"backgroundColor": "black", },
                    width=5,
                    children=[
                        AOD.layout
                    ]
                ),
                dbc.Col(
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Tabs(
                            style=tabs_styles,
                            id='tab',
                            value='real_time',
                            children=[
                                dcc.Tab(
                                    className="border border-success rounded",
                                    style=tab_style,
                                    selected_style=tab_selected_style,
                                    label="Project Input",
                                    value="Project_Input",
                                    children=[
                                        project_input_sub_tab.layout
                                    ]
                                ),
                                dcc.Tab(
                                    className="border border-success rounded",
                                    style=tab_style,
                                    selected_style=tab_selected_style,
                                    label="Test plan",
                                    value="test_plan",
                                    children=[
                                        test_plan_sub_tab.layout
                                    ]
                                ),
                                dcc.Tab(
                                    className="border border-success rounded",
                                    style=tab_style,
                                    selected_style=tab_selected_style,
                                    label="Sensor Settings",
                                    value="sensor_settings",
                                    children=[
                                        sensor_settings_sub_tab.layout
                                    ]
                                ),
                                dcc.Tab(
                                    className="border border-success rounded",
                                    style=tab_style,
                                    selected_style=tab_selected_style,
                                    label="Monitor",
                                    value="real_time",
                                    children=[
                                        monitor_sub_tab.layout
                                    ]
                                ),
                            ]
                        )
                    ]
                ),
            ]
        )
    ]
)
