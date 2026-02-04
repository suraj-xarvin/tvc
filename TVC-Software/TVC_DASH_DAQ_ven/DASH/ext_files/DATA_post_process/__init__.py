import os
import plotly.express as px
import plotly.offline as offline
import pandas as pd
import plotly.graph_objs as go
import datetime as dt
from plotly.subplots import make_subplots
from configparser import ConfigParser
import psycopg2
import csv
import shutil

# Establish a connection to the PostgresSQL database
conn = psycopg2.connect(
    host="10.10.5.59",
    port="5432",
    database="TVC_logs",
    user="postgres",
    password="admin123"
)
cursor = conn.cursor()
# getting the directory path of Test_data
current_directory = os.getcwd() + '/Test_data'

ini_path = os.path.abspath(os.path.join(current_directory, os.pardir, os.pardir, os.pardir)) + '/dash_plotly.ini'
print(ini_path)

config = ConfigParser()
config.read(ini_path)

current_exe_directory = current_directory + '/' + str(config.get('Tvac_Main', 'project_name'))
print(current_exe_directory)
try:
    if not os.path.exists(current_directory + '/' + str(config.get('Tvac_Main', 'project_name'))):
        os.makedirs(current_directory + '/' + str(config.get('Tvac_Main', 'project_name')))
    # creating the directory for plots
    try:
        os.makedirs(current_exe_directory + '/Plots')
        # creating the directory for raw files
        os.makedirs(current_exe_directory + '/Raw_data')

        # creating the directory for target plot
        os.makedirs(current_exe_directory + '/Target_plot')

        # creating the directory for config file
        os.makedirs(current_exe_directory + '/config')

        # getting the raw files from the database
    except Exception as error:
        print(error)

    sensor_table = str(config.get('Tvac_created_database_tables', 'tvac_sensor_database_table'))
    chiller_table = str(config.get('Tvac_created_database_tables', 'chiller_temp_database_table'))
    sensor_table_path = current_exe_directory + '/Raw_data/' + sensor_table
    chiller_table_path = current_exe_directory + '/Raw_data/' + chiller_table
    # fetching the sensor data
    query = f"SELECT * FROM {sensor_table}"
    cursor.execute(query)

    rows = cursor.fetchall()

    column_names = [desc[0] for desc in cursor.description]
    with open(sensor_table_path, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(column_names)  # Write column headers
        writer.writerows(rows)  # Write rows of data
    # fetching the chiller data
    query = f"SELECT * FROM {chiller_table}"
    cursor.execute(query)

    rows = cursor.fetchall()

    column_names = [desc[0] for desc in cursor.description]
    with open(chiller_table_path, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(column_names)  # Write column headers
        writer.writerows(rows)  # Write rows of data
    # Close the cursor and connection
    cursor.close()
    conn.close()
    # plotting the sensor data
    df = pd.read_csv(sensor_table_path)

    S = config.get('Tvac_cycling_program', 'time_points_target_plot').split(', ')

    S = [dt.datetime.strptime(date, '%Y-%m-%d %H:%M:%S') for date in S]

    Df = df[
        ['date_time'] + config.get('Tvac_Sensor_Selected', 'select_prime').split(',') + ['set_temp', 'cur_temp']]

    Df = Df.sort_values('date_time')
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    fig.add_trace(go.Scatter(
        x=Df['date_time'],
        y=Df['p1_mbar'],
        yaxis='y2',
        name='p1',
        mode="lines",
        line={"width": 1, },
        visible='legendonly',
    ))

    fig.add_trace(go.Scatter(
        x=Df['date_time'],
        y=Df['p2_mbar'],
        yaxis='y2',
        name='p2',
        mode="lines",
        line={"width": 1, },
        visible='legendonly',
    ))

    fig.add_trace(go.Scatter(
        x=Df['date_time'],
        y=Df['p3_mbar'],
        yaxis='y2',
        name='p3',
        mode="lines",
        line={"width": 1, },
        visible='legendonly',
    ))

    for col in Df.columns[4:]:
        fig.add_trace(go.Scatter(
            x=Df['date_time'],
            y=Df[col],
            yaxis='y1',
            name=col,
            mode="lines",
            line={"width": 1, },
            visible='legendonly',
        ))

    fig.add_trace(go.Scatter(
        x=S,
        y=[int(temp) for temp in config.get('Tvac_cycling_program', 'temp_points_target_plot').split(',')],
        name="target_plot",
        mode="lines",
        yaxis='y1',
        line={"color": "white", "width": 1, 'dash': 'dot'},
        visible='legendonly',
    ))

    fig.update_yaxes(
        title_text="<b>Temperature  °C </b>",
        showgrid=False,
        nticks=30,
        gridcolor='rgba(255,255,255,0.1)',
        showline=True,
        linewidth=2,
        linecolor='#FCBB00',
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor='white',
        # range=[-120, 150]
    )

    fig.update_yaxes(
        title_text="<b>Pressure  mbar</b>",
        showgrid=False,
        secondary_y=True,
        showline=True,
        linewidth=2,
        #minor_tickmode = 'auto',
        nticks=20,
        #minor_nticks=15,
        linecolor='blue',
        tickformat='.1e',
        exponentformat='power',
        showexponent='all',
        zeroline=True,
        zerolinewidth=1,
        zerolinecolor='blue',
        range = list([1e-8, 1e-4]),
        dtick = 0.5e-5,
        tick0 = 1e-8,
        #constrain = "domain",
        #rangemode='tozero',
        #fixedrange = True,
        
        #autorange='1e-8',
        #autorangeoptions_clipmax=1e-4,
        #autorangeoptions_clipmin=1e-8,
        #constraintoward="top",
        #domain = [0,0.5]
    )

    fig.update_xaxes(
        title_text="<b>Time sec <b>",
        linecolor='black',
        showgrid=False,
    )
    fig.update_layout(
        autosize=True,
        plot_bgcolor='#0F0D0D',
        paper_bgcolor='black',
        font_color='white',
        title_text=f"<b> {sensor_table} <b>",
        showlegend=True,
        legend_title_text='',
        legend=dict(
            entrywidth=30,
            orientation="h",
            yanchor='bottom',
            xanchor='left',
            y=1.015,
            x=0,
            font=dict(
                family="Cooper",
                size=15,
                color="white"
            ),
            bgcolor="black",
            bordercolor="rgba(249,249,249,0.1)",
            borderwidth=1,
        ),
        margin=dict(
            l=0,
            r=0,
            b=0,
            pad=10
        ),
    )

    offline.plot(fig, filename=current_exe_directory + '/Plots/' + sensor_table + '.html', auto_open=False)
    fig.show()
    # plotting the chiller data
    Df = pd.read_csv(chiller_table_path)
    Df = Df.sort_values('date_time')
    fig = make_subplots()
    fig.add_trace(go.Scatter(
        x=Df['date_time'],
        y=Df['set_temperature'],
        yaxis='y1',
        name='set_temperature',
        mode="lines",
        line={"width": 1, 'dash': 'dot', 'color': 'red'},
        visible='legendonly',
    ))
    fig.add_trace(go.Scatter(
        x=Df['date_time'],
        y=Df['current_temperature'],
        yaxis='y1',
        name='current_temperature',
        mode="lines",
        line={"width": 1, 'color': 'gold'},
        visible='legendonly',
    ))

    fig.update_yaxes(
        title_text="<b>Temperature  °C </b>",
        showgrid=False,
        nticks=30,
        gridcolor='rgba(255,255,255,0.1)',
        showline=True,
        linewidth=2,
        linecolor='#FCBB00',
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor='white',
        # range=[-120, 150]
    )

    fig.update_xaxes(
        title_text="<b>Time sec <b>",
        linecolor='black',
        showgrid=False,
    )

    fig.update_layout(
        autosize=True,
        plot_bgcolor='#0F0D0D',
        paper_bgcolor='black',
        font_color='white',
        title_text=f"<b> {chiller_table} <b>",
        showlegend=True,
        legend_title_text='',
        legend=dict(
            entrywidth=110,
            orientation="h",
            yanchor='bottom',
            xanchor='left',
            y=1.01,
            x=0.05,
            font=dict(
                family="Cooper",
                size=15,
                color="white"
            ),
            bgcolor="black",
            bordercolor="rgba(249,249,249,0.1)",
            borderwidth=1,
        ),
        margin=dict(
            l=0,
            r=0,
            b=0,
            pad=10
        ),
    )
    
    offline.plot(fig, filename=current_exe_directory + '/Plots/' + chiller_table + '.html', auto_open=False)
    fig.show()
    
    # copying the target plot
    source_file_path = os.path.abspath(
        os.path.join(current_directory, os.pardir, os.pardir)) + '/Target_plot_Initial_dump/' + f"{config.get('Tvac_Main', 'project_name')}.html"

    destination_path = current_exe_directory + '/Target_plot/'
    shutil.copy(source_file_path, destination_path)
    # copying the config
    source_file_path = ini_path
    destination_path = current_exe_directory + '/config/'
    shutil.copy(source_file_path, destination_path)
    print('Successfully done segregation')


except Exception as error:
    # Close the cursor and connection
    cursor.close()
    conn.close()
    print(error)
