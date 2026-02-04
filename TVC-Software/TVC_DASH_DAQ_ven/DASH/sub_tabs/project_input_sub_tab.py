#! /venv python3
__author__ = "Girisha BB"

__version__ = "1.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------


from dash import dcc, html
import dash_daq as daq
import dash_bootstrap_components as dbc

Class_type = {
    'project_input_head': "rounded",
    'project_input_input': 'rounded',
}

project_input_style = {
    "backgroundColor": "rgba(40,180,99,0.3)",
    "padding": "4px",
    "color": 'rgba(0,176,240,1)',
    'font-size': '',
}

project_input_Header_style = {
    "backgroundColor": "",
    'font-size': "24px",
    "textAlign": "",
    'font-weight': "bold",
    'color': "white",
    "padding": '',
}

layout = dbc.Container(
    fluid=True,
    style={"backgroundColor": "black", },
    children=[
        html.Hr(style={"color": "red", "height": '1px'}),
        dbc.Row(
            style={
                "backgroundColor": 'black'
            },
            children=[
                dbc.Col(
                    width=6,
                    style={
                        "backgroundColor": 'black'
                    },
                    children=[
                        dbc.Row(
                            style={
                                "backgroundColor": 'black'
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "Project Name ",
                                                html.Span(
                                                    '*',
                                                    style={
                                                        'color': 'red',
                                                        'padding': '3px',
                                                        'font-size': '16px',
                                                    }
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dcc.Input(
                                            className=Class_type['project_input_input'],
                                            id="project_name",
                                            style=project_input_style,
                                            type="text",
                                            size='15',
                                            placeholder="Project_Name"
                                        ),
                                    ]
                                )
                            ]
                        ),
                        html.Hr(
                            style={"backgroundColor": "gray", "size": "1px"},
                        ),
                        dbc.Row(
                            style={
                                "backgroundColor": 'black'
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "DUT ",
                                            ]
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dcc.Input(
                                            className=Class_type['project_input_input'],
                                            id="DUT",
                                            style=project_input_style,
                                            type="text",
                                            size='15',
                                            placeholder="DUT"
                                        ),
                                    ]
                                )
                            ]
                        ),
                        html.Hr(
                            style={"backgroundColor": "gray", "size": "1px"},
                        ),
                        dbc.Row(
                            style={
                                "backgroundColor": 'black'
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "DUT Qty ",
                                            ]
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dcc.Input(
                                            className=Class_type['project_input_input'],
                                            id="DUT_Qty",
                                            style=project_input_style,
                                            type="text",
                                            size='15',
                                            placeholder="DUT Qty"
                                        ),
                                    ]
                                )
                            ]
                        ),
                        html.Hr(
                            style={"backgroundColor": "gray", "size": "1px"},
                        ),
                        dbc.Row(
                            style={
                                "backgroundColor": 'black'
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "DUT IDs ",
                                            ]
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dcc.Input(
                                            className=Class_type['project_input_input'],
                                            id="DUT_IDs",
                                            style=project_input_style,
                                            type="text",
                                            size='15',
                                            placeholder="ID1, ID2, ID3, ID4"
                                        ),
                                    ]
                                )
                            ]
                        ),
                        html.Hr(
                            style={"backgroundColor": "gray", "size": "1px"},
                        ),
                        dbc.Row(
                            style={
                                "backgroundColor": 'black'
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "Start Date ",
                                                html.Span(
                                                    '*',
                                                    style={
                                                        'color': 'red',
                                                        'padding': '3px',
                                                        'font-size': '16px',
                                                    }
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black'
                                    },
                                    children=[
                                        dcc.Input(
                                            className=Class_type['project_input_input'],
                                            id="start_date",
                                            style=project_input_style,
                                            type="text",
                                            size='15',
                                            placeholder="DD/MM/YYYY"
                                        ),
                                    ]
                                )
                            ]
                        ),

                    ]
                ),
                dbc.Col(
                    width={'size': 6, 'offset': 0},
                    style={
                        "backgroundColor": 'black',
                    },
                    children=[
                        dbc.Row(
                            style={
                                "backgroundColor": 'black',
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black',
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "DUT description",
                                            ]
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        dbc.Row(
                            style={
                                "backgroundColor": 'black',
                            },
                            children=[
                                dcc.Textarea(
                                    id='DUT_description',
                                    style={
                                        "backgroundColor": 'black',
                                        'color': 'rgba(0,176,240,1)',
                                        'width': '100%', 'height': 211},
                                    value='',
                                )
                            ]
                        ),
                        html.Hr(
                            style={"backgroundColor": "gray", "size": "1px"},
                        ),

                        dbc.Row(
                            style={
                                "backgroundColor": 'black',
                            },
                            children=[
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black',
                                    },
                                    children=[
                                        html.Div(
                                            className=Class_type['project_input_head'],
                                            style=project_input_Header_style,
                                            children=[
                                                "Start time ",
                                                html.Span(
                                                    '*',
                                                    style={
                                                        'color': 'red',
                                                        'padding': '3px',
                                                        'font-size': '16px',
                                                    }
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={
                                        "backgroundColor": 'black',
                                    },
                                    children=[
                                        dcc.Input(
                                            className=Class_type['project_input_input'],
                                            id="start_time",
                                            style=project_input_style,
                                            type="text",
                                            size='10',
                                            placeholder="HH:MM/24hrs",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
            ]
        ),
        html.Hr(style={"backgroundColor": "green", "size": "1px"}, ),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Button(
                            "Write",
                            id="Project_input_write",
                            className='btn btn-outline-success btn-rounded border border-success',
                            style={
                                "Color": "black",
                                'font-size': '15px',
                                'width': '140px',
                                'height': '4vh',
                            },
                        ),
                        html.Br(),
                        html.Div(
                            id="Project_input_write_indicator",
                            style={},
                            children=[
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        dbc.Button(
                            'Load',
                            id='project-input-load',
                            n_clicks=0,
                            outline=True,
                            color="info",
                            className='btn btn-outline-warning btn-rounded border border-warning',
                            style={
                                "Color": "black",
                                'font-size': '15px',
                                'width': '140px',
                                'height': '4vh',
                            },
                        )
                    ]
                ),
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        daq.BooleanSwitch(
                            id='Project_input_lock',
                            on=False,
                            color="rgba(0,176,240,1)",
                            disabled=False,
                            label={'label': "Lock Tab",
                                   "style": {
                                       'color': 'rgba(0,176,240,1)',
                                   },
                                   },
                            labelPosition="left",
                            theme='dark',
                        ),
                    ]
                ),
            ]
        ),
    ]
)
