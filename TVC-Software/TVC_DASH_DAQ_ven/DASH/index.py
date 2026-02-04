#! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
import os
import datetime as dt
import time

import socket
import psycopg2
from sqlalchemy import create_engine
import pandas as pd
import numpy as np

from base64 import standard_b64decode, b64decode, b64encode
from configparser import ConfigParser
from flask import Flask
from PIL import Image
import dash_bootstrap_components as dbc

import plotly.graph_objects as go
from dash import dcc, html, Dash, ctx
from dash.dependencies import Input, Output, State
from dash.exceptions import PreventUpdate
from plotly.subplots import make_subplots
import io
import re
import pdfkit

from APP.App import app
import TABS

# path for png files
file_path = os.path.join(os.path.dirname(__file__), 'images/')

# Configuration file reading
path = "dash_plotly.ini"
config = ConfigParser()
config.read(path)

LAN_send = dict()
LAN_recv = dict()

LAN_send['conn'] = False
LAN_recv['conn_feed'] = None

# dossier for Dash block controls
DASH = dict()

DASH['Main_lock'] = False
DASH['start'] = False
DASH['lan_conn'] = dict(
    lan_address=None,
    con=None,
    host='10.10.5.59',
    port=2844,
)
DASH['stop'] = True
DASH['timer'] = True
DASH['sensors_selected'] = []
DASH['DB_engine'] = None
DASH['DB_conn'] = None
DASH['db_interval'] = 3
DASH['rpi_display_scroll'] = ['' for _ in range(0, 5)]
DASH['rpi_display_new_entry'] = False
DASH['socket_live'] = False
DASH['database'] = dict(
    DB_NAME="TVC_logs",
    DB_USER="postgres",
    DB_PASS="admin123",
    DB_HOST="10.10.5.59",
    DB_PORT="5432",
)
# Create a sql engine
URL = '{0}ql+psycopg2://{1}:{2}@{3}:{4}/{5}'.format(DASH['database']['DB_USER'], DASH['database']['DB_USER'],
                                                    DASH['database']['DB_PASS'], DASH['database']['DB_HOST'],
                                                    DASH['database']['DB_PORT'], DASH['database']['DB_NAME'])

DASH['database_conn'] = dict(
    con=False,
    engine=None,
    db_conn=None,
)
DASH['chiller_button'] = False
DASH['database_display'] = ''
DASH['rpi_display'] = []
DASH['database_conn_Rpi'] = False
DASH['database_conn']["engine"] = create_engine(url=URL)

sensor_unit_ids = ['Sensor_Unit_ID_{}'.format(i) for i in range(1, 16)]
sensor_label = ['P1', 'P2', 'P3', 'T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10', 'T11',
                'T12', 'T13', 'T14', 'T15', 'T16', 'T17']
sensor_label1 = ['p_1', 'p_2', 'p_3', 't_1', 't_2', 't_3', 't_4', 't_5', 't_6', 't_7', 't_8', 't_9', 't_10', 't_11',
                 't_12', 't_13', 't_14', 't_15', 't_16', 't_17']
sensor_value = ['P_1_value', 'P_2_value', 'P_3_value', 'T_1_value', 'T_2_value', 'T_3_value', 'T_4_value', 'T_5_value',
                'T_6_value', 'T_7_value', 'T_8_value', 'T_9_value', 'T_10_value', 'T_11_value', 'T_12_value',
                'T_13_value', 'T_14_value', 'T_15_value', 'T_16_value']

graph_data = []
graph_trace_index = []
chiller_graph_data = []
chiller_graph_trace_index = []
globals_dict_eval = {'O': 'O', 'I': 'I'}
current_sensor_data_buff = [0 for _ in range(0, 21)]
disable_SS_style = {
    "background": "rgba(208,211,212,0.3)",
    "font-size": "20px",
    "font-weight": "bold",
    'color': '#B3B3B3',
    "textAlign": "center",
    "border": "2px rgba(222,13,13,0.2) solid",
}

enable_SS_style = {
    "backgroundColor": 'rgba(40,180,99,0.3)',
    'color': 'rgba(0,176,240,1)',
    "font-weight": "bold",
    "font-size": "20px",
    "textAlign": "center",
    "border": "3px rgba(15,45,91,0.3) solid",
}

disable_style = {
    "background": "rgba(208,211,212,0.3)",
    "font-size": "25px",
    "font-weight": "bold",
    'color': '#B3B3B3',
    "textAlign": "center",
    "border": "3px rgba(222,13,13,0.2) solid",
}

enable_style = {
    "backgroundColor": 'rgba(40,180,99,0.3)',
    'color': 'rgba(0,176,240,1)',
    "font-weight": "bold",
    "font-size": "25px",
    "textAlign": "center",
    "border": "3px rgba(15,45,91,0.3) solid",
}

style = dict(
    enable_style=enable_style,
    disable_style=disable_style,
)

style_ss = dict(
    enable_style=enable_SS_style,
    disable_style=disable_SS_style,
)

sensor_type = ['Pressure', 'Temperature']

app.layout = dbc.Container(
    style={"backgroundColor": "black", 'height': '100vh'},
    fluid=True,
    children=[
        html.Br(style={"backgroundColor": '', }),
        dbc.Row(
            style={"backgroundColor": 'black',
                   'align-text': 'center'},
            justify='center',
            children=[
            ]
        ),
        dcc.Interval(
            id="screen_refresh",
            interval=1 * 700,
            n_intervals=0,
            disabled=False,
        ),
        html.Div(
            children=TABS.layout,
            id='main_page',
        ),
        dcc.Loading(
            id='loading',
            type='circle',
            children=[
                html.Div(id='pop-up-container'),
            ]
        ),
        dcc.Loading(
            id='loading1',
            type='circle',
            children=[
                html.Div(id='pop-up-container_project_input')
            ]
        ),

    ]
)


# primary callback Main load button
# call back initial for read the data from config file to every instance created

@app.callback([Output('project-input-load', 'n_clicks'), Output('Test-plan-load', 'n_clicks'),
               Output('sensor-settings-load', 'n_clicks'), Output('primary-load', 'n_clicks'),
               Output('main-load-indicator', 'children')],
              [Input('main-load', 'n_clicks')]
              )
def main_load(n):
    if n is None:
        raise PreventUpdate
    if 'main-load' == ctx.triggered_id:
        if DASH['Main_lock'] is True:
            return 1, 1, 1, 1, ['Success']
        else:
            return 1, 1, 1, 1, ['Success']


@app.callback([Output('End_Date', 'children'), Output('End_Time', 'children')],
              [Input('Test-plan-load', 'n_clicks')], prevent_initial_call=True)
def end_date(lock):
    if lock is None:
        raise PreventUpdate
    if 'Test-plan-load' == ctx.triggered_id:
        date = config.get('Tvac_cycling_program', 'time_points_target_plot').split(',')
        if len(date) > 1:
            config.set('Tvac_Main', 'expected_end_time', date[-1].split(' ')[2][:5])
            config.set('Tvac_Main', 'expected_end_date', '/'.join(date[-1].split(' ')[1][2:].split('-')[::-1]))
            with open(path, 'w') as config_file:
                config.write(config_file)
            return ['/'.join(date[-1].split(' ')[1][2:].split('-')[::-1]), date[-1].split(' ')[2][:5]]
        else:
            raise PreventUpdate


# call back for main lock button
@app.callback([Output('Test_plan_lock', 'disabled'), Output('Project_input_lock', 'disabled'),
               Output('Sensor_settings_lock', 'disabled'), Output('Test_plan_lock', 'on'),
               Output('Project_input_lock', 'on'), Output('Sensor_settings_lock', 'on'),
               Output('start', 'disabled'), Output('stop_button', 'disabled'),
               Output('Lock_indicator', 'children')], [Input('Lock', 'on')])
def update(lock):
    time.sleep(0.5)
    if lock is True:
        DASH['Main_lock'] = True
        config.set('Tvac_buttons_state', 'main_lock', 'True')
        with open(path, 'w') as config_file:
            config.write(config_file)
        return True, True, True, True, True, True, False, False, \
            [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                      children=['success'])]
    else:
        DASH['Main_lock'] = True
        config.set('Tvac_buttons_state', 'main_lock', 'False')
        with open(path, 'w') as config_file:
            config.write(config_file)
        return False, False, False, False, False, False, True, True, \
            [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", }, children=[])]


# _________________________________________________________________________________________________________


# Call back for LAN connection binding with rpi4 and wait for feedback from rpi4
@app.callback([Output('Lan_conn', 'className'), Output('Lan_conn', 'children'),
               Output('RPI-connect-status', 'children'), Output('load-settings', 'disabled'),
               Output('chiller_run', 'disabled'), Output('database_conn_RPI', 'disabled'),
               Output('chiller_check', 'disabled'), Output('chiller_load_settings', 'disabled'),
               Output('chiller_write_settings', 'disabled')],
              [Input('Lan_conn', 'n_clicks')])
def DAQ_connection(click):
    if click is None:
        raise PreventUpdate
    else:
        if "Lan_conn" == ctx.triggered_id:
            if LAN_send['conn'] is True:
                DASH['lan_conn']['con'].send(str(dict(connection=False)).encode())
                LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(512).decode())
                DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
                DASH['socket_live'] = True
                if LAN_recv['conn_feed']['feed'] == "Disconnected":
                    LAN_send['conn'] = False
                    DASH['lan_conn']['con'].close()
                    return 'btn btn-outline-success btn-rounded', \
                        html.Span(
                            style={'font-size': '15px', 'width': '150px', 'font-weight': 'bold', 'height': '5vh', },
                            children=['Connect',
                                      html.Img(src=Image.open(file_path + 'connect.png'),
                                               style={'height': '80%', 'width': '40%'}
                                               )
                                      ]
                        ), html.Img(src=Image.open(file_path + 'offline.png')), True, True, True, True, True, True
                else:
                    raise PreventUpdate

            else:
                DASH['lan_conn']['con'] = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                DASH['lan_conn']['con'].connect((DASH['lan_conn']['host'], DASH['lan_conn']['port']))
                DASH['lan_conn']['con'].send(str(dict(connection=True)).encode())
                LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(512).decode())
                DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
                DASH['socket_live'] = True
                if LAN_recv['conn_feed']['feed'] == 'connected':
                    LAN_send['conn'] = True
                    return ['btn btn-outline-danger btn-rounded',
                            html.Span(
                                style={'font-size': '15px', 'width': '150px', 'font-weight': 'bold',
                                       'height': '5vh', },
                                children=['Disconnect', html.Img(src=Image.open(file_path + 'disconnect.png'),
                                                                 style={'height': '80%', 'width': '40%'})]),
                            html.Img(src=Image.open(file_path + 'online.png')), False, False, False, False, False,
                            False
                            ]
                else:
                    raise PreventUpdate


# Call back for loading the sensor settings to rpi4 wait for feedback from rpi4
@app.callback([Output('hidden-raspberrypi-display', 'style')],
              [Input('load-settings', 'n_clicks')])
def DAQ_load_settings(n):
    if n is None:
        raise PreventUpdate
    if "load-settings" == ctx.triggered_id:
        DASH['lan_conn']['con'].send(
            str(
                dict(
                    daq_settings=config.get('Tvac_Sensor_Selected', 'selected').split(','),
                    daq_db_name=config.get('Tvac_created_database_tables', 'tvac_sensor_database_table'),
                    chiller_db_name=config.get('Tvac_created_database_tables', 'chiller_temp_database_table'),
                    dwell_data=[int(config.get('Tvac_cycling_program', 'seq_durn_' + str(i))) for i in
                                range(1, 1 + int(config.get('Tvac_cycling_program', 'number_of_dwells')))],
                    profile_temp_data=[int(config.get('Tvac_cycling_program', 'seq_temp_' + str(i))) for i in
                                       range(1, 1 + int(config.get('Tvac_cycling_program', 'number_of_dwells')))],
                    ramp_rate=config.get('Tvac_cycling_program', 'ramp_rate')
                )
            ).encode()
        )
        LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(512).decode())
        DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
        DASH['socket_live'] = True
        raise PreventUpdate


# _________________________________________________________________________________________________________

@app.callback([Output('db_host_display', 'children'), Output('RPI-connection-display', 'children')],
              [Input('screen_refresh', 'n_intervals')])
def screen_refresh(timer):
    if DASH['socket_live'] is True:
        DASH['socket_live'] = False
        try:
            DASH['rpi_display_scroll'].pop(0)
            DASH['rpi_display'].clear()
            for i in range(0, 5):
                DASH['rpi_display'].extend(['->', DASH['rpi_display_scroll'][i], html.Br()])
            return DASH['database_display'], DASH['rpi_display']

        except Exception as error:
            return DASH['database_display'], [str(error)]
    else:
        return DASH['database_display'], DASH['rpi_display']


# call back for the database create for new project button
@app.callback([Output('hidden-raspberrypi-display', 'className')],
              [Input('create-table', 'n_clicks'), Input('create_table_input', 'value')])
def create_db(n, value):
    if n is None:
        raise PreventUpdate
    if "create-table" == ctx.triggered_id:
        try:
            config.set('Tvac_created_database_tables', 'tvac_sensor_database_table', value + '_sensor_table')
            config.set('Tvac_created_database_tables', 'chiller_temp_database_table', value + '_chiller_temp')
            with open(path, 'w') as config_file:
                config.write(config_file)
            DASH['database_conn']['db_conn'].execute(
                f"""CREATE TABLE {config.get('Tvac_created_database_tables', 'tvac_sensor_database_table')} 
                (sate  char(2) UNIQUE NOT NULL)
                INHERITS ({config.get('Tvac_skeleton_database_tables', 'tvac_skeleton_database_table')}); 
                ALTER TABLE {config.get('Tvac_created_database_tables', 'tvac_sensor_database_table')} 
                DROP COLUMN sate; """)
            DASH['database_conn']['db_conn'].execute(
                f"""CREATE TABLE  {config.get('Tvac_created_database_tables', 'chiller_temp_database_table')} 
                (sate  char(2) UNIQUE NOT NULL)
                INHERITS ({config.get('Tvac_skeleton_database_tables', 'chiller_temp_skeleton_database_table')}); 
                ALTER TABLE {config.get('Tvac_created_database_tables', 'chiller_temp_database_table')} 
                DROP COLUMN sate; """)
            DASH['database_display'] = 'tables created'

        except Exception as error:
            print(error)
            DASH['database_display'] = str(error)

        raise PreventUpdate
    else:
        raise PreventUpdate


