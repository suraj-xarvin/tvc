#! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------

from dash import dcc, html
import dash_daq as daq
import dash_bootstrap_components as dbc

Class_type = {
    'main_page_divH_style': " rounded",
    'main_page_divA_style': "rounded",
}

main_page_divH_style = {
    "backgroundColor": "black",
    'font-size': "20px",
    "textAlign": "",
    'font-weight': "bold",
    'color': "white",
    "padding": '',
}

main_page_divA_style = {
    "backgroundColor": "#0F0F0F",
    'font-size': "20px",
    "textAlign": "center",
    'font-weight': "bold",
    'color': "#3E9803",
    "padding": '',

}
logo_main = {
    "background_color": "black",
    "text_color": 'rgba(0,176,240,1)',
    "className": "rounded",
    "text_size": "30px",
    "font-weight": "bold",
    "textAlign": "center",
    "base_color": "black",
    "padding": "",
}

logo_sub = {
    "background_color": "black",
    "text_color": 'rgba(0,176,240,1)',
    "className": "rounded",
    "text_size": "20px",
    "font-weight": "bold",
    "textAlign": "center",
    "padding": "",
}

layout = dbc.Container(
    fluid=True,
    children=[
        html.Div(
            style={"backgroundColor": "black", },
            children=[
                dbc.Row(
                    style={"backgroundColor": 'black', 'height': "100%"},
                    children=[
                        html.Div(
                            children=[
                                dbc.Row(
                                    children=[
                                        html.Div(
                                            style={
                                                "backgroundColor": logo_main["base_color"],
                                                "font-size": "20px",
                                                "textAlign": "center",
                                                "font-weight": "bold",
                                            },
                                            children=[
                                                html.Div(
                                                    className=logo_main["className"],
                                                    style={
                                                        "backgroundColor": logo_main[
                                                            "background_color"],
                                                        'font-size': logo_main["text_size"],
                                                        "textAlign": logo_main["textAlign"],
                                                        "font-weight": logo_main["font-weight"],
                                                        'color': logo_main["text_color"],
                                                        "padding": logo_main["padding"],
                                                    },
                                                    children=[
                                                        "StarOps Systems Private Limited ",
                                                    ]
                                                ),
                                                html.Div(
                                                    className=logo_sub["className"],
                                                    style={
                                                        "backgroundColor": logo_sub["background_color"],
                                                        'font-size': logo_sub["text_size"],
                                                        "textAlign": logo_sub["textAlign"],
                                                        'font-weight': logo_sub["font-weight"],
                                                        'color': logo_sub["text_color"],
                                                        "padding": logo_sub["padding"],
                                                    },
                                                    children=[
                                                        "Thermal Vacuum Chamber",
                                                    ]
                                                )
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"backgroundColor": 'black', }),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=[
                                                        "Project name:",
                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=5,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id="Project_Name",
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "black", "height": '1px'}),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=[
                                                        "DUT:",
                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=5,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='dut',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "black", "height": '1px'}),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=[
                                                        "DUT quantity:",
                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='dut_Qty',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "black", "height": '1px'}),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=[
                                                        "DUT IDs:",
                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=2,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='dut_ID1',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=2,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='dut_ID2',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=2,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='dut_ID3',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=2,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='dut_ID4',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "black", "height": '1px'}),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=["Start date:"]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='Start_Date',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=["Start time:"]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='Start_Time',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "black", "height": '1px'}),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=["End date:"]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='End_Date',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=["End time:"]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='End_Time',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "black", "height": '1px'}),
                                dbc.Row(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dbc.Col(
                                            width=3,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    className=Class_type['main_page_divH_style'],
                                                    style=main_page_divH_style,
                                                    children=[
                                                        "Operator name:",
                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=5,
                                            style={
                                                "backgroundColor": 'black'
                                            },
                                            children=[
                                                html.Div(
                                                    id='USER_NAME',
                                                    className=Class_type['main_page_divA_style'],
                                                    style=main_page_divA_style,
                                                    children=[]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                html.Hr(style={"color": "white", "height": '1px'}),
                            ],
                        ),
                        html.Div(
                            children=[
                                dbc.Row(
                                    children=[
                                        dbc.Col(
                                            width=5,
                                            style={"backgroundColor": "black", },
                                            children=[
                                                dbc.Row(
                                                    style={"backgroundColor": "black"},
                                                    className='border border-success',
                                                    children=[
                                                        dbc.Col(
                                                            width=7,
                                                            style={"backgroundColor": "black", },
                                                            children=[
                                                                dbc.Button(
                                                                    'Stop',
                                                                    className="btn btn-outline-danger btn-rounded",
                                                                    id='stop_button',
                                                                    disabled=True,
                                                                    color="danger",
                                                                    outline=True,
                                                                    n_clicks=None,
                                                                    style={
                                                                        "textColor": "",
                                                                        'font-size': '20px',
                                                                        'width': '140px',
                                                                        'height': '5vh',
                                                                        'margin-top': '15px',
                                                                    },
                                                                ),
                                                                html.Div(
                                                                    id="Stop_indicator",
                                                                    style={
                                                                        "color": "green",
                                                                        'font-size': '20px',
                                                                        'width': '140px',
                                                                        'height': '',
                                                                        'margin-top': '10px',
                                                                        'text-align': 'center'
                                                                    },
                                                                    children=[]
                                                                ),
                                                                dbc.Button(
                                                                    'Start',
                                                                    className='btn btn-outline-success btn-rounded ',
                                                                    id='start',
                                                                    color="success",
                                                                    outline=True,
                                                                    n_clicks=None,
                                                                    disabled=True,
                                                                    style={
                                                                        'font-size': '20px',
                                                                        'width': '140px',
                                                                        'height': '5vh',
                                                                        'margin-top': '15px',
                                                                    },
                                                                ),
                                                                html.Div(
                                                                    id="Main_Run_indicator",
                                                                    style={
                                                                        "color": "green",
                                                                        'font-size': '20px',
                                                                        'width': '140px',
                                                                        'height': '',
                                                                        'margin-top': '10px',
                                                                        'text-align': 'center'
                                                                    },
                                                                    children=[]
                                                                ),
                                                                html.Hr(style={'color': 'black'}),
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            width=5,
                                                            style={"backgroundColor": "black", },
                                                            children=[
                                                                html.Br(),
                                                                daq.BooleanSwitch(
                                                                    id='Lock',
                                                                    on=False,
                                                                    color='rgba(0,176,240,1)',
                                                                    disabled=False,
                                                                    label={
                                                                        'label': "Master lock",
                                                                        "style": {
                                                                            'color': 'rgba(0,176,240,1)',
                                                                        },
                                                                    },
                                                                    labelPosition="bottom",
                                                                    theme='dark',
                                                                ),
                                                                html.Div(
                                                                    id="Lock_indicator",
                                                                    style={},
                                                                    children=[],
                                                                ),
                                                            ]
                                                        ),

                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={"backgroundColor": "black", 'margin-left': '10px'},
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Button(
                                                            'Load',
                                                            id='main-load',
                                                            n_clicks=None,
                                                            outline=True,
                                                            color="info",
                                                            className='btn btn-outline-warning btn-rounded ',
                                                            style={
                                                                'font-size': '15px',
                                                                'width': '140px',
                                                                'height': '5vh',
                                                            },
                                                        ),
                                                    ]
                                                ),
                                                dbc.Row(
                                                    children=[
                                                        html.Div(
                                                            id='main-load-indicator',
                                                            children=[],
                                                            style={
                                                                "color": "green",
                                                                'font-size': '15px',
                                                                'width': '140px',
                                                                'height': '5vh',
                                                            },
                                                        ),
                                                    ]
                                                ),
                                                dbc.Row(
                                                    children=[
                                                        dbc.Button(
                                                            'Update graph',
                                                            id='Update-graph',
                                                            n_clicks=None,
                                                            outline=True,
                                                            color="info",
                                                            className='btn btn-outline-info btn-rounded ',
                                                            style={
                                                                'font-size': '15px',
                                                                'width': '140px',
                                                                'height': '5vh',
                                                            },
                                                        ),
                                                    ]
                                                ),
                                                dbc.Row(
                                                    children=[
                                                        html.Div(
                                                            id='Update-graph-indicator',
                                                            children=[],
                                                            style={
                                                                "color": "green",
                                                                'font-size': '15px',
                                                                'width': '140px',
                                                                'height': '5vh',
                                                            },
                                                        ),
                                                    ]
                                                ),
                                            ]
                                        ),
                                        dbc.Col(
                                            width=3,
                                            style={"backgroundColor": "black", },
                                            children=[
                                                dcc.ConfirmDialogProvider(
                                                    id='Main_clear',
                                                    message='! Are you sure you want to continue?',
                                                    children=[
                                                        html.Button(
                                                            "Clear all",
                                                            id="Main_clear_confirm",
                                                            className='btn btn-outline-danger btn-rounded',
                                                            style={
                                                                "textColor": "black",
                                                                'font-size': '20px',
                                                                'width': '140px',
                                                                'height': '5vh',
                                                            },
                                                            n_clicks=None,
                                                        ),
                                                    ]
                                                ),
                                                dbc.Popover(
                                                    children=[
                                                        dbc.PopoverHeader('Are you sure!'),
                                                    ],
                                                    target='Main_clear',
                                                    trigger="hover",
                                                ),
                                                html.Div(
                                                    id="Clear_indicator",
                                                    children=[],
                                                    style={
                                                        "textColor": "black",
                                                        'font-size': '20px',
                                                        'width': '140px',
                                                        'height': '5vh',
                                                    },
                                                ),
                                            ],
                                        ),
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
            ]
        )
    ]
)
