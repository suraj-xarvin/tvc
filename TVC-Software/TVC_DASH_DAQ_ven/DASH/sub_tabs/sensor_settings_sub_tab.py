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
    'Sensor_settings_default_style': 'rounded',
    'Sensor_settings_checklist': 'rounded',
    'Sensor_settings_inputs': 'rounded',
}

Sensor_settings_default_style = {
    "backgroundColor": '',
    "border": "3px rgba(35,131,12,1) solid",
}

Sensor_settings_checklist_style = {
    "backgroundColor": 'rgba(39,55,70,0.8)',
    "padding": "5px",
    "color": 'white',
    'font-size': '18px',
    'textAlign': 'center',
    "border": "2px rgba(15,45,91,0.6) solid",
}

sensor_label = ['P1', 'P2', 'P3', 'T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10',
                'T11', 'T12', 'T13', 'T14', 'T15', 'T16', 'T17']

enable_style = {
    "backgroundColor": 'rgba(40,180,99,0.3)',
    'color': 'rgba(0,176,240,1)',
    "font-weight": "bold",
    "font-size": "20px",
    "textAlign": "center",
    "border": "3px rgba(15,45,91,0.3) solid",
}

disable_style = {
    "background": "rgba(208,211,212,0.3)",
    "font-size": "20px",
    "font-weight": "bold",
    'color': '#B3B3B3',
    "textAlign": "center",
    "border": "2px rgba(222,13,13,0.2) solid",
}