# Call back for database connect host
@app.callback([Output('database_conn_host', 'children'), Output('database_conn_host', 'className'),
               Output('host-db-status', 'children'), Output('create-table', 'disabled'), ],
              [Input('database_conn_host', 'n_clicks')])
def host_database_connect(n):
    if n is None:
        raise PreventUpdate
    if "database_conn_host" == ctx.triggered_id:

        if DASH['database_conn']['con'] is True:
            try:
                DASH['database_conn']['con'] = False
                DASH['database_conn']['db_conn'].close()
                DASH['database_display'] = 'Disconnected'
                return [
                    html.Span(style={'font-size': '15px', 'width': '150px', 'font-weight': 'bold', 'height': '5vh', },
                              children=['Connect']),
                    'btn btn-outline-success btn-rounded',
                    html.Img(src=Image.open(file_path + 'offline.png')), True]
            except Exception as error:
                print(error)
                DASH['database_display'] = str(error)
                raise PreventUpdate

        else:
            try:
                DASH['database_conn']['con'] = True
                DASH['database_conn']['db_conn'] = DASH['database_conn']['engine'].connect()
                DASH['database_display'] = 'Connected'
                return [
                    html.Span(style={'font-size': '15px', 'width': '150px', 'font-weight': 'bold', 'height': '5vh', },
                              children=['Disconnect']),
                    'btn btn-outline-danger btn-rounded',
                    html.Img(src=Image.open(file_path + 'online.png')), False]
            except Exception as error:
                print(error)
                if 'exist' in str(error):
                    DASH['database_display'] = 'tables already exist'
                raise PreventUpdate


@app.callback([Output('database_conn_RPI', 'children'), Output('database_conn_RPI', 'className'),
               Output('RPI-db-status', 'children')],
              [Input('database_conn_RPI', 'n_clicks')], prevent_initial_call=True)
def DAQ_database_connect(n):
    if n is None:
        raise PreventUpdate
    if "database_conn_RPI" == ctx.triggered_id:
        if DASH['database_conn_Rpi'] is True:
            DASH['lan_conn']['con'].send(str(dict(database_disconnect=True)).encode())
            LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(1024).decode())
            DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
            DASH['socket_live'] = True
            LAN_recv['conn_feed'] = LAN_recv['conn_feed']['feed'].split(' ')
            if LAN_recv['conn_feed'][1] == 'disconnected':
                DASH['database_conn_Rpi'] = False
                return [
                    html.Span(style={'font-size': '15px', 'width': '150px', 'font-weight': 'bold', 'height': '5vh', },
                              children=['Connect', html.Img(src=Image.open(file_path + 'database_connect.png'),
                                                            style={'height': '80%', 'width': '40%'})]),
                    'btn btn-outline-success btn-rounded', html.Img(src=Image.open(file_path + 'offline.png'))]
            else:
                raise PreventUpdate
        else:
            DASH['lan_conn']['con'].send(str(dict(database_connect=True)).encode())
            LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(2048).decode())
            DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
            DASH['socket_live'] = True
            LAN_recv['conn_feed'] = LAN_recv['conn_feed']['feed'].split(' ')
            if LAN_recv['conn_feed'][1] == 'connected':
                DASH['database_conn_Rpi'] = True
                return [
                    html.Span(style={'font-size': '15px', 'width': '150px', 'font-weight': 'bold', 'height': '5vh', },
                              children=['Disconnect', html.Img(src=Image.open(file_path + 'database_disconnect.png'),
                                                               style={'height': '80%', 'width': '40%'})]),
                    'btn btn-outline-danger btn-rounded', html.Img(src=Image.open(file_path + 'online.png'))]
            else:
                raise PreventUpdate


# _________________________________________________________________________________________________________

# callbacks for chiller details and update


@app.callback(Output('chiller_live_plot', 'extendData'),
              [Input('screen_refresh', 'n_intervals'), Input('Lock', 'on')],
              [State('chiller_live_plot', 'figure')], prevent_initial_call=True)
def chiller_graph_update(timer, lock, figure):
    del chiller_graph_data[:]
    del chiller_graph_trace_index[:]
    j = 0
    if lock is True or DASH['Main_lock'] is True:
        if DASH['start'] is True:
            try:
                data = pd.read_sql_query(sql=f"""SELECT date_time, set_temperature, current_temperature 
                            FROM {config.get('Tvac_created_database_tables', 'chiller_temp_database_table')} 
                            WHERE date_time > timestamp '{figure['data'][0]['x'][-1].replace('T', ' ')}'""",
                                         con=DASH['database_conn']['db_conn'])
                if len(data.index) != 0:
                    for col in data.columns[1:]:
                        chiller_graph_data.append(dict(x=data['date_time'], y=data[col]))
                        chiller_graph_trace_index.append(j)
                        j = j + 1
                    return chiller_graph_data, chiller_graph_trace_index
                else:
                    raise PreventUpdate
            except:
                raise PreventUpdate

        else:
            raise PreventUpdate
    else:
        raise PreventUpdate


# callback for real time value update for chiller temperatures
@app.callback([Output('set_temperature', 'children'), Output('curr_temperature', 'children')],
              [Input('screen_refresh', 'n_intervals'), Input('Lock', 'on')])
def chiller_value_update(timer, lock):
    if lock is True or DASH["Main_lock"] is True:
        if DASH["start"] is True:
            try:
                d = DASH['database_conn']['db_conn'].execute(f"""SELECT set_temperature, current_temperature FROM 
                    {config.get('Tvac_created_database_tables', 'chiller_temp_database_table')} 
                    ORDER BY date_time DESC LIMIT 1""")
                data = list(d)[0][:]
                return data
            except Exception:
                raise PreventUpdate

        else:
            raise PreventUpdate
    else:
        raise PreventUpdate


# callback for set point selection
@app.callback([Output('chiller_set_point_indicator', 'children')],
              [Input('chiller_set_point', 'value')], prevent_initial_call=True)
def set_point(value):
    config.set('chiller_properties', 'set_point', value)
    with open(path, 'w') as config_file:
        config.write(config_file)
    return [config.get('chiller_properties', 'set_point')]


# chiller emergency button
@app.callback([Output('chiller-run-status_text_indicator', 'children'), Output('chiller_run', 'children'),
               Output('chiller_run', 'className')],
              [Input('chiller_run', 'n_clicks')], prevent_initial_call=True)
def chiller_run(n):
    if n is None:
        raise PreventUpdate
    if "chiller_run" == ctx.triggered_id:
        if DASH['chiller_button'] is True:
            try:
                DASH['lan_conn']['con'].send(str(dict(chiller='OFF')).encode())
                LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(512).decode())
                DASH['rpi_display_scroll'].append(str(LAN_recv['conn_feed']['feed']))
                DASH['socket_live'] = True
                feed = LAN_recv['conn_feed']['feed']
                if len(feed) < 0:
                    raise PreventUpdate
                else:
                    if 'OFF' == feed:
                        DASH['chiller_button'] = False
                        return [html.Span(style={'font-size': '30px', 'font-weight': 'bold', "color": "red", },
                                          children=['Idle']),
                                html.Span(
                                    style={'font-size': '25px', 'width': '150px', 'font-weight': 'bold',
                                           'height': '5vh', },
                                    children=['Start']),
                                'btn btn-outline-success btn-rounded']
                    else:
                        raise PreventUpdate
            except:
                raise PreventUpdate
        else:
            try:
                DASH['lan_conn']['con'].send(str(dict(chiller='ON')).encode())
                LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(1024).decode())
                DASH['rpi_display_scroll'].append(str(LAN_recv['conn_feed']['feed']))
                DASH['socket_live'] = True
                feed = LAN_recv['conn_feed']['feed']
                if len(feed) < 0:
                    raise PreventUpdate
                else:
                    if 'ON' == feed:
                        DASH['chiller_button'] = True
                        return [html.Span(style={'font-size': '30px', 'font-weight': 'bold', "color": "green", },
                                          children=['Running']),
                                html.Span(
                                    style={'font-size': '25px', 'width': '150px', 'font-weight': 'bold',
                                           'height': '5vh', },
                                    children=['Stop']),
                                'btn btn-outline-danger btn-rounded']
                    else:
                        raise PreventUpdate
            except:
                raise PreventUpdate
    else:
        raise PreventUpdate


@app.callback([Output('chiller_high_temperature', 'className'), Output('chiller_low_temperature', 'className'), ],
              [Input('chiller_load_settings', 'n_clicks'), Input('initial_set_temp', 'value')],
              )
def chiller_load_settings(n, initial_temp):
    if n is None:
        raise PreventUpdate
    if "chiller_load_settings" == ctx.triggered_id:
        config.set('chiller_properties', 'initial_temp', str(initial_temp))
        with open(path, 'w') as config_file:
            config.write(config_file)
            time.sleep(0.2)
        DASH['lan_conn']['con'].send(
            str(
                dict(
                    load_chiller_settings=dict(
                        start_temp=config.get('chiller_properties', 'initial_temp'),
                    )
                )
            ).encode()
        )
        LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(1024).decode())
        DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
        DASH['socket_live'] = True
        raise PreventUpdate


@app.callback([Output('chiller_high_temperature', 'children'), Output('chiller_low_temperature', 'children'), ],
              [Input('chiller_check', 'n_clicks')], prevent_initial_call=True)
def chiller_check_limits(click):
    if click is None:
        raise PreventUpdate
    else:
        if "chiller_check" == ctx.triggered_id:
            DASH['lan_conn']['con'].send(
                str(
                    dict(
                        check_chiller_limits=True
                    )
                ).encode()
            )
            LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(2048).decode())
            if len(LAN_recv['conn_feed']) > 0:
                DASH['rpi_display_scroll'].append(str(LAN_recv['conn_feed']['feed']))
                DASH['socket_live'] = True
                LAN_recv['conn_feed'] = LAN_recv['conn_feed']['feed']
                return [LAN_recv['conn_feed'][0], LAN_recv['conn_feed'][1]]
            else:
                raise PreventUpdate


@app.callback([Output('chiller_write_settings', 'className')],
              [Input('chiller_write_settings', 'n_clicks')], prevent_initial_call=True)
def chiller_write_settings(n):
    if n is None:
        raise PreventUpdate
    if "chiller_write_settings" == ctx.triggered_id:
        DASH['lan_conn']['con'].send(
            str(
                dict(
                    write_chiller_settings=True
                )
            ).encode()
        )

        LAN_recv['conn_feed'] = eval(DASH['lan_conn']['con'].recv(1024).decode())
        # time = LAN_recv['conn_feed']['feed'][0].strftime("%Y-%m-%d %H:%M:%S")
        # val = f"{time} {LAN_recv['conn_feed']['feed'][1]} {LAN_recv['conn_feed']['feed'][2]}"
        DASH['rpi_display_scroll'].append(LAN_recv['conn_feed']['feed'])
        DASH['socket_live'] = True
        raise PreventUpdate
    raise PreventUpdate


# _________________________________________________________________________________________________________

@app.callback([Output('Main_Run_indicator', 'children'), Output('Stop_indicator', 'children'),
               Output('screen_refresh', 'disabled')],
              [Input('start', 'n_clicks'), Input('stop_button', 'n_clicks')], )
def run_test(n1, n2):
    if n1 is None or n2 is None:
        raise PreventUpdate
    if "start" == ctx.triggered_id:
        DASH['timer'] = False
        DASH['start'] = True
        DASH['stop'] = False
        config.set('Tvac_buttons_state', 'stop', 'False')
        config.set('Tvac_buttons_state', 'timer', 'True')
        config.set('Tvac_buttons_state', 'start', 'True')
        config.set('chiller_properties', 'run_status', 'start')
        DASH['lan_conn']['con'].send(str(dict(data_log=True)).encode())
        LAN_recv['conn_feed'] = DASH['lan_conn']['con'].recv(512).decode()
        DASH['rpi_display_scroll'].append(LAN_recv['conn_feed'])
        DASH['socket_live'] = True
        with open(path, 'w') as config_file:
            config.write(config_file)
        return 'Started', [''], False

    if "stop_button" == ctx.triggered_id:
        DASH['timer'] = True
        DASH['start'] = False
        DASH['stop'] = True
        config.set('Tvac_buttons_state', 'start', 'False')
        config.set('Tvac_buttons_state', 'stop', 'True')
        config.set('Tvac_buttons_state', 'timer', 'False')
        config.set('chiller_properties', 'run_status', 'start')
        if DASH['lan_conn']['con'] is None:
            with open(path, 'w') as config_file:
                config.write(config_file)
            raise PreventUpdate
        else:
            DASH['lan_conn']['con'].send(str(dict(data_log=False)).encode())
            LAN_recv['conn_feed'] = DASH['lan_conn']['con'].recv(512).decode()
            DASH['rpi_display_scroll'].append(LAN_recv['conn_feed'])
            DASH['socket_live'] = True
            with open(path, 'w') as config_file:
                config.write(config_file)
            return '', 'Stopped', True


@app.callback([Output(sensor_value[0], 'children'), Output(sensor_value[1], 'children'),
               Output(sensor_value[2], 'children'), Output(sensor_value[3], 'children'),
               Output(sensor_value[4], 'children'), Output(sensor_value[5], 'children'),
               Output(sensor_value[6], 'children'), Output(sensor_value[7], 'children'),
               Output(sensor_value[8], 'children'), Output(sensor_value[9], 'children'),
               Output(sensor_value[10], 'children'), Output(sensor_value[11], 'children'),
               Output(sensor_value[12], 'children'), Output(sensor_value[13], 'children'),
               Output(sensor_value[14], 'children'), Output(sensor_value[15], 'children'),
               Output(sensor_value[16], 'children'), Output(sensor_value[17], 'children'),
               Output(sensor_value[18], 'children'), Output('inlet_select_out', 'children'),
               Output('outlet_select_out', 'children')],
              [Input('screen_refresh', 'n_intervals'), Input('Lock', 'on')],
              prevent_initial_call=True, )
