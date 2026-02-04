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

# -----------------------------------------------------------------------------------------------

primary_default_select_style = {
    "backgroundColor": '',
    "border": "3px rgba(35,131,12,1) solid",
}
Sensor_settings_default_style = {
    "backgroundColor": 'black',
}
Class_type = {'primary_default_select_style': 'rounded',
              'tab1_sensor_label': " rounded",
              'tab1_sensor_value': " rounded", }

sensor_label = ['P1', 'P2', 'P3', 'T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10',
                'T11', 'T12', 'T13', 'T14', 'T15', 'T16', 'T17']
sensor_label1 = ['p_1', 'p_2', 'p_3', 't_1', 't_2', 't_3', 't_4', 't_5', 't_6', 't_7', 't_8', 't_9', 't_10',
                 't_11', 't_12', 't_13', 't_14', 't_15', 't_16', 't_17']
sensor_value = ['P_1_value', 'P_2_value', 'P_3_value', 'T_1_value', 'T_2_value', 'T_3_value', 'T_4_value', 'T_5_value',
                'T_6_value', 'T_7_value', 'T_8_value', 'T_9_value', 'T_10_value', 'T_11_value', 'T_12_value',
                'T_13_value', 'T_14_value', 'T_15_value', 'T_16_value']

enable_SS_style = {
    "backgroundColor": 'rgba(40,180,99,0.3)',
    'color': 'rgba(0,176,240,1)',
    "font-weight": "bold",
    "font-size": "22px",
    "textAlign": "center",
    "border": "3px rgba(15,45,91,0.3) solid",
}

disable_SS_style = {
    "background": "rgba(208,211,212,0.3)",
    "font-size": "22px",
    "font-weight": "bold",
    'color': '#B3B3B3',
    "textAlign": "center",
    "border": "3px rgba(222,13,13,0.2) solid",
}

sensor_label_style = {
    "backgroundColor": 'rgba(39,55,70,0.8)',
    "padding": "5px",
    "color": 'white',
    'font-weight': 'bold',
    'font-size': '18px',
    'textAlign': 'center',
    "border": "2px rgba(15,45,91,0.6) solid",
}

dropdown_style = {
    "backgroundColor": 'rgba(53,160,165,0.1)',
    'font-size': '20px',
    'font-weight': 'bold',
    "textAlign": "center",
    # "border": "0.1px rgba(0,176,240,0.2) solid",
}

temperature_units = [
    {
        'label': html.Span(
            ['Celsius'],
            style={
                'color': 'rgba(0,176,240,1)',
                "textAlign": "right",
                'font-weight': 'bold',
                'font-size': 20
            }
        ),
        'value': 'd'},

    {
        'label': html.Span(
            ['Kelvin'],
            style={
                'color': 'rgba(0,176,240,1)',
                "textAlign": "center",
                'font-weight': 'bold',
                'font-size': 20
            }
        ),
        'value': 'k'}
]

pressure_units = [
    {
        'label': html.Span(
            ['mbar'],
            style={
                'color': 'rgba(0,176,240,1)',
                'font-size': 20,
                "textAlign": "center",
                'font-weight': 'bold',
            }
        ),
        'value': 'mbar'},
    {
        'label': html.Span(
            ['Torr'],
            style={
                'color': 'rgba(0,176,240,1)',
                'font-size': 20,
                "textAlign": "center",
                'font-weight': 'bold',
            }
        ),
        'value': 'torr'}
]