layout = dbc.Container(
    fluid=True,
    style={"backgroundColor": "black", },
    children=[
        html.Hr(style={"color": "red", "height": '1px'}),
        dbc.Row(
            style=Sensor_settings_default_style,
            className=Class_type['Sensor_settings_default_style'],
            children=[
                dbc.Row(
                    style={"backgroundColor": "", 'marginLeft': '25px', 'marginTop': '25px'},
                    children=[
                        dbc.Col(
                            width=1,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Checklist(
                                    className=Class_type[
                                        'Sensor_settings_checklist'],
                                    id="prs_check1",
                                    style=Sensor_settings_checklist_style,
                                    options=[
                                        {
                                            'disabled': True,
                                            'label':
                                                ' ' +
                                                sensor_label[
                                                    0],
                                            'value':
                                                sensor_label[
                                                    0]}
                                    ],
                                    value=[sensor_label[
                                               0]],

                                ),
                            ]
                        ),
                        dbc.Col(
                            width=3,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Input(
                                    size='15',
                                    className=Class_type[
                                        'Sensor_settings_inputs'],
                                    id="prs_input1",
                                    style=enable_style,
                                    type="text",
                                    disabled=True,
                                    debounce=True,
                                    value='Pirani 1',
                                ),
                            ]
                        ),
                        dbc.Col(
                            width=1,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Checklist(
                                    className=Class_type[
                                        'Sensor_settings_checklist'],
                                    id="prs_check2",
                                    style=Sensor_settings_checklist_style,
                                    options=[
                                        {
                                            'disabled': True,
                                            'label':
                                                ' ' +
                                                sensor_label[
                                                    1],
                                            'value':
                                                sensor_label[
                                                    1]}
                                    ],
                                    value=[sensor_label[
                                               1]],
                                ),
                            ]
                        ),
                        dbc.Col(
                            width=3,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Input(
                                    size='15',
                                    className=Class_type[
                                        'Sensor_settings_inputs'],
                                    id="prs_input2",
                                    style=enable_style,
                                    type="text",
                                    disabled=True,
                                    debounce=True,
                                    value='Pirani 2',
                                ),
                            ]
                        ),
                        dbc.Col(
                            width=1,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Checklist(
                                    className=Class_type[
                                        'Sensor_settings_checklist'],
                                    id="prs_check3",
                                    style=Sensor_settings_checklist_style,
                                    options=[
                                        {
                                            'disabled': True,
                                            'label':
                                                ' ' +
                                                sensor_label[
                                                    2],
                                            'value':
                                                sensor_label[
                                                    2]}
                                    ],
                                    value=[sensor_label[
                                               2]],
                                ),
                            ]
                        ),
                        dbc.Col(
                            width=2,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Input(
                                    size='15',
                                    className=Class_type[
                                        'Sensor_settings_inputs'],
                                    id="prs_input3",
                                    style=enable_style,
                                    type="text",
                                    disabled=True,
                                    debounce=True,
                                    value='Penning',
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Row(
                    style={
                        "backgroundColor": "",

                        'marginTop': '15px',
                        'marginBottom': '10px',
                    },
                    children=[
                        dbc.Col(
                            width=1,
                            style={
                                "backgroundColor": 'black', 'marginLeft': '130px'},
                            children=[
                                html.Span(
                                    children=['Inlet'],
                                    style={
                                        "color": 'white',
                                        'font-size': '25px',
                                        'textAlign': 'Right',
                                    },
                                )
                            ]
                        ),
                        dbc.Col(
                            width=3,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Input(
                                    size='15',
                                    className=Class_type[
                                        'Sensor_settings_inputs'],
                                    id="inlet_select_in",
                                    style=enable_style,
                                    type="text",
                                    disabled=True,

                                ),
                            ]
                        ),
                        dbc.Col(width=2),
                        dbc.Col(
                            width=1,
                            style={
                                "backgroundColor": 'black', 'marginLeft': '12px'},
                            children=[
                                html.Span(
                                    children=['Outlet'],
                                    style={
                                        "color": 'white',
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                    },
                                )
                            ]
                        ),
                        dbc.Col(
                            width=2,
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dcc.Input(
                                    size='15',
                                    className=Class_type[
                                        'Sensor_settings_inputs'],
                                    id="outlet_select_in",
                                    style=enable_style,
                                    type="text",
                                    disabled=True,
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
                    width=6,
                    children=[
                        html.Span(
                            'I',
                            style={
                                "font-weight": "bold",
                                "color": "red",
                                'font-size': '22px',
                                'marginLeft': '50px'
                            }
                        ),
                        html.Span(
                            'O',
                            style={
                                "font-weight": "bold",
                                "color": "red",
                                'font-size': '22px',
                                'marginLeft': '23px'
                            }
                        ),
                    ]
                ),
                dbc.Col(
                    width=6,
                    children=[
                        html.Span(
                            'I',
                            style={
                                "font-weight": "bold",
                                "color": "red",
                                'font-size': '22px',
                                'marginLeft': '50px'
                            }
                        ),
                        html.Span(
                            'O',
                            style={
                                "font-weight": "bold",
                                "color": "red",
                                'font-size': '22px',
                                'marginLeft': '23px'
                            }
                        ),
                    ]
                )
            ]
        ),
        dbc.Row(
            style={"backgroundColor": "", },
            children=[
                dbc.Col(
                    style={"backgroundColor": 'black', 'marginLeft': ''},
                    width=6,
                    children=[
                        dbc.Row(
                            style={
                                "backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select1',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    width=2,
                                    style={
                                        "backgroundColor": 'black', },
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t1_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {
                                                    'disabled': False,
                                                    'label':
                                                        ' ' +
                                                        sensor_label[
                                                            3],
                                                    'value':
                                                        sensor_label[
                                                            3]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={
                                        "backgroundColor": 'black', },
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t1_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            3] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={
                                "backgroundColor": 'black', 'marginBottom': ''},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select2',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    width=2,
                                    style={
                                        "backgroundColor": '', },
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t2_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {
                                                    'disabled': False,
                                                    'label':
                                                        ' ' +
                                                        sensor_label[
                                                            4],
                                                    'value':
                                                        sensor_label[
                                                            4]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={
                                        "backgroundColor": 'black', },
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t2_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            4] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select3',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t3_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[5],
                                                 'value': sensor_label[5]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t3_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            5] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select4',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t4_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[6],
                                                 'value': sensor_label[6]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t4_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            6] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select5',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t5_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[7],
                                                 'value': sensor_label[7]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t5_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            7] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select6',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t6_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[8],
                                                 'value': sensor_label[8]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t6_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            8] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select7',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t7_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[9],
                                                 'value': sensor_label[9]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t7_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            9] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select8',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    width=2,
                                    style={"backgroundColor": 'black', },
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t8_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     10],
                                                 'value': sensor_label[10]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={"backgroundColor": 'black', },
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t8_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            10] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    style={"backgroundColor": 'black', },
                    width=6,
                    children=[
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select9',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    width=2,
                                    style={"backgroundColor": 'black', },
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t9_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     11],
                                                 'value': sensor_label[11]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={"backgroundColor": 'black', },
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t9_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            11] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select10',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    width=2,
                                    style={"backgroundColor": 'black', },
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t10_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     12],
                                                 'value': sensor_label[12]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t10_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            12] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select11',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t11_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     13],
                                                 'value': sensor_label[13]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t11_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            13] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select12',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t12_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     14],
                                                 'value': sensor_label[14]}
                                            ],
                                            value=[],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t12_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            14] + " name",
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select13',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t13_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     15],
                                                 'value': sensor_label[15]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t13_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            15] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select14',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t14_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     16],
                                                 'value': sensor_label[16]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t14_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            16] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select15',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "10px",
                                                "margin-left": "5px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t15_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     17],
                                                 'value': sensor_label[17]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t15_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            17] + " name",
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', },
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black', 'marginLeft': '',
                                           'marginTop': '10px', 'textAlign': 'Right'},
                                    width=3,
                                    children=[
                                        dcc.RadioItems(
                                            id='IO_select16',
                                            options=[
                                                {'label': '', 'value': 'I', 'disabled': True},
                                                {'label': '', 'value': 'O', 'disabled': True}
                                            ],
                                            labelStyle={"font-weight": "bold", "color": "red", 'font-size': '22px'},
                                            inputStyle={
                                                "margin-right": "8px",
                                                "margin-left": "8px",
                                                "height": "20px",
                                                "width": "20px"
                                            },
                                            
                                        ),

                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": '', },
                                    width=2,
                                    children=[
                                        dcc.Checklist(
                                            className=Class_type[
                                                'Sensor_settings_checklist'],
                                            id="t16_check",
                                            style=Sensor_settings_checklist_style,
                                            options=[
                                                {'disabled': False,
                                                 'label': ' ' + sensor_label[
                                                     18],
                                                 'value': sensor_label[18]}
                                            ],
                                            value=[],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black', },
                                    width=4,
                                    children=[
                                        dcc.Input(
                                            size='15',
                                            className=Class_type[
                                                'Sensor_settings_inputs'],
                                            id="t16_name",
                                            style=disable_style,
                                            type="text",
                                            disabled=True,
                                            debounce=True,
                                            placeholder=sensor_label[
                                                            18] + " name",
                                        ),
                                    ],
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
                            id="Sensor_settings_write",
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
                            id="Sensor_settings_write_indicator",
                            style={"backgroundColor": "black", },
                            children=[
                            ]
                        )
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        dbc.Button(
                            'Load',
                            id='sensor-settings-load',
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
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.ConfirmDialogProvider(
                            children=[dbc.Button(
                                'Clear',
                                outline=True,
                                color="info",
                                className='btn btn-outline-danger btn-rounded border border-danger',
                                style={
                                    "Color": "black",
                                    'font-size': '15px',
                                    'width': '140px',
                                    'height': '4vh',
                                },
                            )
                            ],
                            id='sensor-settings-clear',
                            message='Are you sure! want to clear the current settings'
                        ),
                        dbc.Spinner(
                            html.Div(
                                id='Sensor_settings_clear_status',
                            ),
                            color="success",
                            type="grow"
                        ),
                    ]
                ),
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        daq.BooleanSwitch(
                            id='Sensor_settings_lock',
                            on=False,
                            color="rgba(0,176,240,1)",
                            disabled=False,
                            label={
                                'label': "Lock Tab",
                                "style": {
                                    'color': 'rgba(0,176,240,1)',
                                },
                            },
                            labelPosition="bottom",
                            theme='dark',
                        ),
                    ]
                ),
            ]
        ),
    ]
)