def current_sensor_data(n, on):
    if on is True or DASH["Main_lock"] is True:
        if DASH["start"] is True:
            try:
                LAN_send['counter'] = n
                d = DASH['database_conn']['db_conn'].execute(
                    f"""SELECT {config.get('Tvac_Sensor_slots_units', 'selected')}
                    FROM {config.get('Tvac_created_database_tables', 'tvac_sensor_database_table')} ORDER BY date_time 
                    DESC LIMIT 1""")
                data = list(list(d)[0][:])
                for i in range(0, 19):
                    if data[i] is None:
                        continue
                    if i < 3:
                        data[i] = f'{data[i]:.2e}'
                    else:
                        data[i] = round(data[i], 2)
                if config.get('Tvac_Sensor_IO_select', 'inlet').replace(' ', '') == '':
                    data.append(-1)
                else:
                    data_inlet = data[int(config.get('Tvac_Sensor_Selected', 'position_inlet'))]
                    data.append(data_inlet)

                if config.get('Tvac_Sensor_IO_select', 'outlet').replace(' ', '') == '':
                    data.append(-1)
                else:
                    data_outlet = data[int(config.get('Tvac_Sensor_Selected', 'position_outlet'))]
                    data.append(data_outlet)
                return data
            except Exception as error:
                print('current_sensor_data  exception', error)
                raise PreventUpdate
        else:
            raise PreventUpdate
    else:
        raise PreventUpdate


# callback for graph extend data
@app.callback(Output("live_plot", 'extendData'),
              [Input('screen_refresh', 'n_intervals'), Input('Lock', 'on')],
              [State("live_plot", 'figure')], prevent_initial_call=True,
              )
def sensor_graph_extend(n, on, figure):
    del graph_data[:]
    del graph_trace_index[:]
    j = 3
    if on is True or DASH['Main_lock'] is True:
        if DASH['start'] is True:
            try:
                print('sensor_graph', figure['data'][5]['x'][-1].replace('T', ' '))
                data = pd.read_sql_query(
                    sql=f"""SELECT date_time, set_temp, cur_temp, {config.get('Tvac_Sensor_Selected', 'select_prime')} FROM {config.get('Tvac_created_database_tables', 'tvac_sensor_database_table')}
                WHERE date_time > timestamp '{figure['data'][5]['x'][-1].replace('T', ' ')}'""",
                    con=DASH['database_conn']['db_conn'])
                if len(data.index) != 0:
                    for col in data.columns[1:]:
                        graph_data.append(dict(x=data['date_time'], y=data[col]))
                        graph_trace_index.append(j)
                        j = j + 1
                    return graph_data, graph_trace_index
                else:
                    raise PreventUpdate
            except:
                raise PreventUpdate
        else:
            raise PreventUpdate
    else:
        raise PreventUpdate


# call back for sensor settings write button
# call for project input details load button
@app.callback([Output("Project_Name", 'children'), Output('dut', 'children'),
               Output("dut_Qty", 'children'), Output("dut_ID1", 'children'),
               Output("dut_ID2", 'children'), Output("dut_ID3", 'children'),
               Output("dut_ID4", 'children'), Output("Start_Date", 'children'),
               Output("Start_Time", 'children'), Output("USER_NAME", 'children'),
               Output('project_name', 'value'),
               Output('DUT', 'value'), Output('DUT_Qty', 'value'),
               Output('DUT_IDs', 'value'), Output('start_date', 'value'),
               Output('start_time', 'value'), Output('DUT_description', 'value')],
              [Input('project-input-load', 'n_clicks')], prevent_initial_call=True, )
def update_project_input(n):
    if n is None:
        raise PreventUpdate
    if "project-input-load" == ctx.triggered_id:
        return config.get('Tvac_Main', 'Project_Name'), config.get('Tvac_Main', 'dut'), \
            config.get('Tvac_Main', 'dut_qty'), config.get('Tvac_Main', 'dut_id1'), \
            config.get('Tvac_Main', 'dut_id2'), config.get('Tvac_Main', 'dut_id3'), \
            config.get('Tvac_Main', 'dut_id4'), config.get('Tvac_Main', 'start_date'), \
            config.get('Tvac_Main', 'start_time'), config.get('Tvac_Login', 'USER_NAME'), \
            config.get('Tvac_Main', 'Project_Name'), config.get('Tvac_Main', 'dut'), \
            config.get('Tvac_Main', 'dut_qty'), config.get('Tvac_Main', 'dut_ids'), \
            config.get('Tvac_Main', 'start_date'), config.get('Tvac_Main', 'start_time'), \
            config.get('Tvac_Main', 'tab_three_description')
    else:
        return config.get('Tvac_Main', 'Project_Name'), config.get('Tvac_Main', 'dut'), \
            config.get('Tvac_Main', 'dut_qty'), config.get('Tvac_Main', 'dut_id1'), \
            config.get('Tvac_Main', 'dut_id2'), config.get('Tvac_Main', 'dut_id3'), \
            config.get('Tvac_Main', 'dut_id4'), \
            config.get('Tvac_Main', 'start_date'), config.get('Tvac_Main', 'start_time'), \
            config.get('Tvac_Login', 'USER_NAME'), \
            config.get('Tvac_Main', 'Project_Name'), config.get('Tvac_Main', 'dut'), \
            config.get('Tvac_Main', 'dut_qty'), config.get('Tvac_Main', 'dut_ids'), \
            config.get('Tvac_Main', 'start_date'), config.get('Tvac_Main', 'start_time'), \
            config.get('Tvac_Main', 'tab_three_description')


# call back for test plan load button
@app.callback([Output('Maximum_Temp', 'value'), Output('Minimum_Temp', 'value'),
               Output('Target_transition_rate', 'value'), Output('Target_vacuum_pressure', 'value'),
               Output('No_of_dwells', 'value'), Output('No_cycles', 'value'),
               Output('seq_durn_1', 'value'), Output('seq_durn_2', 'value'), Output('seq_durn_3', 'value'),
               Output('seq_durn_4', 'value'), Output('seq_durn_5', 'value'), Output('seq_durn_6', 'value'),
               Output('seq_durn_7', 'value'), Output('seq_durn_8', 'value'), Output('seq_durn_9', 'value'),
               Output('seq_durn_10', 'value'), Output('seq_durn_11', 'value'), Output('seq_durn_12', 'value'),
               Output('seq_durn_13', 'value'), Output('seq_durn_14', 'value'), Output('seq_durn_15', 'value'),
               Output('seq_durn_16', 'value'), Output('seq_durn_17', 'value'), Output('seq_durn_18', 'value'),
               Output('seq_durn_19', 'value'), Output('seq_durn_20', 'value'), Output('seq_durn_21', 'value'),
               Output('seq_durn_22', 'value'), Output('seq_durn_23', 'value'), Output('seq_durn_24', 'value'),
               Output('seq_durn_25', 'value'), Output('seq_durn_26', 'value'), Output('seq_durn_27', 'value'),
               Output('seq_durn_28', 'value'), Output('seq_durn_29', 'value'), Output('seq_durn_30', 'value'),
               Output('seq_Temp_1', 'value'), Output('seq_Temp_2', 'value'), Output('seq_Temp_3', 'value'),
               Output('seq_Temp_4', 'value'), Output('seq_Temp_5', 'value'), Output('seq_Temp_6', 'value'),
               Output('seq_Temp_7', 'value'), Output('seq_Temp_8', 'value'), Output('seq_Temp_9', 'value'),
               Output('seq_Temp_10', 'value'), Output('seq_Temp_11', 'value'), Output('seq_Temp_12', 'value'),
               Output('seq_Temp_13', 'value'), Output('seq_Temp_14', 'value'), Output('seq_Temp_15', 'value'),
               Output('seq_Temp_16', 'value'), Output('seq_Temp_17', 'value'), Output('seq_Temp_18', 'value'),
               Output('seq_Temp_19', 'value'), Output('seq_Temp_20', 'value'), Output('seq_Temp_21', 'value'),
               Output('seq_Temp_22', 'value'), Output('seq_Temp_23', 'value'), Output('seq_Temp_24', 'value'),
               Output('seq_Temp_25', 'value'), Output('seq_Temp_26', 'value'), Output('seq_Temp_27', 'value'),
               Output('seq_Temp_28', 'value'), Output('seq_Temp_29', 'value'), Output('seq_Temp_30', 'value')],
              [Input('Test-plan-load', 'n_clicks')], prevent_initial_call=True, )
def testplan_load(n):
    if n is None:
        raise PreventUpdate
    if "Test-plan-load" == ctx.triggered_id:
        return config.get('Tvac_cycling_program', 'maximum_temperature'), \
            config.get('Tvac_cycling_program', 'minimum_temperature'), \
            config.get('Tvac_cycling_program', 'Target_transition_rate'), \
            config.get('Tvac_cycling_program', 'Target_vacuum_pressure'), \
            config.get('Tvac_cycling_program', 'No_of_dwells'), \
            config.get('Tvac_cycling_program', 'number_of_cycles'), \
            config.get('Tvac_cycling_program', 'seq_durn_1'), config.get('Tvac_cycling_program', 'seq_durn_2'), \
            config.get('Tvac_cycling_program', 'seq_durn_3'), config.get('Tvac_cycling_program', 'seq_durn_4'), \
            config.get('Tvac_cycling_program', 'seq_durn_5'), config.get('Tvac_cycling_program', 'seq_durn_6'), \
            config.get('Tvac_cycling_program', 'seq_durn_7'), config.get('Tvac_cycling_program', 'seq_durn_8'), \
            config.get('Tvac_cycling_program', 'seq_durn_9'), config.get('Tvac_cycling_program', 'seq_durn_10'), \
            config.get('Tvac_cycling_program', 'seq_durn_11'), config.get('Tvac_cycling_program', 'seq_durn_12'), \
            config.get('Tvac_cycling_program', 'seq_durn_13'), config.get('Tvac_cycling_program', 'seq_durn_14'), \
            config.get('Tvac_cycling_program', 'seq_durn_15'), config.get('Tvac_cycling_program', 'seq_durn_16'), \
            config.get('Tvac_cycling_program', 'seq_durn_17'), config.get('Tvac_cycling_program', 'seq_durn_18'), \
            config.get('Tvac_cycling_program', 'seq_durn_19'), config.get('Tvac_cycling_program', 'seq_durn_20'), \
            config.get('Tvac_cycling_program', 'seq_durn_21'), config.get('Tvac_cycling_program', 'seq_durn_22'), \
            config.get('Tvac_cycling_program', 'seq_durn_23'), config.get('Tvac_cycling_program', 'seq_durn_24'), \
            config.get('Tvac_cycling_program', 'seq_durn_25'), config.get('Tvac_cycling_program', 'seq_durn_26'), \
            config.get('Tvac_cycling_program', 'seq_durn_27'), config.get('Tvac_cycling_program', 'seq_durn_28'), \
            config.get('Tvac_cycling_program', 'seq_durn_29'), config.get('Tvac_cycling_program', 'seq_durn_30'), \
            config.get('Tvac_cycling_program', 'seq_temp_1'), config.get('Tvac_cycling_program', 'seq_temp_2'), \
            config.get('Tvac_cycling_program', 'seq_temp_3'), config.get('Tvac_cycling_program', 'seq_temp_4'), \
            config.get('Tvac_cycling_program', 'seq_temp_5'), config.get('Tvac_cycling_program', 'seq_temp_6'), \
            config.get('Tvac_cycling_program', 'seq_temp_7'), config.get('Tvac_cycling_program', 'seq_temp_8'), \
            config.get('Tvac_cycling_program', 'seq_temp_9'), config.get('Tvac_cycling_program', 'seq_temp_10'), \
            config.get('Tvac_cycling_program', 'seq_temp_11'), config.get('Tvac_cycling_program', 'seq_temp_12'), \
            config.get('Tvac_cycling_program', 'seq_temp_13'), config.get('Tvac_cycling_program', 'seq_temp_14'), \
            config.get('Tvac_cycling_program', 'seq_temp_15'), config.get('Tvac_cycling_program', 'seq_temp_16'), \
            config.get('Tvac_cycling_program', 'seq_temp_17'), config.get('Tvac_cycling_program', 'seq_temp_18'), \
            config.get('Tvac_cycling_program', 'seq_temp_19'), config.get('Tvac_cycling_program', 'seq_temp_20'), \
            config.get('Tvac_cycling_program', 'seq_temp_21'), config.get('Tvac_cycling_program', 'seq_temp_22'), \
            config.get('Tvac_cycling_program', 'seq_temp_23'), config.get('Tvac_cycling_program', 'seq_temp_24'), \
            config.get('Tvac_cycling_program', 'seq_temp_25'), config.get('Tvac_cycling_program', 'seq_temp_26'), \
            config.get('Tvac_cycling_program', 'seq_temp_27'), config.get('Tvac_cycling_program', 'seq_temp_28'), \
            config.get('Tvac_cycling_program', 'seq_temp_29'), config.get('Tvac_cycling_program', 'seq_temp_30')
    else:
        return config.get('Tvac_cycling_program', 'maximum_temperature'), \
            config.get('Tvac_cycling_program', 'minimum_temperature'), \
            config.get('Tvac_cycling_program', 'Target_transition_rate'), \
            config.get('Tvac_cycling_program', 'Target_vacuum_pressure'), \
            config.get('Tvac_cycling_program', 'No_of_dwells'), \
            config.get('Tvac_cycling_program', 'number_of_cycles'), \
            config.get('Tvac_cycling_program', 'seq_durn_1'), config.get('Tvac_cycling_program', 'seq_durn_2'), \
            config.get('Tvac_cycling_program', 'seq_durn_3'), config.get('Tvac_cycling_program', 'seq_durn_4'), \
            config.get('Tvac_cycling_program', 'seq_durn_5'), config.get('Tvac_cycling_program', 'seq_durn_6'), \
            config.get('Tvac_cycling_program', 'seq_durn_7'), config.get('Tvac_cycling_program', 'seq_durn_8'), \
            config.get('Tvac_cycling_program', 'seq_durn_9'), config.get('Tvac_cycling_program', 'seq_durn_10'), \
            config.get('Tvac_cycling_program', 'seq_durn_11'), config.get('Tvac_cycling_program', 'seq_durn_12'), \
            config.get('Tvac_cycling_program', 'seq_durn_13'), config.get('Tvac_cycling_program', 'seq_durn_14'), \
            config.get('Tvac_cycling_program', 'seq_durn_15'), config.get('Tvac_cycling_program', 'seq_durn_16'), \
            config.get('Tvac_cycling_program', 'seq_durn_17'), config.get('Tvac_cycling_program', 'seq_durn_18'), \
            config.get('Tvac_cycling_program', 'seq_durn_19'), config.get('Tvac_cycling_program', 'seq_durn_20'), \
            config.get('Tvac_cycling_program', 'seq_durn_21'), config.get('Tvac_cycling_program', 'seq_durn_22'), \
            config.get('Tvac_cycling_program', 'seq_durn_23'), config.get('Tvac_cycling_program', 'seq_durn_24'), \
            config.get('Tvac_cycling_program', 'seq_durn_25'), config.get('Tvac_cycling_program', 'seq_durn_26'), \
            config.get('Tvac_cycling_program', 'seq_durn_27'), config.get('Tvac_cycling_program', 'seq_durn_28'), \
            config.get('Tvac_cycling_program', 'seq_durn_29'), config.get('Tvac_cycling_program', 'seq_durn_30'), \
            config.get('Tvac_cycling_program', 'seq_temp_1'), config.get('Tvac_cycling_program', 'seq_temp_2'), \
            config.get('Tvac_cycling_program', 'seq_temp_3'), config.get('Tvac_cycling_program', 'seq_temp_4'), \
            config.get('Tvac_cycling_program', 'seq_temp_5'), config.get('Tvac_cycling_program', 'seq_temp_6'), \
            config.get('Tvac_cycling_program', 'seq_temp_7'), config.get('Tvac_cycling_program', 'seq_temp_8'), \
            config.get('Tvac_cycling_program', 'seq_temp_9'), config.get('Tvac_cycling_program', 'seq_temp_10'), \
            config.get('Tvac_cycling_program', 'seq_temp_11'), config.get('Tvac_cycling_program', 'seq_temp_12'), \
            config.get('Tvac_cycling_program', 'seq_temp_13'), config.get('Tvac_cycling_program', 'seq_temp_14'), \
            config.get('Tvac_cycling_program', 'seq_temp_15'), config.get('Tvac_cycling_program', 'seq_temp_16'), \
            config.get('Tvac_cycling_program', 'seq_temp_17'), config.get('Tvac_cycling_program', 'seq_temp_18'), \
            config.get('Tvac_cycling_program', 'seq_temp_19'), config.get('Tvac_cycling_program', 'seq_temp_20'), \
            config.get('Tvac_cycling_program', 'seq_temp_21'), config.get('Tvac_cycling_program', 'seq_temp_22'), \
            config.get('Tvac_cycling_program', 'seq_temp_23'), config.get('Tvac_cycling_program', 'seq_temp_24'), \
            config.get('Tvac_cycling_program', 'seq_temp_25'), config.get('Tvac_cycling_program', 'seq_temp_26'), \
            config.get('Tvac_cycling_program', 'seq_temp_27'), config.get('Tvac_cycling_program', 'seq_temp_28'), \
            config.get('Tvac_cycling_program', 'seq_temp_29'), config.get('Tvac_cycling_program', 'seq_temp_30')


