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
    'test_plan_head': "rounded",
    'test_plan_input': 'rounded',
}

Test_plan_Header_style = {
    "backgroundColor": "black",
    'font-size': "",
    "textAlign": "",
    'font-weight': "bold",
    'color': "white",
    "padding": '',
}

Test_plan_style = {
    "backgroundColor": "rgba(0,0,0,0)",
    "padding": "4px",
    "color": "rgba(0,176,240,1)",
    'font-size': '',
    'textAlign': 'center',
}

layout = dbc.Container(
    fluid=True,
    style={"backgroundColor": "black", },
    children=[
        html.Hr(style={"color": "red", "height": '1px'}),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            className=Class_type['test_plan_head'],
                            style=Test_plan_Header_style,
                            children=[
                                "Maximum Temperature",
                                html.Span(
                                    '*',
                                    style={
                                        'color': 'red',
                                        'padding': '3px',
                                    }
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='10',
                            className=Class_type['test_plan_input'],
                            id="Maximum_Temp",
                            style=Test_plan_style,
                            type="text",
                            placeholder='Max_Temp',
                        ),
                        html.Span(
                            "°C",
                            style={
                                "backgroundColor": "rgba(0,0,0,0)",
                                "padding": "4px",
                                "color": "white",
                                'font-size': '',
                                'textAlign': 'center',
                                'marginRight': '10px',
                                'marginLeft': '10px',
                            },
                        ),
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            className=Class_type['test_plan_head'],
                            style=Test_plan_Header_style,
                            children=[
                                "Minimum Temperature",
                                html.Span(
                                    '*',
                                    style={
                                        'color': 'red',
                                        'padding': '3px',
                                    }
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='10',
                            className=Class_type['test_plan_input'],
                            id="Minimum_Temp",
                            style=Test_plan_style,
                            type="text",
                            placeholder='Mini_Temp',
                        ),
                        html.Span(
                            "°C",
                            style={
                                "backgroundColor": "rgba(0,0,0,0)",
                                "padding": "4px",
                                "color": "white",
                                'font-size': '',
                                'textAlign': 'center',
                                'marginRight': '10px',
                                'marginLeft': '10px',
                            },
                        ),
                    ]
                ),
            ]
        ),
        html.Hr(style={"color": "gray", "height": '1px'}),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            className=Class_type['test_plan_head'],
                            style=Test_plan_Header_style,
                            children=[
                                "Number of Dwells",
                                html.Span(
                                    '*',
                                    style={
                                        'color': 'red',
                                        'padding': '3px',
                                    }
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=4,
                    style={"backgroundColor": "black", },
                    children=[
                        dbc.Row(
                            children=[
                                dbc.Col(
                                    dcc.Input(
                                        size='8',
                                        className=Class_type['test_plan_input'],
                                        id="No_of_dwells",
                                        style=Test_plan_style,
                                        type="text",
                                        debounce=True,
                                        disabled=False,
                                        placeholder='No_dwells',
                                    ),
                                ),
                                dbc.Col(
                                    children=[
                                        html.Button(
                                            "Apply",
                                            id="dwell_write",
                                            className='btn btn-outline-success btn-rounded border border-white',
                                            style={
                                                "Color": "black",
                                                'font-size': '15px',
                                                'width': '100px',
                                                'height': '4vh',
                                                'line-height': '0.3vh',
                                            },
                                            n_clicks=0,
                                        ),
                                    ]
                                ),
                            ]
                        )
                    ]
                ),
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            children=["Number of cycles"],
                            style=Test_plan_Header_style,
                        ),
                    ]
                ),
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='10',
                            className=Class_type['test_plan_input'],
                            id="No_cycles",
                            style=Test_plan_style,
                            type="text",
                            placeholder='No_cycles',
                        ),
                    ]
                ),
            ]
        ),
        html.Hr(style={"color": "gray", "height": '1px'}),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            className=Class_type['test_plan_head'],
                            style=Test_plan_Header_style,
                            children=[
                                "Sequential dwell durations  | minutes",
                                html.Span(
                                    '*',
                                    style={
                                        'color': 'red',
                                        'padding': '3px',
                                    }
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4',
                            className=Class_type['test_plan_input'],
                            id="seq_durn_1",
                            style=Test_plan_style,
                            disabled=True,
                            type="text",
                            placeholder='1',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4',
                            className=Class_type['test_plan_input'],
                            id="seq_durn_2",
                            disabled=True,
                            style=Test_plan_style,
                            type="text",
                            placeholder='2',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4',
                            className=Class_type['test_plan_input'],
                            id="seq_durn_3",
                            disabled=True,
                            style=Test_plan_style,
                            type="text",
                            placeholder='3',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4',
                            className=Class_type['test_plan_input'],
                            id="seq_durn_4",
                            disabled=True,
                            style=Test_plan_style,
                            type="text",
                            placeholder='4',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_5",
                            style=Test_plan_style,
                            type="text",
                            placeholder='5',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_6",
                            style=Test_plan_style,
                            type="text",
                            placeholder='6',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_7",
                            style=Test_plan_style,
                            type="text",
                            placeholder='7',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_8",
                            style=Test_plan_style,
                            type="text",
                            placeholder='8',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_9",
                            style=Test_plan_style,
                            type="text",
                            placeholder='9',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_10",
                            style=Test_plan_style,
                            type="text",
                            placeholder='10',
                        ),
                    ]
                ),
            ]
        ),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            className=Class_type['test_plan_head'],
                            style=Test_plan_Header_style,
                            children=[
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_11",
                            style=Test_plan_style,
                            type="text",
                            placeholder='11',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_12",
                            style=Test_plan_style,
                            type="text",
                            placeholder='12',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_13",
                            style=Test_plan_style,
                            type="text",
                            placeholder='13',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_14",
                            style=Test_plan_style,
                            type="text",
                            placeholder='14',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_15",
                            style=Test_plan_style,
                            type="text",
                            placeholder='15',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_16",
                            style=Test_plan_style,
                            type="text",
                            placeholder='16',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_17",
                            style=Test_plan_style,
                            type="text",
                            placeholder='17',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_18",
                            style=Test_plan_style,
                            type="text",
                            placeholder='18',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_19",
                            style=Test_plan_style,
                            type="text",
                            placeholder='19',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_20",
                            style=Test_plan_style,
                            type="text",
                            placeholder='20',
                        ),
                    ]
                ),
            ]
        ),
        dbc.Row(
            style={"backgroundColor": "black", 'marginTop': '10px'},
            children=[
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_21",
                            style=Test_plan_style,
                            type="text",
                            placeholder='21',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_22",
                            style=Test_plan_style,
                            type="text",
                            placeholder='22',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_23",
                            style=Test_plan_style,
                            type="text",
                            placeholder='23',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_24",
                            style=Test_plan_style,
                            type="text",
                            placeholder='24',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_25",
                            style=Test_plan_style,
                            type="text",
                            placeholder='25',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_26",
                            style=Test_plan_style,
                            type="text",
                            placeholder='26',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_27",
                            style=Test_plan_style,
                            type="text",
                            placeholder='27',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_28",
                            style=Test_plan_style,
                            type="text",
                            placeholder='28',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_29",
                            style=Test_plan_style,
                            type="text",
                            placeholder='29',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_durn_30",
                            style=Test_plan_style,
                            type="text",
                            placeholder='30',
                        ),
                    ]
                ),
            ]
        ),
        html.Hr(style={"color": "gray", "height": '1px'}),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            className=Class_type['test_plan_head'],
                            style=Test_plan_Header_style,
                            children=[
                                "Corresponding dwell Temp",
                                html.Span(
                                    '*',
                                    style={
                                        'color': 'red',
                                        'padding': '3px',
                                    }
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_1",
                            style=Test_plan_style,
                            type="text",
                            placeholder='1',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_2",
                            style=Test_plan_style,
                            type="text",
                            placeholder='2',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_3",
                            style=Test_plan_style,
                            type="text",
                            placeholder='3',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_4",
                            style=Test_plan_style,
                            type="text",
                            placeholder='4',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_5",
                            style=Test_plan_style,
                            type="text",
                            placeholder='5',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_6",
                            style=Test_plan_style,
                            type="text",
                            placeholder='6',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_7",
                            style=Test_plan_style,
                            type="text",
                            placeholder='7',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_8",
                            style=Test_plan_style,
                            type="text",
                            placeholder='8',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_9",
                            style=Test_plan_style,
                            type="text",
                            placeholder='9',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_10",
                            style=Test_plan_style,
                            type="text",
                            placeholder='10',
                        ),
                    ]
                ),
            ]
        ),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_11",
                            style=Test_plan_style,
                            type="text",
                            placeholder='11',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_12",
                            style=Test_plan_style,
                            type="text",
                            placeholder='12',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_13",
                            style=Test_plan_style,
                            type="text",
                            placeholder='13',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_14",
                            style=Test_plan_style,
                            type="text",
                            placeholder='14',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_15",
                            style=Test_plan_style,
                            type="text",
                            placeholder='15',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_16",
                            style=Test_plan_style,
                            type="text",
                            placeholder='16',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_17",
                            style=Test_plan_style,
                            type="text",
                            placeholder='17',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_18",
                            style=Test_plan_style,
                            type="text",
                            placeholder='18',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_19",
                            style=Test_plan_style,
                            type="text",
                            placeholder='19',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_20",
                            style=Test_plan_style,
                            type="text",
                            placeholder='20',
                        ),
                    ]
                ),
            ]
        ),
        dbc.Row(
            style={"backgroundColor": "black", 'marginTop': '10px'},
            children=[
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_21",
                            style=Test_plan_style,
                            type="text",
                            placeholder='21',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_22",
                            style=Test_plan_style,
                            type="text",
                            placeholder='22',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_23",
                            style=Test_plan_style,
                            type="text",
                            placeholder='23',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_24",
                            style=Test_plan_style,
                            type="text",
                            placeholder='24',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_25",
                            style=Test_plan_style,
                            type="text",
                            placeholder='25',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_26",
                            style=Test_plan_style,
                            type="text",
                            placeholder='26',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_27",
                            style=Test_plan_style,
                            type="text",
                            placeholder='27',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_28",
                            style=Test_plan_style,
                            type="text",
                            placeholder='28',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_29",
                            style=Test_plan_style,
                            type="text",
                            placeholder='29',
                        ),
                    ]
                ),
                dbc.Col(
                    width=1,
                    style={"backgroundColor": "black", },
                    children=[
                        dcc.Input(
                            size='4', disabled=True,
                            className=Class_type['test_plan_input'],
                            id="seq_Temp_30",
                            style=Test_plan_style,
                            type="text",
                            placeholder='30',
                        ),
                    ]
                ),
            ]
        ),
        html.Hr(style={"backgroundColor": "gray", "size": "1px"}, ),
        dbc.Row(
            style={"backgroundColor": "black", },
            children=[
                dbc.Col(
                    width=6,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            children=[
                                html.Span(
                                    "Target transition rate",
                                    style=Test_plan_Header_style,
                                ),
                                html.Span(
                                    '*',
                                    style={
                                        'color': 'red',
                                        'padding': '3px',
                                    }
                                ),
                                html.Span(
                                    dcc.Input(
                                        size='10',
                                        className=Class_type['test_plan_input'],
                                        id="Target_transition_rate",
                                        style={
                                            "backgroundColor": "rgba(0,0,0,0)",
                                            "padding": "4px",
                                            "color": "rgba(0,176,240,1)",
                                            'font-size': '',
                                            'textAlign': 'center',
                                            'marginRight': '10px',
                                            'marginLeft': '10px',
                                        },
                                        type="text",
                                        placeholder='Transition_rate',
                                    ),
                                ),
                                html.Span(
                                    "°C/min",
                                    style=Test_plan_Header_style,
                                ),
                            ]
                        ),
                    ]
                ),
                dbc.Col(
                    width=6,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            children=[
                                html.Span(
                                    "Target vacuum pressure",
                                    style=Test_plan_Header_style,
                                ),
                                html.Span(
                                    dcc.Input(
                                        size='10',
                                        className=Class_type['test_plan_input'],
                                        id="Target_vacuum_pressure",
                                        style={
                                            "backgroundColor": "rgba(0,0,0,0)",
                                            "padding": "4px",
                                            "color": "rgba(0,176,240,1)",
                                            'font-size': '',
                                            'textAlign': 'center',
                                            'marginRight': '10px',
                                            'marginLeft': '10px',
                                        },
                                        type="text",
                                        placeholder='vacuum_prs',
                                    ),
                                ),
                                html.Span(
                                    "Torr",
                                    style=Test_plan_Header_style,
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
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Button(
                            "Write",
                            id="Test_plan_write",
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
                            id="Test_plan_write_indicator",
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
                            id='Test-plan-load',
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
                        html.Div(
                            [
                                html.Button(
                                    "Clear",
                                    id="test_plan_clear",
                                    className='btn btn-outline-danger btn-rounded',
                                    style={
                                        "Color": "black",
                                        'font-size': '15px',
                                        'width': '160px',
                                        'height': '4vh',
                                    },
                                    n_clicks=0,
                                ),
                                html.Div(
                                    id="test_plan_clear_indicator",
                                    style={},
                                    children=[]
                                ),
                            ]
                        )
                    ]
                ),
                dbc.Col(
                    width=3,
                    style={"backgroundColor": "black", },
                    children=[
                        html.Div(
                            [
                                html.Button(
                                    'Generate Test plan',
                                    id="open-button",
                                    className='btn btn-outline-info btn-rounded',
                                    style={
                                        "Color": "black",
                                        'font-size': '15px',
                                        'width': '160px',
                                        'height': '4vh',
                                    },
                                    n_clicks=0,
                                ),
                                html.Div(
                                    id="open-button_indicator",
                                    style={},
                                    children=[]
                                ),
                            ]
                        )
                    ]
                ),
                dbc.Col(
                    width=2,
                    style={"backgroundColor": "black", },
                    children=[
                        daq.BooleanSwitch(
                            id='Test_plan_lock',
                            on=False,
                            color="rgba(0,176,240,1)",
                            disabled=False,
                            label={'label': "Lock Tab",
                                   "style": {
                                       'color': 'rgba(0,176,240,1)',
                                   },
                                   },
                            labelPosition="right",
                            theme='dark',
                        ),
                    ]
                ),
            ]
        ),
    ]
)
