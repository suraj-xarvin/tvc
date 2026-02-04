#! /venv python3
__author__ = "Girisha BB"

__version__ = "2.0"
__maintainer__ = "Girisha BB"
__email__ = "girish.bb@starops.in"
__status__ = "Production"

# -----------------------------------------------------------------------------------------------
from dash  import Dash
import dash_bootstrap_components as dbc
from flask import Flask

#  Dash app
external_stylesheets = [
    dbc.themes.DARKLY,
    dbc.icons.FONT_AWESOME
]

app = Dash(update_title='TVAC....', server=Flask("StarOps", ), name='StarOps TVAC',
           external_stylesheets=external_stylesheets,
           suppress_callback_exceptions=True,
           title='StarOps', url_base_pathname='/StarOps/',
           prevent_initial_callbacks=True,)