# call back for primary write button

@app.callback(
    [
        Output("Primary_write_indicator", 'children'), Output('p1_sensor_unit', 'children'),
        Output('p2_sensor_unit', 'children'), Output('p3_sensor_unit', 'children'),
        Output('inlet_sensor_unit', 'children'), Output('outlet_sensor_unit', 'children'),
        Output('t1_sensor_unit', 'children'), Output('t2_sensor_unit', 'children'),
        Output('t3_sensor_unit', 'children'), Output('t4_sensor_unit', 'children'),
        Output('t5_sensor_unit', 'children'), Output('t6_sensor_unit', 'children'),
        Output('t7_sensor_unit', 'children'), Output('t8_sensor_unit', 'children'),
        Output('t9_sensor_unit', 'children'), Output('t10_sensor_unit', 'children'),
        Output('t11_sensor_unit', 'children'), Output('t12_sensor_unit', 'children'),
        Output('t13_sensor_unit', 'children'), Output('t14_sensor_unit', 'children'),
        Output('t15_sensor_unit', 'children'), Output('t16_sensor_unit', 'children'),
    ],
    [
        Input('temperature_unit', 'value'), Input('pressure_unit', 'value'),
        Input("Primary_write", 'n_clicks')
    ],
    prevent_initial_call=True
)
def primary_write(temp_unit, prs_unit, n):
    if n is None:
        raise PreventUpdate
    units = []
    sel = []
    del sel[:]
    del units[:]
    if "Primary_write" == ctx.triggered_id:
        for i in range(1, 4):
            if prs_unit == 'mbar':
                units.append('mbar')
                config.set('Tvac_Sensor_slots_units', sensor_label1[i], 'mbar')
                sel.append('p' + str(i) + '_mbar')
            else:
                units.append('Torr')
                config.set('Tvac_Sensor_slots_units', sensor_label1[i], 'torr')
                sel.append('p' + str(i) + '_torr')
        if temp_unit == 'd':
            units.extend(['°C', '°C'])
        else:
            units.extend(['k', 'k'])
        for i in range(3, 19):
            if temp_unit == 'd':
                if config.get('Tvac_Sensor_slots_STATE', sensor_label1[i]) == 'True':
                    config.set('Tvac_Sensor_slots_units', sensor_label1[i], 'd')
                    sel.append('t' + str(i - 2) + '_d')
                    units.append('°C')

                else:
                    config.set('Tvac_Sensor_slots_units', sensor_label1[i], 'nan')
                    sel.append('t' + str(i - 2) + '_d')
                    units.append('nan')
            else:

                if config.get('Tvac_Sensor_slots_STATE', sensor_label1[i]) == 'True':
                    config.set('Tvac_Sensor_slots_units', sensor_label1[i], 'k')
                    sel.append('t' + str(i - 2) + '_k')
                    units.append('k')
                else:
                    config.set('Tvac_Sensor_slots_units', sensor_label1[i], 'nan')
                    sel.append('t' + str(i - 2) + '_k')
                    units.append('nan')
        config.set('Tvac_Sensor_slots_units', 'selected', ','.join(sel))
        with open(path, 'w') as config_file:
            config.write(config_file)
        return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                         children=['success'])] + units

    else:
        raise PreventUpdate


# call back for primary tab load
@app.callback(
    [
        Output(sensor_label[3], 'children'), Output('t1_back', 'style'),
        Output(sensor_label[4], 'children'), Output('t2_back', 'style'),
        Output(sensor_label[5], 'children'), Output('t3_back', 'style'),
        Output(sensor_label[6], 'children'), Output('t4_back', 'style'),
        Output(sensor_label[7], 'children'), Output('t5_back', 'style'),
        Output(sensor_label[8], 'children'), Output('t6_back', 'style'),
        Output(sensor_label[9], 'children'), Output('t7_back', 'style'),
        Output(sensor_label[10], 'children'), Output('t8_back', 'style'),
        Output(sensor_label[11], 'children'), Output('t9_back', 'style'),
        Output(sensor_label[12], 'children'), Output('t10_back', 'style'),
        Output(sensor_label[13], 'children'), Output('t11_back', 'style'),
        Output(sensor_label[14], 'children'), Output('t12_back', 'style'),
        Output(sensor_label[15], 'children'), Output('t13_back', 'style'),
        Output(sensor_label[16], 'children'), Output('t14_back', 'style'),
        Output(sensor_label[17], 'children'), Output('t15_back', 'style'),
        Output(sensor_label[18], 'children'), Output('t16_back', 'style'),
    ],
    [Input('primary-load', 'n_clicks')], prevent_initial_call=True, )