layout = dbc.Container(
    fluid=True,
    style={"backgroundColor": "", },
    children=[
        html.Hr(style={"color": "red", "height": '1px'}),
        dbc.Row(
            style=primary_default_select_style,
            className=Class_type[
                'primary_default_select_style'],
            children=[
                dbc.Row(
                    style={"backgroundColor": "", 'marginLeft': '0px', 'marginTop': '15px'},
                    children=[
                        dbc.Col(
                            style={
                                "backgroundColor": ''},
                            children=[
                                html.Div(
                                    className=Class_type[
                                        'tab1_sensor_label'],
                                    children=[
                                        html.Span('P1 : ', style={'marginRight': '10px'}),
                                        'Pirani 1'
                                    ],
                                    style=sensor_label_style,
                                ),
                            ]
                        ),
                        dbc.Col(
                            style={
                                "backgroundColor": ''},
                            children=[
                                html.Div(

                                    style=enable_SS_style,
                                    className=Class_type[
                                        'tab1_sensor_value'],
                                    children=[
                                        html.Span(
                                            '0',
                                            style={'marginLeft': '10px', 'font-size': '18px'}, id=sensor_value[0],),
                                        html.Span(
                                            'mbar',
                                            style={'marginLeft': '10px', 'font-size': '18px'}, id='p1_sensor_unit')
                                    ],
                                ),
                            ]
                        ),
                        dbc.Col(
                            style={
                                "backgroundColor": ''},
                            children=[
                                html.Div(
                                    className=Class_type[
                                        'tab1_sensor_label'],
                                    children=[
                                        html.Span('P2 : ', style={'marginRight': '10px'}),
                                        'Pirani 2'],
                                    style=sensor_label_style,
                                ),
                            ]
                        ),
                        dbc.Col(
                            style={
                                "backgroundColor": ''},
                            children=[
                                html.Div(

                                    style=enable_SS_style,
                                    className=Class_type[
                                        'tab1_sensor_value'],
                                    children=[
                                        html.Span(
                                            '0',
                                            style={'marginLeft': '10px', 'font-size': '18px'}, id=sensor_value[1], ),
                                        html.Span(
                                            'mbar',
                                            style={'marginLeft': '10px', 'font-size': '18px'}, id='p2_sensor_unit')
                                    ],
                                ),
                            ]
                        ),
                        dbc.Col(
                            style={
                                "backgroundColor": 'black'},
                            children=[
                                html.Div(
                                    className=Class_type[
                                        'tab1_sensor_label'],
                                    children=[
                                        html.Span('P3 : ', style={'marginRight': '10px'}),
                                        'Penning'],
                                    style=sensor_label_style,
                                ),
                            ]
                        ),
                        dbc.Col(
                            style={
                                "backgroundColor": ''},
                            children=[
                                html.Div(
                                    style=enable_SS_style,
                                    className=Class_type[
                                        'tab1_sensor_value'],
                                    children=[
                                        html.Span(
                                            '0',
                                            style={'marginLeft': '10px', 'font-size': '18px'}, id=sensor_value[2], ),
                                        html.Span(
                                            'mbar',
                                            style={'marginLeft': '10px', 'font-size': '18px'}, id='p3_sensor_unit')
                                    ],
                                ),

                            ]
                        ),
                    ]
                ),
                dbc.Row(
                    style={"backgroundColor": "", 'marginLeft': '0px', 'marginTop': '15px', 'marginBottom': '10px'},
                    children=[
                        dbc.Col(
                            width=2,
                            style={
                                "backgroundColor": '', 'textAlign': 'center', 'marginLeft': ''},
                            children=[
                                html.Div(
                                    className=Class_type[
                                        'tab1_sensor_label'],
                                    children=['Inlet'],
                                    style={
                                        "backgroundColor": 'rgba(39,55,70,1)',
                                        "border": "2px rgba(15,45,91,0.6) solid",
                                        "color": 'rgba(247,10,10,1)',
                                        'font-size': '25px',
                                        'font-weight': 'bold',
                                        'marginLeft': ''
                                    },
                                )
                            ]
                        ),
                        dbc.Col(
                            width=2,
                            style={
                                "backgroundColor": '', },
                            children=[
                                html.Div(
                                    className=Class_type['tab1_sensor_value'],
                                    style=enable_SS_style,
                                    children=[
                                        html.Span(
                                            '0',
                                            style={'marginLeft': '10px', 'font-size': '25px'}, id="inlet_select_out", ),
                                        html.Span(
                                            '°C',
                                            style={'marginLeft': '10px', 'font-size': '25px'}, id='inlet_sensor_unit')
                                    ]
                                ),
                            ]
                        ),
                        dbc.Col(
                            width=2,
                            style={
                                "backgroundColor": '', 'marginLeft': ''},
                            children=[
                                html.Div(
                                    className=Class_type['tab1_sensor_value'],
                                    children=['Outlet'],
                                    style={
                                        "backgroundColor": 'rgba(39,55,70,1)',
                                        "border": "2px rgba(15,45,91,0.6) solid",
                                        "color": 'rgba(180,71,5,1)',
                                        'font-size': '25px',
                                        'textAlign': 'center',
                                        'font-weight': 'bold',
                                        'marginLeft': ''
                                    },
                                )
                            ]
                        ),
                        dbc.Col(
                            width=2,
                            style={
                                "backgroundColor": '', },
                            children=[
                                html.Div(
                                    className=Class_type[
                                        'tab1_sensor_value'],

                                    style=enable_SS_style,
                                    children=[
                                        html.Span(
                                            '0',
                                            style={'marginLeft': '10px', 'font-size': '25px'}, id="outlet_select_out", )
                                        ,
                                        html.Span(
                                            '°C',
                                            style={'marginLeft': '10px', 'font-size': '25px'}, id='outlet_sensor_unit')
                                    ]
                                ),
                            ]
                        ),
                        dbc.Col(
                            style={'marginLeft': ''},
                            width=2,
                            children=[
                                dcc.Dropdown(
                                    disabled=False,
                                    clearable=False,
                                    id='temperature_unit',
                                    style=dropdown_style,
                                    options=temperature_units,
                                    placeholder='Temperature Unit',
                                    value='d'
                                )
                            ]
                        ),
                        dbc.Col(
                            style={},
                            width=2,
                            children=[
                                dcc.Dropdown(
                                    disabled=False,
                                    clearable=False,
                                    id='pressure_unit',
                                    style=dropdown_style,
                                    options=pressure_units,
                                    placeholder='Pressure Unit',
                                    value='mbar',
                                )
                            ]
                        ),
                    ]
                ),
            ]
        ),

        dbc.Row(
            style={"backgroundColor": "", "top": "10px"},
            children=[
                dbc.Col(
                    style={"backgroundColor": 'black'},
                    width={'width': 4, 'offset': 1},
                    children=[
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    width=5,
                                    style={
                                        "backgroundColor": 'black'},
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[3])
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'center'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T1', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={
                                        "backgroundColor": 'black'},
                                    children=[
                                        html.Div(
                                            id='t1_back',
                                            style=disable_SS_style,
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[3]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t1_sensor_unit')
                                            ],
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black', 'marginBottom': ''},
                            children=[
                                dbc.Col(
                                    width=5,
                                    style={
                                        "backgroundColor": 'black'},
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[4], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'text-align': 'left', "backgroundColor": ''},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T2', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ]
                                ),
                                dbc.Col(
                                    width=4,
                                    style={
                                        "backgroundColor": 'black'},
                                    children=[
                                        html.Div(
                                            id='t2_back',
                                            style=disable_SS_style,
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[4]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t2_sensor_unit')
                                            ],
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[5], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T3', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t3_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[5]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t3_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[6], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T4', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t4_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[6]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t4_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[7], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T5', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t5_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[7]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t5_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[8], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T6', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t6_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[8]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t6_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[9], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T7', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t7_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[9]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t7_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[10], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T8', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t8_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[10]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t8_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    style={"backgroundColor": 'black'},
                    width={'width': 4, 'offset': 0},
                    children=[
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[11], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T9', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t9_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[11]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t9_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[12], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T10', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t10_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[12]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t10_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[13], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T11', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),
                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t11_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[13]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t11_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[14], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T12', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t12_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[14]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t12_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[15], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T13', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),

                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t13_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[15]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t13_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[16], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T14', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),
                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t14_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[16]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t14_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[17], )
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T15', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),
                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": 'black'},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t15_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[17]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t15_sensor_unit')
                                            ],
                                        ),
                                    ],
                                ),
                            ]
                        ),
                        html.Br(),
                        dbc.Row(
                            style={"backgroundColor": 'black'},
                            children=[
                                dbc.Col(
                                    style={"backgroundColor": ''},
                                    width=5,
                                    children=[
                                        html.Div(
                                            children=[
                                                dbc.Row(
                                                    children=[
                                                        dbc.Col(
                                                            width=8,
                                                            style={"backgroundColor": '', 'textAlign': 'center'},
                                                            children=[
                                                                html.Span(id=sensor_label[18])
                                                            ]
                                                        ),
                                                        dbc.Col(
                                                            style={'textAlign': 'right'},
                                                            width=4,
                                                            children=[
                                                                html.Span(':', style={'marginLeft': ''}),
                                                                html.Span('T16', style={'marginLeft': '5px'}),

                                                            ]
                                                        ),

                                                    ]
                                                ),
                                            ],
                                            style=sensor_label_style,
                                            className=Class_type[
                                                'tab1_sensor_label'],
                                        ),
                                    ],
                                ),
                                dbc.Col(
                                    style={"backgroundColor": ''},
                                    width=4,
                                    children=[
                                        html.Div(
                                            style=disable_SS_style,
                                            id='t16_back',
                                            className=Class_type[
                                                'tab1_sensor_value'],
                                            children=[
                                                html.Span('0', style={'marginLeft': '10px'}, id=sensor_value[18]),
                                                html.Span('nan', style={'marginLeft': '10px'}, id='t16_sensor_unit')
                                            ],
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
                            id="Primary_write",
                            className='btn btn-outline-success btn-rounded border border-success',
                            style={
                                "Color": "black",
                                'font-size': '15px',
                                'width': '140px',
                                'height': '4vh',
                            },
                            n_clicks=0,
                        ),
                        html.Div(
                            id="Primary_write_indicator",
                            style={},
                            children=[]
                        ),
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        dbc.Button(
                            'Load',
                            id='primary-load',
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
                            disabled=False,
                        )
                    ]
                ),
            ]
        ),
    ]
)