def primary_load(n):
    if n is None:
        raise PreventUpdate
    if "primary-load" == ctx.triggered_id:
        return [
            config.get('Tvac_Sensor_slots_NAME', 't_1'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_1')],
            config.get('Tvac_Sensor_slots_NAME', 't_2'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_2')],
            config.get('Tvac_Sensor_slots_NAME', 't_3'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_3')],
            config.get('Tvac_Sensor_slots_NAME', 't_4'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_4')],
            config.get('Tvac_Sensor_slots_NAME', 't_5'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_5')],
            config.get('Tvac_Sensor_slots_NAME', 't_6'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_6')],
            config.get('Tvac_Sensor_slots_NAME', 't_7'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_7')],
            config.get('Tvac_Sensor_slots_NAME', 't_8'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_8')],
            config.get('Tvac_Sensor_slots_NAME', 't_9'), style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_9')],
            config.get('Tvac_Sensor_slots_NAME', 't_10'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_10')],
            config.get('Tvac_Sensor_slots_NAME', 't_11'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_11')],
            config.get('Tvac_Sensor_slots_NAME', 't_12'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_12')],
            config.get('Tvac_Sensor_slots_NAME', 't_13'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_13')],
            config.get('Tvac_Sensor_slots_NAME', 't_14'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_14')],
            config.get('Tvac_Sensor_slots_NAME', 't_15'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_15')],
            config.get('Tvac_Sensor_slots_NAME', 't_16'),
            style[config.get('Tvac_Sensor_slots_NAME_value_style', 't_16')]
        ]
    else:
        raise PreventUpdate


@app.callback(
    [Output("Sensor_settings_write_indicator", 'children')],
    [Input("Sensor_settings_write", 'n_clicks'), Input('t1_name', 'value'),
     Input('t2_name', 'value'), Input('t3_name', 'value'), Input('t4_name', 'value'),
     Input('t5_name', 'value'), Input('t6_name', 'value'), Input('t7_name', 'value'),
     Input('t8_name', 'value'), Input('t9_name', 'value'), Input('t10_name', 'value'),
     Input('t11_name', 'value'), Input('t12_name', 'value'), Input('t13_name', 'value'),
     Input('t14_name', 'value'), Input('t15_name', 'value'), Input('t16_name', 'value'),
     Input('IO_select1', 'value'), Input('IO_select2', 'value'), Input('IO_select3', 'value'),
     Input('IO_select4', 'value'), Input('IO_select5', 'value'), Input('IO_select6', 'value'),
     Input('IO_select7', 'value'), Input('IO_select8', 'value'), Input('IO_select9', 'value'),
     Input('IO_select10', 'value'), Input('IO_select11', 'value'), Input('IO_select12', 'value'),
     Input('IO_select13', 'value'), Input('IO_select14', 'value'), Input('IO_select15', 'value'),
     Input('IO_select16', 'value')],
    prevent_initial_call=True, )
def sensor_settings_write(n, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16,
                          IO1, IO2, IO3, IO4, IO5, IO6, IO7, IO8, IO9, IO10, IO11, IO12, IO13, IO14, IO15, IO16):
    if n is None:
        raise PreventUpdate
    if "Sensor_settings_write" == ctx.triggered_id:
        selected_names = [v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16]
        selected_IO = [IO1, IO2, IO3, IO4, IO5, IO6, IO7, IO8, IO9, IO10, IO11, IO12, IO13, IO14, IO15, IO16]
        selected = list()
        r_selected = list()
        temp = 0
        del selected[:]
        del r_selected[:]
        config.set('Tvac_Sensor_IO_select', 'inlet', '')
        config.set('Tvac_Sensor_IO_select', 'outlet', '')
        with open(path, 'w') as config_file:
            config.write(config_file)
        for i in range(0, 16):
            if selected_names[i] is None or (isinstance(selected_names[i], str) and len(selected_names[i]) == 0):
                config.set('Tvac_Sensor_slots_NAME', sensor_label1[i + 3], '')
                config.set('Tvac_Sensor_slots_STATE', sensor_label1[i + 3], '')
                config.set('Tvac_Sensor_IO_select', sensor_label1[i + 3], 'None')
                config.set('Tvac_Sensor_slots_NAME_style', sensor_label1[i + 3], 'disable_style')
                config.set('Tvac_Sensor_slots_NAME_value_style', sensor_label1[i + 3], 'disable_style')
                with open(path, 'w') as config_file:
                    config.write(config_file)
            else:
                if selected_IO[i] == 'I':
                    config.set('Tvac_Sensor_IO_select', 'inlet', 'T' + str(i + 1))
                elif selected_IO[i] == 'O':
                    config.set('Tvac_Sensor_IO_select', 'outlet', 'T' + str(i + 1))
                selected.append(sensor_label1[i + 3].replace('_', '') + '_d')
                r_selected.append(sensor_label1[i + 3].replace('_', ''))
                config.set('Tvac_Sensor_slots_NAME', sensor_label1[i + 3], selected_names[i])
                config.set('Tvac_Sensor_slots_STATE', sensor_label1[i + 3], 'True')
                config.set('Tvac_Sensor_IO_select', sensor_label1[i + 3], str(selected_IO[i]))
                config.set('Tvac_Sensor_slots_NAME_style', sensor_label1[i + 3], 'enable_style')
                config.set('Tvac_Sensor_slots_NAME_value_style', sensor_label1[i + 3], 'enable_style')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                temp = temp + 1
        config.set('Tvac_Sensor_Selected', 'temp', str(temp))
        if len(selected) != 0:
            config.set('Tvac_Sensor_Selected', 'selected', ','.join(r_selected))
            config.set('Tvac_Sensor_Selected', 'select_prime',
                       ','.join(['p1_mbar', 'p2_mbar', 'p3_mbar']) + ',' + ','.join(selected))
            with open(path, 'w') as config_file:
                config.write(config_file)
        else:
            config.set('Tvac_Sensor_Selected', 'selected', '')
            config.set('Tvac_Sensor_Selected', 'select_prime',
                       ','.join(['p1_mbar', 'p2_mbar', 'p3_mbar']) + '')
            with open(path, 'w') as config_file:
                config.write(config_file)
        return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                         children=['success'])]

    else:
        return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                         children=[])]


# Callback for sensor setting clear

@app.callback([Output('Sensor_settings_clear_status', 'children')],
              [Input('sensor-settings-clear', 'submit_n_clicks')], prevent_initial_call=True, )
def sensor_settings_clear(n):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-clear" == ctx.triggered_id:
        for i in range(1, 17):
            config.set('Tvac_Sensor_slots_NAME', 't_{}'.format(i), '')
            config.set('Tvac_Sensor_IO_select', 't_{}'.format(i), 'None')
            config.set('Tvac_Sensor_slots_STATE', 't_{}'.format(i), ''),
            config.set('Tvac_Sensor_slots_units', 't_{}'.format(i), ''),
            config.set('Tvac_Sensor_slots_NAME_style', 't_{}'.format(i), 'disable_style')
            config.set('Tvac_Sensor_slots_NAME_value_style', 't_{}'.format(i), 'disable_style')
        config.set('Tvac_Sensor_IO_select', 'inlet', '')
        config.set('Tvac_Sensor_IO_select', 'outlet', '')
        config.set('Tvac_Sensor_Selected', 'temp', '0'),
        time.sleep(2)
        return ['success']


@app.callback([Output('inlet_select_in', 'value'), Output('outlet_select_in', 'value')],
              [Input('sensor-settings-load', 'n_clicks')], prevent_initial_call=True, )
def sensor_settings_load(n):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        inlet = config.get('Tvac_Sensor_IO_select', 'inlet').replace(' ', '')
        if inlet == '':
            config.set('Tvac_Sensor_Selected', 'position_inlet', '')
        else:
            config.set('Tvac_Sensor_Selected', 'position_inlet', str(int(inlet[1:]) + 2))

        outlet = config.get('Tvac_Sensor_IO_select', 'outlet').replace(' ', '')
        if outlet == '':
            config.set('Tvac_Sensor_Selected', 'position_outlet', '')
        else:
            config.set('Tvac_Sensor_Selected', 'position_outlet', str(int(outlet[1:]) + 2))
        with open(path, 'w') as config_file:
            config.write(config_file)
        return [inlet, outlet]


# sensor settings lock button

@app.callback([Output('t1_check', 'options'), Output('t2_check', 'options'), Output('t3_check', 'options'),
               Output('t4_check', 'options'), Output('t5_check', 'options'), Output('t6_check', 'options'),
               Output('t7_check', 'options'), Output('t8_check', 'options'), Output('t9_check', 'options'),
               Output('t10_check', 'options'), Output('t11_check', 'options'), Output('t12_check', 'options'),
               Output('t13_check', 'options'), Output('t14_check', 'options'), Output('t15_check', 'options'),
               Output('t16_check', 'options'), Output('Sensor_settings_write', 'disabled'), ],
              [Input('Sensor_settings_lock', 'on')], prevent_initial_call=True, )
def Sensor_settings_lock(sensor_settings_lock):
    if sensor_settings_lock is True:
        return [{'label': ' ' + sensor_label[3], 'value': sensor_label[3], 'disabled': True}], \
            [{'label': ' ' + sensor_label[4], 'value': sensor_label[4], 'disabled': True}], \
            [{'label': ' ' + sensor_label[5], 'value': sensor_label[5], 'disabled': True}], \
            [{'label': ' ' + sensor_label[6], 'value': sensor_label[6], 'disabled': True}], \
            [{'label': ' ' + sensor_label[7], 'value': sensor_label[7], 'disabled': True}], \
            [{'label': ' ' + sensor_label[8], 'value': sensor_label[8], 'disabled': True}], \
            [{'label': ' ' + sensor_label[9], 'value': sensor_label[9], 'disabled': True}], \
            [{'label': ' ' + sensor_label[10], 'value': sensor_label[10], 'disabled': True}], \
            [{'label': ' ' + sensor_label[11], 'value': sensor_label[11], 'disabled': True}], \
            [{'label': ' ' + sensor_label[12], 'value': sensor_label[12], 'disabled': True}], \
            [{'label': ' ' + sensor_label[13], 'value': sensor_label[13], 'disabled': True}], \
            [{'label': ' ' + sensor_label[14], 'value': sensor_label[14], 'disabled': True}], \
            [{'label': ' ' + sensor_label[15], 'value': sensor_label[15], 'disabled': True}], \
            [{'label': ' ' + sensor_label[16], 'value': sensor_label[16], 'disabled': True}], \
            [{'label': ' ' + sensor_label[17], 'value': sensor_label[17], 'disabled': True}], \
            [{'label': ' ' + sensor_label[18], 'value': sensor_label[18], 'disabled': True}], True
    else:
        return [{'label': ' ' + sensor_label[3], 'value': sensor_label[3], 'disabled': False}], \
            [{'label': ' ' + sensor_label[4], 'value': sensor_label[4], 'disabled': False}], \
            [{'label': ' ' + sensor_label[5], 'value': sensor_label[5], 'disabled': False}], \
            [{'label': ' ' + sensor_label[6], 'value': sensor_label[6], 'disabled': False}], \
            [{'label': ' ' + sensor_label[7], 'value': sensor_label[7], 'disabled': False}], \
            [{'label': ' ' + sensor_label[8], 'value': sensor_label[8], 'disabled': False}], \
            [{'label': ' ' + sensor_label[9], 'value': sensor_label[9], 'disabled': False}], \
            [{'label': ' ' + sensor_label[10], 'value': sensor_label[10], 'disabled': False}], \
            [{'label': ' ' + sensor_label[11], 'value': sensor_label[11], 'disabled': False}], \
            [{'label': ' ' + sensor_label[12], 'value': sensor_label[12], 'disabled': False}], \
            [{'label': ' ' + sensor_label[13], 'value': sensor_label[13], 'disabled': False}], \
            [{'label': ' ' + sensor_label[14], 'value': sensor_label[14], 'disabled': False}], \
            [{'label': ' ' + sensor_label[15], 'value': sensor_label[15], 'disabled': False}], \
            [{'label': ' ' + sensor_label[16], 'value': sensor_label[16], 'disabled': False}], \
            [{'label': ' ' + sensor_label[17], 'value': sensor_label[17], 'disabled': False}], \
            [{'label': ' ' + sensor_label[18], 'value': sensor_label[18], 'disabled': False}], False


# call backs for sensor settings
@app.callback([Output('t1_name', 'style'), Output('t1_name', 'disabled'),
               Output('t1_check', 'value'), Output('t1_name', 'value'),
               Output('IO_select1', 'options'), Output('IO_select1', 'value')],
              [Input('t1_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select1', 'value')],
              prevent_initial_call=True, )
def t1_check1(value1, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_1') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_1')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_1')), ['T1'],
                config.get('Tvac_Sensor_slots_NAME', 't_1'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_1'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_1'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_1'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_1')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_1')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_1'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_1'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_1'), globals_dict_eval)
            ]
    else:
        if len(value1) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_1', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T1'], config.get('Tvac_Sensor_slots_NAME', 't_1'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_1', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T1'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_1', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T1'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t2_name', 'style'), Output('t2_name', 'disabled'),
               Output('t2_check', 'value'), Output('t2_name', 'value'),
               Output('IO_select2', 'options'), Output('IO_select2', 'value')],
              [Input('t2_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select2', 'value')],
              prevent_initial_call=True, )
def t2_check2(value2, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_2') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_2')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_2')), ['T2'],
                config.get('Tvac_Sensor_slots_NAME', 't_2'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_2'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_2'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_2'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_2')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_2')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_2'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_2'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_2'), globals_dict_eval)
            ]
    else:
        if len(value2) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_2', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T2'], config.get('Tvac_Sensor_slots_NAME', 't_2'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_2', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T2'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_2', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T2'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t3_name', 'style'), Output('t3_name', 'disabled'),
               Output('t3_check', 'value'), Output('t3_name', 'value'),
               Output('IO_select3', 'options'), Output('IO_select3', 'value')],
              [Input('t3_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select3', 'value')],
              prevent_initial_call=True, )
def t3_check3(value3, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_3') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_3')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_3')), ['T3'],
                config.get('Tvac_Sensor_slots_NAME', 't_3'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_3'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_3'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_3'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_3')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_3')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_3'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_3'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_3'), globals_dict_eval)
            ]
    else:
        if len(value3) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_3', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T3'], config.get('Tvac_Sensor_slots_NAME', 't_3'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_3', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T3'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_3', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T3'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t4_name', 'style'), Output('t4_name', 'disabled'),
               Output('t4_check', 'value'), Output('t4_name', 'value'),
               Output('IO_select4', 'options'), Output('IO_select4', 'value')],
              [Input('t4_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select4', 'value')],
              prevent_initial_call=True, )
def t4_check4(value4, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_4') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_4')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_4')), ['T4'],
                config.get('Tvac_Sensor_slots_NAME', 't_4'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_4'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_4'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_4'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_4')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_4')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_4'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_4'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_4'), globals_dict_eval)
            ]
    else:
        if len(value4) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_4', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T4'], config.get('Tvac_Sensor_slots_NAME', 't_4'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_4', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T4'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_4', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T4'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t5_name', 'style'), Output('t5_name', 'disabled'),
               Output('t5_check', 'value'), Output('t5_name', 'value'),
               Output('IO_select5', 'options'), Output('IO_select5', 'value')],
              [Input('t5_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select5', 'value')],
              prevent_initial_call=True, )
def t5_check5(value5, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_5') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_5')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_5')), ['T5'],
                config.get('Tvac_Sensor_slots_NAME', 't_5'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_5'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_5'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_5'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_5')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_5')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_5'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_5'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_5'), globals_dict_eval)
            ]
    else:
        if len(value5) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_5', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T5'], config.get('Tvac_Sensor_slots_NAME', 't_5'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_5', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T5'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_5', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T5'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t6_name', 'style'), Output('t6_name', 'disabled'),
               Output('t6_check', 'value'), Output('t6_name', 'value'),
               Output('IO_select6', 'options'), Output('IO_select6', 'value')],
              [Input('t6_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select6', 'value')],
              prevent_initial_call=True, )
def t6_check6(value6, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_6') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_6')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_6')), ['T6'],
                config.get('Tvac_Sensor_slots_NAME', 't_6'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_6'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_6'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_6'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_6')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_6')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_6'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_6'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_6'), globals_dict_eval)
            ]
    else:
        if len(value6) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_6', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T6'], config.get('Tvac_Sensor_slots_NAME', 't_6'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_6', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T6'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_6', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T6'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t7_name', 'style'), Output('t7_name', 'disabled'),
               Output('t7_check', 'value'), Output('t7_name', 'value'),
               Output('IO_select7', 'options'), Output('IO_select7', 'value')],
              [Input('t7_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select7', 'value')],
              prevent_initial_call=True, )
def t7_check7(value7, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_7') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_7')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_7')), ['T7'],
                config.get('Tvac_Sensor_slots_NAME', 't_7'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_7'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_7'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_7'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_7')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_7')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_7'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_7'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_7'), globals_dict_eval)
            ]
    else:
        if len(value7) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_7', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T7'], config.get('Tvac_Sensor_slots_NAME', 't_7'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_7', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T7'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_7', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T7'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t8_name', 'style'), Output('t8_name', 'disabled'),
               Output('t8_check', 'value'), Output('t8_name', 'value'),
               Output('IO_select8', 'options'), Output('IO_select8', 'value')],
              [Input('t8_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select8', 'value')],
              prevent_initial_call=True, )
def t8_check8(value8, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_8') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_8')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_8')), ['T8'],
                config.get('Tvac_Sensor_slots_NAME', 't_8'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_8'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_8'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_8'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_8')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_8')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_8'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_8'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_8'), globals_dict_eval)
            ]
    else:
        if len(value8) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_8', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T8'], config.get('Tvac_Sensor_slots_NAME', 't_8'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_8', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T8'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_8', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T8'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t9_name', 'style'), Output('t9_name', 'disabled'),
               Output('t9_check', 'value'), Output('t9_name', 'value'),
               Output('IO_select9', 'options'), Output('IO_select9', 'value')],
              [Input('t9_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select9', 'value')],
              prevent_initial_call=True, )
def t9_check9(value9, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_9') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_9')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_9')), ['T9'],
                config.get('Tvac_Sensor_slots_NAME', 't_9'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_9'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_9'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_9'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_9')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_9')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_9'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_9'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_9'), globals_dict_eval)
            ]
    else:
        if len(value9) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_9', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T9'], config.get('Tvac_Sensor_slots_NAME', 't_9'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_9', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T9'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_9', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T9'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t10_name', 'style'), Output('t10_name', 'disabled'),
               Output('t10_check', 'value'), Output('t10_name', 'value'),
               Output('IO_select10', 'options'), Output('IO_select10', 'value')],
              [Input('t10_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select10', 'value')],
              prevent_initial_call=True, )
def t10_check10(value10, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_10') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_10')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_10')), ['T10'],
                config.get('Tvac_Sensor_slots_NAME', 't_10'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_10'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_10'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_10'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_10')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_10')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_10'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_10'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_10'), globals_dict_eval)
            ]
    else:
        if len(value10) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_10', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T10'], config.get('Tvac_Sensor_slots_NAME', 't_10'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_10', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T10'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_10', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T10'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t11_name', 'style'), Output('t11_name', 'disabled'),
               Output('t11_check', 'value'), Output('t11_name', 'value'),
               Output('IO_select11', 'options'), Output('IO_select11', 'value')],
              [Input('t11_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select11', 'value')],
              prevent_initial_call=True, )
def t11_check11(value11, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_11') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_11')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_11')), ['T11'],
                config.get('Tvac_Sensor_slots_NAME', 't_11'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_11'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_11'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_11'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_11')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_11')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_11'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_11'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_11'), globals_dict_eval)
            ]
    else:
        if len(value11) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_11', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T11'], config.get('Tvac_Sensor_slots_NAME', 't_11'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_11', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T11'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_11', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T11'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t12_name', 'style'), Output('t12_name', 'disabled'),
               Output('t12_check', 'value'), Output('t12_name', 'value'),
               Output('IO_select12', 'options'), Output('IO_select12', 'value')],
              [Input('t12_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select12', 'value')],
              prevent_initial_call=True, )
def t12_check12(value12, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_12') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_12')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_12')), ['T12'],
                config.get('Tvac_Sensor_slots_NAME', 't_12'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_12'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_12'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_12'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_12')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_12')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_12'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_12'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_12'), globals_dict_eval)
            ]
    else:
        if len(value12) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_12', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T12'], config.get('Tvac_Sensor_slots_NAME', 't_12'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_12', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T12'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_12', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T12'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t13_name', 'style'), Output('t13_name', 'disabled'),
               Output('t13_check', 'value'), Output('t13_name', 'value'),
               Output('IO_select13', 'options'), Output('IO_select13', 'value')],
              [Input('t13_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select13', 'value')],
              prevent_initial_call=True, )
def t13_check13(value13, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_13') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_13')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_13')), ['T13'],
                config.get('Tvac_Sensor_slots_NAME', 't_13'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_13'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_13'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_13'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_13')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_13')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_13'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_13'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_13'), globals_dict_eval)
            ]
    else:
        if len(value13) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_13', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T13'], config.get('Tvac_Sensor_slots_NAME', 't_13'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_13', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T13'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_13', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T13'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t14_name', 'style'), Output('t14_name', 'disabled'),
               Output('t14_check', 'value'), Output('t14_name', 'value'),
               Output('IO_select14', 'options'), Output('IO_select14', 'value')],
              [Input('t14_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select14', 'value')],
              prevent_initial_call=True, )
def t14_check14(value14, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_14') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_14')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_14')), ['T14'],
                config.get('Tvac_Sensor_slots_NAME', 't_14'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_14'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_14'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_14'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_14')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_14')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_14'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_14'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_14'), globals_dict_eval)
            ]
    else:
        if len(value14) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_14', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T14'], config.get('Tvac_Sensor_slots_NAME', 't_14'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_14', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T14'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_14', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T14'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t15_name', 'style'), Output('t15_name', 'disabled'),
               Output('t15_check', 'value'), Output('t15_name', 'value'),
               Output('IO_select15', 'options'), Output('IO_select15', 'value')],
              [Input('t15_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select15', 'value')],
              prevent_initial_call=True, )
def t15_check15(value15, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_15') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_15')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_15')), ['T15'],
                config.get('Tvac_Sensor_slots_NAME', 't_15'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_15'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_15'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_15'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_15')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_15')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_15'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_15'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_15'), globals_dict_eval)
            ]
    else:
        if len(value15) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_15', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T15'], config.get('Tvac_Sensor_slots_NAME', 't_15'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_15', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T15'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_15', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T15'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


@app.callback([Output('t16_name', 'style'), Output('t16_name', 'disabled'),
               Output('t16_check', 'value'), Output('t16_name', 'value'),
               Output('IO_select16', 'options'), Output('IO_select16', 'value')],
              [Input('t16_check', 'value'), Input('sensor-settings-load', 'n_clicks'), Input('IO_select16', 'value')],
              prevent_initial_call=True, )
def t16_check16(value16, n, IO):
    if n is None:
        raise PreventUpdate
    if "sensor-settings-load" == ctx.triggered_id:
        if config.get('Tvac_Sensor_slots_STATE', 't_16') == 'True':
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_16')],
                bool(config.get('Tvac_Sensor_slots_STATE', 't_16')), ['T16'],
                config.get('Tvac_Sensor_slots_NAME', 't_16'),
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_16'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_16'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_16'), globals_dict_eval)
            ]
        else:
            return [
                style_ss[config.get('Tvac_Sensor_slots_NAME_style', 't_16')],
                not bool(config.get('Tvac_Sensor_slots_STATE', 't_16')), [], '',
                [
                    {'label': '',
                     'value': 'I',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_16'))
                     },
                    {'label': '',
                     'value': 'O',
                     'disabled': bool(config.get('Tvac_Sensor_slots_STATE', 't_16'))
                     }
                ],
                eval(config.get('Tvac_Sensor_IO_select', 't_16'), globals_dict_eval)
            ]
    else:
        if len(value16) != 0:
            if IO is None:
                config.set('Tvac_Sensor_IO_select', 't_16', 'None')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T16'], config.get('Tvac_Sensor_slots_NAME', 't_16'),
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    None
                ]
            elif IO == 'I':
                config.set('Tvac_Sensor_IO_select', 't_16', 'I')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T16'], 'Inlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'I'
                ]
            else:
                config.set('Tvac_Sensor_IO_select', 't_16', 'O')
                with open(path, 'w') as config_file:
                    config.write(config_file)
                return [
                    enable_SS_style, False, ['T16'], 'Outlet',
                    [{'label': '', 'value': 'I', 'disabled': False}, {'label': '', 'value': 'O', 'disabled': False}],
                    'O'
                ]
        else:
            return [disable_SS_style, True, [], '',
                    [{'label': '', 'value': 'I', 'disabled': True}, {'label': '', 'value': 'O', 'disabled': True}],
                    None]


# Project input write button

@app.callback(
    [Output('Project_input_write_indicator', 'children'), Output('pop-up-container_project_input', 'children')],
    [Input('project_name', 'value'), Input('DUT', 'value'),
     Input('DUT_Qty', 'value'), Input('DUT_IDs', 'value'),
     Input('start_date', 'value'), Input('start_time', 'value'),
     Input('DUT_description', 'value'), Input('Project_input_write', 'n_clicks')],
    prevent_initial_call=True, )
def Project_input_write(project_name, DUT, DUT_Qty, DUT_IDs, start_date, start_time, Dut_description, n):
    if n is None:
        raise PreventUpdate
    if "Project_input_write" == ctx.triggered_id:
        error_code = False
        error_list = []
        error_list.clear()
        if DUT_IDs is None or '':
            config.set('Tvac_Main', 'dut_ids', '')
            config.set('Tvac_Main', 'dut_id1', '')
            config.set('Tvac_Main', 'dut_id2', '')
            config.set('Tvac_Main', 'dut_id3', '')
            config.set('Tvac_Main', 'dut_id4', '')
        else:
            value = DUT_IDs.split(',')
            config.set('Tvac_Main', 'dut_ids', DUT_IDs)
            for i in range(1, 5):
                if i <= len(value):
                    config.set('Tvac_Main', 'dut_id' + str(i), value[i - 1])
                else:
                    config.set('Tvac_Main', 'dut_id' + str(i), '')
        if project_name is None or len(project_name) < 1:
            error_code = True
            config.set('Tvac_Main', 'project_name', '')
            error_list.append(html.Div('--> please enter the project name'))
        else:
            config.set('Tvac_Main', 'project_name', project_name)
        if DUT is None or '':
            config.set('Tvac_Main', 'dut', '')
        else:
            config.set('Tvac_Main', 'dut', DUT)
        if DUT_Qty is None or '':
            config.set('Tvac_Main', 'dut_qty', '')
        else:
            config.set('Tvac_Main', 'dut_qty', DUT_Qty)
        if start_date is None or len(start_date) < 1:
            error_code = True
            config.set('Tvac_Main', 'start_date', '')
            error_list.append(html.Div('--> please enter the start date'))
        else:
            config.set('Tvac_Main', 'start_date', start_date)

        if start_time is None or len(start_time) < 1:
            error_code = True
            config.set('Tvac_Main', 'start_time', '')
            error_list.append(html.Div('--> please enter the start time'))
        else:
            config.set('Tvac_Main', 'start_time', start_time)

        if Dut_description is None or '':
            config.set('Tvac_Main', 'tab_three_description', '')
        else:
            config.set('Tvac_Main', 'tab_three_description', Dut_description)
        with open(path, 'w') as config_file:
            config.write(config_file)

        if error_code is True:
            error_tag = dbc.Modal(
                children=[
                    dbc.ModalHeader('Debug'),
                    dbc.ModalBody([
                        html.Div(children=error_list)
                    ]
                    )
                ],
                id='modal1',
                is_open=True,
                size='lg',
                centered=True
            )
            return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                             children=['']), error_tag]
        else:
            success_tag = dbc.Modal(
                children=[
                    dbc.ModalHeader('Debug'),
                    dbc.ModalBody([
                        html.Div(
                            style={"backgroundColor": "", "textAlign": "center", 'color': "green", 'font-size': '20px'},
                            children=['success'])
                    ]
                    )
                ],
                id='modal1',
                is_open=True,
                size='sg',
                centered=True
            )
            return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                             children=['success']), success_tag]
    else:
        raise PreventUpdate


# call back for project input lock button

@app.callback([Output('project_name', 'disabled'), Output('DUT', 'disabled'),
               Output('DUT_Qty', 'disabled'), Output('DUT_IDs', 'disabled'),
               Output('start_date', 'disabled'), Output('start_time', 'disabled'),
               Output('DUT_description', 'disabled'), Output('Project_input_write', 'disabled'), ],
              [Input('Project_input_lock', 'on')],
              prevent_initial_call=True, )
def Project_input_lock(lock):
    if lock is True:
        return True, True, True, True, True, True, True, True
    else:
        return False, False, False, False, False, False, False, False


# call back for test plan write button

@app.callback([Output('Test_plan_write_indicator', 'children')],
              [Input('Maximum_Temp', 'value'), Input('Minimum_Temp', 'value'), Input('No_of_dwells', 'value'),
               Input('No_cycles', 'value'), Input('seq_durn_1', 'value'), Input('seq_durn_2', 'value'),
               Input('seq_durn_3', 'value'), Input('seq_durn_4', 'value'), Input('seq_durn_5', 'value'),
               Input('seq_durn_6', 'value'), Input('seq_durn_7', 'value'), Input('seq_durn_8', 'value'),
               Input('seq_durn_9', 'value'), Input('seq_durn_10', 'value'), Input('seq_durn_11', 'value'),
               Input('seq_durn_12', 'value'), Input('seq_durn_13', 'value'), Input('seq_durn_14', 'value'),
               Input('seq_durn_15', 'value'), Input('seq_durn_16', 'value'), Input('seq_durn_17', 'value'),
               Input('seq_durn_18', 'value'), Input('seq_durn_19', 'value'), Input('seq_durn_20', 'value'),
               Input('seq_durn_21', 'value'), Input('seq_durn_22', 'value'), Input('seq_durn_23', 'value'),
               Input('seq_durn_24', 'value'), Input('seq_durn_25', 'value'), Input('seq_durn_26', 'value'),
               Input('seq_durn_27', 'value'), Input('seq_durn_28', 'value'), Input('seq_durn_29', 'value'),
               Input('seq_durn_30', 'value'), Input('seq_Temp_1', 'value'),
               Input('seq_Temp_2', 'value'), Input('seq_Temp_3', 'value'), Input('seq_Temp_4', 'value'),
               Input('seq_Temp_5', 'value'), Input('seq_Temp_6', 'value'), Input('seq_Temp_7', 'value'),
               Input('seq_Temp_8', 'value'), Input('seq_Temp_9', 'value'), Input('seq_Temp_10', 'value'),
               Input('seq_Temp_11', 'value'), Input('seq_Temp_12', 'value'), Input('seq_Temp_13', 'value'),
               Input('seq_Temp_14', 'value'), Input('seq_Temp_15', 'value'), Input('seq_Temp_16', 'value'),
               Input('seq_Temp_17', 'value'), Input('seq_Temp_18', 'value'), Input('seq_Temp_19', 'value'),
               Input('seq_Temp_20', 'value'), Input('seq_Temp_21', 'value'), Input('seq_Temp_22', 'value'),
               Input('seq_Temp_23', 'value'), Input('seq_Temp_24', 'value'), Input('seq_Temp_25', 'value'),
               Input('seq_Temp_26', 'value'), Input('seq_Temp_27', 'value'), Input('seq_Temp_28', 'value'),
               Input('seq_Temp_29', 'value'), Input('seq_Temp_30', 'value'),
               Input('Target_transition_rate', 'value'), Input('Target_vacuum_pressure', 'value'),
               Input('Test_plan_write', 'n_clicks')], prevent_initial_call=True, )
def Test_plan_write(maximum_temperature, minimum_temperature, number_of_dwells, number_of_cycles,
                    seq_durn_1, seq_durn_2, seq_durn_3, seq_durn_4, seq_durn_5, seq_durn_6, seq_durn_7, seq_durn_8,
                    seq_durn_9, seq_durn_10, seq_durn_11, seq_durn_12, seq_durn_13, seq_durn_14, seq_durn_15,
                    seq_durn_16,
                    seq_durn_17, seq_durn_18, seq_durn_19, seq_durn_20, seq_durn_21, seq_durn_22, seq_durn_23,
                    seq_durn_24,
                    seq_durn_25, seq_durn_26, seq_durn_27, seq_durn_28, seq_durn_29, seq_durn_30, seq_temp_1,
                    seq_temp_2,
                    seq_temp_3, seq_temp_4, seq_temp_5, seq_temp_6, seq_temp_7,
                    seq_temp_8, seq_temp_9, seq_temp_10, seq_temp_11, seq_temp_12, seq_temp_13, seq_temp_14,
                    seq_temp_15,
                    seq_temp_16, seq_temp_17, seq_temp_18, seq_temp_19, seq_temp_20, seq_temp_21, seq_temp_22,
                    seq_temp_23,
                    seq_temp_24, seq_temp_25, seq_temp_26, seq_temp_27, seq_temp_28, seq_temp_29, seq_temp_30,
                    target_transition_rate, target_vacuum_pressure, n):
    if n is None:
        raise PreventUpdate
    if "Test_plan_write" == ctx.triggered_id:
        key = ['maximum_temperature', 'minimum_temperature', 'number_of_dwells', 'number_of_cycles',
               'seq_durn_1', 'seq_durn_2', 'seq_durn_3', 'seq_durn_4', 'seq_durn_5', 'seq_durn_6', 'seq_durn_7',
               'seq_durn_8', 'seq_durn_9', 'seq_durn_10', 'seq_durn_11', 'seq_durn_12', 'seq_durn_13', 'seq_durn_14',
               'seq_durn_15', 'seq_durn_16', 'seq_durn_17', 'seq_durn_18', 'seq_durn_19', 'seq_durn_20', 'seq_durn_21',
               'seq_durn_22', 'seq_durn_23', 'seq_durn_24', 'seq_durn_25', 'seq_durn_26', 'seq_durn_27', 'seq_durn_28',
               'seq_durn_29', 'seq_durn_30',
               'seq_temp_1', 'seq_temp_2', 'seq_temp_3', 'seq_temp_4', 'seq_temp_5', 'seq_temp_6', 'seq_temp_7',
               'seq_temp_8', 'seq_temp_9', 'seq_temp_10', 'seq_temp_11', 'seq_temp_12', 'seq_temp_13', 'seq_temp_14',
               'seq_temp_15', 'seq_temp_16', 'seq_temp_17', 'seq_temp_18', 'seq_temp_19', 'seq_temp_20', 'seq_temp_21',
               'seq_temp_22', 'seq_temp_23', 'seq_temp_24', 'seq_temp_25', 'seq_temp_26', 'seq_temp_27', 'seq_temp_28',
               'seq_temp_29', 'seq_temp_30', 'target_transition_rate', 'target_vacuum_pressure']
        val = [maximum_temperature, minimum_temperature, number_of_dwells, number_of_cycles,
               seq_durn_1, seq_durn_2, seq_durn_3, seq_durn_4, seq_durn_5, seq_durn_6, seq_durn_7, seq_durn_8,
               seq_durn_9, seq_durn_10, seq_durn_11, seq_durn_12, seq_durn_13, seq_durn_14, seq_durn_15, seq_durn_16,
               seq_durn_17, seq_durn_18, seq_durn_19, seq_durn_20, seq_durn_21, seq_durn_22, seq_durn_23, seq_durn_24,
               seq_durn_25, seq_durn_26, seq_durn_27, seq_durn_28, seq_durn_29, seq_durn_30, seq_temp_1, seq_temp_2,
               seq_temp_3, seq_temp_4, seq_temp_5, seq_temp_6, seq_temp_7, seq_temp_8, seq_temp_9, seq_temp_10,
               seq_temp_11, seq_temp_12, seq_temp_13, seq_temp_14, seq_temp_15, seq_temp_16, seq_temp_17, seq_temp_18,
               seq_temp_19, seq_temp_20, seq_temp_21, seq_temp_22, seq_temp_23, seq_temp_24, seq_temp_25, seq_temp_26,
               seq_temp_27, seq_temp_28, seq_temp_29, seq_temp_30, target_transition_rate, target_vacuum_pressure]
        for (k, v) in zip(key, val):
            if v is None or '':
                config.set('Tvac_cycling_program', k, '')
            else:
                config.set('Tvac_cycling_program', k, str(v))
        ramp_rate = round(float(int(target_transition_rate) / 10), 1)
        config.set('Tvac_cycling_program', 'ramp_rate', str(ramp_rate))
        with open(path, 'w') as config_file:
            config.write(config_file)
        return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                         children=['success'])]
    else:
        return [
            html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", }, children=[''])]


# Test plan lock button

@app.callback([Output('Maximum_Temp', 'disabled'), Output('Minimum_Temp', 'disabled'),
               Output('Target_transition_rate', 'disabled'), Output('Target_vacuum_pressure', 'disabled'),
               Output('Test_plan_write', 'disabled'), Output('No_cycles', 'disabled'),
               Output('dwell_write', 'disabled'), Output('No_of_dwells', 'disabled'),
               Output('seq_durn_1', 'disabled'), Output('seq_durn_2', 'disabled'), Output('seq_durn_3', 'disabled'),
               Output('seq_durn_4', 'disabled'), Output('seq_durn_5', 'disabled'), Output('seq_durn_6', 'disabled'),
               Output('seq_durn_7', 'disabled'), Output('seq_durn_8', 'disabled'), Output('seq_durn_9', 'disabled'),
               Output('seq_durn_10', 'disabled'), Output('seq_durn_11', 'disabled'), Output('seq_durn_12', 'disabled'),
               Output('seq_durn_13', 'disabled'), Output('seq_durn_14', 'disabled'), Output('seq_durn_15', 'disabled'),
               Output('seq_durn_16', 'disabled'), Output('seq_durn_17', 'disabled'), Output('seq_durn_18', 'disabled'),
               Output('seq_durn_19', 'disabled'), Output('seq_durn_20', 'disabled'), Output('seq_durn_21', 'disabled'),
               Output('seq_durn_22', 'disabled'), Output('seq_durn_23', 'disabled'), Output('seq_durn_24', 'disabled'),
               Output('seq_durn_25', 'disabled'), Output('seq_durn_26', 'disabled'), Output('seq_durn_27', 'disabled'),
               Output('seq_durn_28', 'disabled'), Output('seq_durn_29', 'disabled'), Output('seq_durn_30', 'disabled'),
               Output('seq_Temp_1', 'disabled'), Output('seq_Temp_2', 'disabled'), Output('seq_Temp_3', 'disabled'),
               Output('seq_Temp_4', 'disabled'), Output('seq_Temp_5', 'disabled'), Output('seq_Temp_6', 'disabled'),
               Output('seq_Temp_7', 'disabled'), Output('seq_Temp_8', 'disabled'), Output('seq_Temp_9', 'disabled'),
               Output('seq_Temp_10', 'disabled'), Output('seq_Temp_11', 'disabled'), Output('seq_Temp_12', 'disabled'),
               Output('seq_Temp_13', 'disabled'), Output('seq_Temp_14', 'disabled'), Output('seq_Temp_15', 'disabled'),
               Output('seq_Temp_16', 'disabled'), Output('seq_Temp_17', 'disabled'), Output('seq_Temp_18', 'disabled'),
               Output('seq_Temp_19', 'disabled'), Output('seq_Temp_20', 'disabled'), Output('seq_Temp_21', 'disabled'),
               Output('seq_Temp_22', 'disabled'), Output('seq_Temp_23', 'disabled'), Output('seq_Temp_24', 'disabled'),
               Output('seq_Temp_25', 'disabled'), Output('seq_Temp_26', 'disabled'), Output('seq_Temp_27', 'disabled'),
               Output('seq_Temp_28', 'disabled'), Output('seq_Temp_29', 'disabled'), Output('seq_Temp_30', 'disabled')],
              [Input('No_of_dwells', 'value'), Input('dwell_write', 'n_clicks'), Input('Test_plan_lock', 'on')],
              prevent_initial_call=True, )
def Dwell_apply(No_of_dwells, n, lock):
    if n is None:
        raise PreventUpdate
    if lock is False:
        if "dwell_write" == ctx.triggered_id:
            if No_of_dwells is None or No_of_dwells == str(''):
                config.set('Tvac_cycling_program', 'No_of_dwells', '0')
            else:
                config.set('Tvac_cycling_program', 'No_of_dwells', No_of_dwells)
            with open(path, 'w') as config_file:
                config.write(config_file)
            if config.get('Tvac_cycling_program', 'No_of_dwells') == '':
                return False, False, False, False, False, False, False, False, True, True, True, True, True, True, True, True, True, \
                    True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
                    True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
                    True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
                    True, True, True

            else:
                no = int(config.get('Tvac_cycling_program', 'No_of_dwells'))
                seq_durn = []
                del seq_durn[:]
                seq_temp = []
                del seq_temp[:]
                for i in range(0, 30):
                    if i < no:
                        seq_durn.append(False)
                        seq_temp.append(False)
                    else:
                        seq_durn.append(True)
                        seq_temp.append(True)
                return False, False, False, False, False, False, False, False, seq_durn[0], seq_durn[1], seq_durn[2], \
                    seq_durn[3], seq_durn[4], seq_durn[5], seq_durn[6], seq_durn[7], seq_durn[8], seq_durn[9], \
                    seq_durn[10], seq_durn[11], seq_durn[12], seq_durn[13], seq_durn[14], seq_durn[15], seq_durn[16], \
                    seq_durn[17], seq_durn[18], seq_durn[19], seq_durn[20], seq_durn[21], seq_durn[22], seq_durn[23], \
                    seq_durn[24], seq_durn[25], seq_durn[26], seq_durn[27], seq_durn[28], seq_durn[29], seq_temp[0], \
                    seq_temp[1], seq_temp[2], seq_temp[3], seq_temp[4], seq_temp[5], seq_temp[6], seq_temp[7], \
                    seq_temp[8], seq_temp[9], seq_temp[10], seq_temp[11], seq_temp[12], seq_temp[13], seq_temp[14], \
                    seq_temp[15], seq_temp[16], seq_temp[17], seq_temp[18], seq_temp[19], seq_temp[20], seq_temp[21], \
                    seq_temp[22], seq_temp[23], seq_temp[24], seq_temp[25], seq_temp[26], seq_temp[27], seq_temp[28], \
                    seq_temp[29]
        else:
            return False, False, False, False, False, False, False, False, True, True, True, True, True, True, True, \
                True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
                True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
                True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
                True, True
    else:
        return True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
            True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
            True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, \
            True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True


@app.callback([Output('test_plan_clear_indicator', 'children')],
              [Input('test_plan_clear', 'n_clicks')],
              prevent_initial_call=True, )
def test_plan_clear(n):
    if n is None:
        raise PreventUpdate
    if "test_plan_clear" == ctx.triggered_id:
        config.set('Tvac_cycling_program', 'maximum_temperature', '')
        config.set('Tvac_cycling_program', 'minimum_temperature', '')
        config.set('Tvac_cycling_program', 'no_of_dwells', '')
        config.set('Tvac_cycling_program', 'number_of_cycles', '')
        for i in range(1, 31):
            config.set('Tvac_cycling_program', 'seq_durn_{}'.format(i), '')
            config.set('Tvac_cycling_program', 'seq_temp_{}'.format(i), '')
        config.set('Tvac_cycling_program', 'target_transition_rate', '')
        config.set('Tvac_cycling_program', 'target_vacuum_pressure', '')
        with open(path, 'w') as config_file:
            config.write(config_file)
        return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                         children=['success'])]


@app.callback([Output('Clear_indicator', 'children')],
              [Input('Main_clear', 'submit_n_clicks')],
              prevent_initial_call=True, )
def Main_clear(n):
    if n is None:
        raise PreventUpdate
    if "Main_clear" == ctx.triggered_id:
        config.set('Tvac_Login', 'user_name', ''),
        config.set('Tvac_Main', 'project_name', ''), config.set('Tvac_Main', 'dut', '')
        config.set('Tvac_Main', 'dut_qty', ''), config.set('Tvac_Main', 'dut_ids', '')
        config.set('Tvac_Main', 'dut_id1', ''), config.set('Tvac_Main', 'dut_id2', '')
        config.set('Tvac_Main', 'dut_id3', ''), config.set('Tvac_Main', 'dut_id4', '')
        config.set('Tvac_Main', 'start_date', ''), config.set('Tvac_Main', 'expected_end_date', '')
        config.set('Tvac_Main', 'start_time', ''), config.set('Tvac_Main', 'expected_end_time', '')
        config.set('Tvac_Main', 'tab_three_description', '')
        for i in range(3, 18):
            config.set('Tvac_Sensor_slots_NAME', 't_{}'.format(i), '')
            config.set('Tvac_Sensor_slots_STATE', 't_{}'.format(i), ''),
            config.set('Tvac_Sensor_slots_units', 't_{}'.format(i), ''),
            config.set('Tvac_Sensor_slots_NAME_style', 't_{}'.format(i), 'disable_style')
            config.set('Tvac_Sensor_slots_NAME_value_style', 't_{}'.format(i), 'disable_style')
        config.set('Tvac_cycling_program', 'maximum_temperature', '')
        config.set('Tvac_cycling_program', 'minimum_temperature', '')
        config.set('Tvac_cycling_program', 'no_of_dwells', '')
        config.set('Tvac_cycling_program', 'number_of_cycles', '')
        for i in range(1, 31):
            config.set('Tvac_cycling_program', 'seq_durn_{}'.format(i), '')
            config.set('Tvac_cycling_program', 'seq_temp_{}'.format(i), '')
        config.set('Tvac_cycling_program', 'target_transition_rate', '')
        config.set('Tvac_cycling_program', 'target_vacuum_pressure', '')
        config.set('Tvac_cycling_program', 'time_points_target_plot', '')
        config.set('Tvac_cycling_program', 'temp_points_target_plot', '')
        config.set('Tvac_buttons_state', 'project_input_lock', '')
        config.set('Tvac_buttons_state', 'test_plan_lock', '')
        config.set('Tvac_buttons_state', 'sensor_settings_lock', '')
        config.set('Tvac_buttons_state', 'main_lock', 'False')
        config.set('Tvac_buttons_state', 'start', 'False')
        config.set('Tvac_buttons_state', 'stop', 'True')
        with open(path, 'w') as config_file:
            config.write(config_file)
        return [html.Div(style={"backgroundColor": "black", "textAlign": "center", 'color': "lightgreen", },
                         children=['success'])]


# pop up display callback
@app.callback(
    Output('pop-up-container', 'children'),
    [Input('open-button', 'n_clicks')]
)
def update_popup_test_plan(n_clicks):
    if n_clicks is not None:
        fig = go.Figure()
        error_list = []
        error_list.clear()
        error_code = False

        # Create your graph figure based on the button clicks
        dwell_temp = []
        dwell_duration = []
        temp_points = []
        date_time = str()
        ttr = round(float(), 2)
        NOD = int()
        try:
            x = int(config.get('Tvac_cycling_program', 'maximum_temperature'))
            maximum_temp = [x for _ in range(0, len(temp_points))]
        except Exception as error:
            error_code = True
            error_list.append('-->Maximum temperature error [Input type int] : ' + str(error))
        try:
            x = int(config.get('Tvac_cycling_program', 'minimum_temperature'))
            minimum_temp = [x for _ in range(0, len(temp_points))]
        except Exception as error:
            error_code = True
            error_list.append('-->Minimum temperature error [Input type int] : ' + str(error))
        try:
            NOD = int(config.get('Tvac_cycling_program', 'number_of_dwells'))
        except Exception as error:
            error_code = True
            error_list.append('-->NO. of dwell error [Input type int must be greater than 0] : ' + str(error))
        if NOD > 0:
            try:
                dwell_temp.clear()
                dwell_temp = [int(config.get('Tvac_cycling_program', 'seq_temp_' + str(i)))
                              for i in range(1, 1 + NOD)]
            except Exception as error:
                error_code = True
                error_list.append('-->Dwell temperature input error : ' + str(error))

            try:
                dwell_duration.clear()
                dwell_duration = [int(config.get('Tvac_cycling_program', 'seq_durn_' + str(i)))
                                  for i in range(1, 1 + int(config.get('Tvac_cycling_program', 'number_of_dwells')))]
            except Exception as error:
                error_code = True
                error_list.append('-->Dwell duration error : ' + str(error))

            try:
                ttr = float(config.get('Tvac_cycling_program', 'target_transition_rate'))
            except Exception as error:
                error_code = True
                error_list.append('-->Transition rate error [Input is Float] : ' + str(error))

            for temp_value in dwell_temp:
                temp_points.append(temp_value)
                temp_points.append(temp_value)
            try:
                date_time = config.get('Tvac_Main', 'start_date').split('/') + config.get('Tvac_Main',
                                                                                          'start_time').split(
                    ':')
            except Exception as error:
                error_code = True
                error_list.append('-->start date time error  : ' + str(error))

            date_time_start = dt.datetime(int(date_time[2]), int(date_time[1]), int(date_time[0]),
                                          int(date_time[3]), int(date_time[4]), )
        else:
            error_code = True

        if error_code is True:
            fig.data = []
            for error, i in zip(error_list, range(0, len(error_list))):
                fig.add_annotation(
                    text=str(error),
                    x=2.5,
                    y=len(error_list) - i,
                    showarrow=False,
                    font=dict(
                        size=15,
                        color='green'
                    )
                )
            fig.update_layout(
                title='Error',
                xaxis_visible=False,
                yaxis_visible=False,
                font_color='red',
            )
        else:
            difference_points = []
            curr = [0, 0]
            time_points = [date_time_start]
            j = 0
            for i in range(0, len(temp_points) - 1):
                if temp_points[i + 1] - temp_points[i] == 0:
                    d = dwell_duration[j]
                    difference_points.append(d)
                    time_change = dt.timedelta(minutes=d)
                    T = time_points[-1] + time_change
                    time_points.append(T)
                    curr.append(0)
                    j = j + 1
                elif temp_points[i + 1] - temp_points[i] < 0:
                    d = (temp_points[i + 1] - temp_points[i]) / (-1 * ttr)
                    time_change = dt.timedelta(minutes=d)
                    difference_points.append(d)
                    T = time_points[-1] + time_change
                    time_points.append(T)
                    curr.append(-1)
                else:
                    d = (temp_points[i + 1] - temp_points[i]) / ttr
                    difference_points.append(d)
                    time_change = dt.timedelta(minutes=d)
                    T = time_points[-1] + time_change
                    time_points.append(T)
                    curr.append(1)

            config.set('Tvac_cycling_program', 'time_points_target_plot', ', '.join(map(str, time_points)))
            config.set('Tvac_cycling_program', 'temp_points_target_plot', ', '.join(map(str, temp_points)))
            with open(path, 'w') as config_file:
                config.write(config_file)
            curr.append(0)

            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=temp_points,
                    mode="lines+markers",
                    line={"color": "black", "width": 4, }
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=[maximum_temp for _ in range(0, len(temp_points))],
                    mode="lines",
                    line={"color": "red", "width": 1, 'dash': 'dot'}
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=minimum_temp,
                    mode="lines",
                    line={"color": "red", "width": 1, 'dash': 'dot'}
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=[0 for _ in range(0, len(temp_points))],
                    mode="lines",
                    line={"color": "black", "width": 1, 'dash': 'dot'}
                )
            )
            s = -1
            for i in range(0, len(temp_points)):
                if curr[i + 1] == 1:
                    level = 80
                elif curr[i + 1] == -1:
                    level = -80
                else:
                    if curr[i + 2] == 1:
                        level = -80
                        s = 1
                    elif curr[i + 2] == -1:
                        level = 80
                        s = -1
                    else:
                        level = s * 80

                fig.add_annotation(
                    x=time_points[i],
                    y=temp_points[i],
                    text=str(time_points[i].strftime("%y/%m/%d %H:%M")),
                    showarrow=False,
                    arrowside='start',
                    arrowcolor='#232222',
                    align='right',
                    textangle=-90,
                    yanchor='middle',
                    xanchor='center',
                    yshift=level,
                    font=dict(color='black', size=15))
            for i in range(0, len(temp_points) - 1):
                if temp_points[i + 1] == temp_points[i]:
                    le = 0
                else:
                    le = 35
                fig.add_annotation(
                    x=time_points[i] + dt.timedelta(minutes=difference_points[i] / 2),
                    y=(temp_points[i + 1] + temp_points[i]) / 2,
                    text=str(int(difference_points[i] / 60)) + ':' + str(int(difference_points[i] % 60)),
                    showarrow=False,
                    arrowside='start',
                    arrowcolor='white',
                    textangle=0,
                    yanchor='bottom',
                    xanchor='center',
                    yshift=0,
                    xshift=le,
                    font=dict(color='red', size=15)
                )
            fig.update_layout(
                plot_bgcolor='white',
                paper_bgcolor='white',
                font_color='black',
                title_text=config.get('Tvac_Main', 'project_name'),
                showlegend=False,
            )
            fig.update_yaxes(title_text='Degree °C', range=[-150, 150], nticks=20, gridcolor='white')
            fig.update_xaxes(title_text='time  sec', )

        return dbc.Modal([
            dbc.ModalHeader('Debug'),
            dbc.ModalBody([
                dbc.Row(
                    children=[
                        dbc.Col(
                            dbc.Button(
                                children=[html.Span('Download', style={'color': 'black'})],
                                id='download_plan',
                                n_clicks=None,
                                outline=False,
                                color="warning",
                                className='btn btn-success btn-rounded',
                                style={
                                    'font-size': '15px',
                                    'width': '140px',
                                    'height': '5vh',
                                    'margin-bottom': '2vh'
                                },
                            ),
                        ),
                        dbc.Col(
                            children=[
                                dcc.Download(id="download-plan"),
                            ]
                        )
                    ]

                ),
                dcc.Graph(figure=fig, id='popup-graph')
            ]),
        ],
            id='modal',
            is_open=True,
            size='lg',
            centered=True
        )
    else:
        return []


# call back for test-plan download

@app.callback([Output('download-plan', 'data'), ],
              [Input('download_plan', 'n_clicks'), Input('popup-graph', 'figure')], prevent_initial_call=True, )
def test_download_plan(n, figure):
    if n is None:
        raise PreventUpdate
    if "download_plan" == ctx.triggered_id:
        fig = go.Figure(figure)
        fig.write_html("images/fig1.html")
        download_figure = fig_to_data(go.Figure(fig), filename=f"{config.get('Tvac_Main', 'project_name')}.html")
    return [download_figure]


def fig_to_data(fig: go.Figure, filename) -> dict:
    buffer = io.StringIO()
    fig.write_html(buffer)
    html_bytes = buffer.getvalue().encode()
    content = b64encode(html_bytes).decode()
    return {
        "base64": True,
        "content": content,
        "type": "text/html",
        "filename": filename
    }


@app.callback([Output("chiller_live_plot", 'figure')],
              [Input('Update-graph', 'n_clicks')],
              [State("chiller_live_plot", 'figure')], prevent_initial_call=True)
def chiller_graph_lock(lock, fig):
    if lock is None:
        raise PreventUpdate
    if "Update-graph" == ctx.triggered_id:
        fig['data'] = []
        fig = go.Figure(fig)
        try:
            date_time = config.get('Tvac_Main', 'start_date').split('/') + config.get('Tvac_Main', 'start_time').split(
                ':')
            date_time_start = dt.datetime(int(date_time[2]), int(date_time[1]), int(date_time[0]),
                                          int(date_time[3]), int(date_time[4]), )

            fig.add_trace(
                go.Scatter(
                    name='set temp',
                    mode="lines",
                    line={"color": "red", "width": 2, 'dash': 'dot'},
                    x=[date_time_start],
                    y=[0],
                    showlegend=True,
                )
            )
            fig.add_trace(
                go.Scatter(
                    name='cur temp',
                    mode="lines",
                    line={"color": "yellow", "width": 2, 'dash': 'solid'},
                    x=[date_time_start],
                    y=[0],
                    showlegend=True,
                )
            )
            return [fig]
        except Exception as error:
            print(error)
            return [fig]
    else:
        raise PreventUpdate


# call back for live plot data
@app.callback([Output("live_plot", 'figure'), Output('Update-graph-indicator', 'children')],
              [Input('Update-graph', 'n_clicks')],
              [State("live_plot", 'figure')], prevent_initial_call=True)
def sensor_live_plot(n, fig):
    if n is None:
        raise PreventUpdate
    if "Update-graph" == ctx.triggered_id:
        fig['data'] = []
        fig = go.Figure(fig)
        try:
            date_time = config.get('Tvac_Main', 'start_date').split('/') + config.get('Tvac_Main', 'start_time').split(
                ':')
            date_time_start = dt.datetime(int(date_time[2]), int(date_time[1]), int(date_time[0]),
                                          int(date_time[3]), int(date_time[4]), )

            date = config.get('Tvac_cycling_program', 'time_points_target_plot').split(',')
            date_sorted = re.split('[-: ]', date[0]) + re.split('[-: ]', date[-1])
            end_date = dt.datetime(int(date_sorted[-6]), int(date_sorted[-5]),
                                   int(date_sorted[-4]), int(date_sorted[-3]), int(date_sorted[-2]),
                                   int(date_sorted[-1]))
            extend_time = (dt.datetime(int(date_sorted[-6]), int(date_sorted[-5]),
                                       int(date_sorted[-4]), int(date_sorted[-3]), int(date_sorted[-2]),
                                       int(date_sorted[-1])) - dt.datetime(int(date_sorted[0]), int(date_sorted[1]),
                                                                           int(date_sorted[2]), int(date_sorted[3]),
                                                                           int(date_sorted[4]),
                                                                           int(date_sorted[5]))).total_seconds()

            time_points = config.get('Tvac_cycling_program', 'time_points_target_plot').split(',')
            time_points.append(str(end_date + dt.timedelta(minutes=int(extend_time * 0.2) / 60)))

            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=[int(config.get('Tvac_cycling_program', 'maximum_temperature'))
                       for _ in range(0, 1 + (2 * int(config.get('Tvac_cycling_program', 'number_of_dwells'))))],
                    name="maximum limit",
                    mode="lines",
                    line={"color": "red", "width": 2, 'dash': 'dot'},
                    yaxis='y1',
                    showlegend=False,
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=[int(config.get('Tvac_cycling_program', 'minimum_temperature'))
                       for _ in range(0, 1 + (2 * int(config.get('Tvac_cycling_program', 'number_of_dwells'))))],
                    name="minimum limit",
                    mode="lines",
                    line={"color": "#016DFF", "width": 2, 'dash': 'dot'},
                    yaxis='y1',
                    showlegend=False,
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=config.get('Tvac_cycling_program', 'time_points_target_plot').split(','),
                    y=config.get('Tvac_cycling_program', 'temp_points_target_plot').split(','),
                    name="Target_plot",
                    mode="lines",
                    line={"color": "White", 'dash': 'dot', "width": 1},
                    yaxis='y1',
                    visible='legendonly',
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=[date_time_start],
                    y=[int(config.get('chiller_properties', 'initial_temp'))],
                    name='set_temp',
                    mode="lines",
                    line={"color": 'red', "width": 1, 'dash': 'dot', },
                    yaxis='y1',
                    visible='legendonly',
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=[date_time_start],
                    y=[int(config.get('chiller_properties', 'initial_temp'))],
                    name='cur_temp',
                    mode="lines",
                    line={"color": 'gold', "width": 1, },
                    yaxis='y1',
                    visible='legendonly',
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=[date_time_start],
                    y=[0],
                    name="P_1",
                    mode="lines",
                    line={"color": "#C6B83B", "width": 1, },
                    yaxis='y2',
                    visible='legendonly',
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=[date_time_start],
                    y=[0],
                    name="P_2",
                    mode="lines",
                    line={"color": "#68C12B", "width": 1, },
                    yaxis='y2',
                    visible='legendonly',
                ),
            )
            fig.add_trace(
                go.Scatter(
                    x=[date_time_start],
                    y=[0],
                    name="P_3",
                    mode="lines",
                    line={"color": "#08610C", "width": 1, },
                    yaxis='y2',
                    visible='legendonly',
                ),
            )
            temp_no = int(config.get('Tvac_Sensor_Selected', 'temp'))
            sel = config.get('Tvac_Sensor_Selected', 'selected').split(',')
            color_temp = ['aqua', 'blue', 'aqua', 'blue', 'fuchsia', 'gray', 'green', 'lime', 'maroon', 'navy', 'olive',
                          'purple', 'red', 'silver', 'teal', 'white', 'yellow']
            for i in range(0, temp_no):
                fig.add_trace(
                    go.Scatter(
                        x=[date_time_start],
                        y=[int(config.get('chiller_properties', 'initial_temp'))],
                        name=config.get('Tvac_Sensor_slots_NAME', 't_' + sel[i][1:]),
                        mode="lines",
                        line={"color": color_temp[i], "width": 1, },
                        yaxis='y1',
                        visible='legendonly',
                    ),
                )
            return [fig, 'success']

        except Exception as error:
            print(error)
            return [fig, 'error']


app.scripts.config.serve_locally = True
server = app.server

if __name__ == '__main__':
    # noinspection PyTypeChecker
    # DASH['lan_server'] = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # get instance
    # look closely. The bind() function takes tuple as argument
    # DASH['lan_server'].bind((DASH['lan_conn']['host'], DASH['lan_conn']['port']))
    app.run_server(host='0.0.0.0', port=8050, debug=True, use_reloader=False, )  # use_reloader=False,
    # DASH['lan_server'].close()
    DASH['database_conn']['engine'].dispose()
    print("done")
