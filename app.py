from dash import Dash, html, dcc, callback, Output, Input, State, ctx, no_update
from pathlib import Path
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
import threading
from queue import Queue
import logging
from fictiousfunctions import (upload_action)
from upload_headers import create_dropdown_options, create_upload_field, create_file_handle
from utils import setup_logger
import time

#----- The following space can be reserved for global variables, triggering logging set up, etc etc -------

LOGGER, LOG_BUFFER = setup_logger()
UPLOAD_LOCATIONS = ['Database 1', 'Database 2', 'Database 3']

#------------

app = Dash(external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.BOOTSTRAP])

app.layout = [
    html.Br(),
    html.Div(children=[
        dbc.Stack(
            [   create_dropdown_options("upload-to", UPLOAD_LOCATIONS, "Select destination database", 300),
                create_upload_field("upload-data", button_text="Select File"),
                dbc.Button(["Upload Data ", html.I(className="bi bi-cloud-upload-fill")], id="start-upload", color="success", outline=True)
                ], 
                direction="horizontal", gap=3
             ),
        ]
    ),
    html.Br(),
    html.Div(children=[
        dbc.Stack(
            html.Div(
                dbc.Card(
                    [
                        dbc.CardHeader("System Terminal"),
                        dbc.CardBody(
                            children="Waiting for logs...",
                            id="terminal-output",
                            style={
                                "height": "400px",
                                "overflowY": "scroll",
                                "whiteSpace": "pre-wrap",
                                "fontSize": "0.9rem"
                            }
                        )
                    ],
                    className="h-100"
                )
            ),direction="vertical",gap=3),
            dcc.Interval(id="updater", interval=1000, disabled=False)
    ])
]

#---- Callbacks begin here ------

@app.callback(
    Output('terminal-output', 'children'),
    Input('updater', 'n_intervals')
)
def update_terminal_display(n, log_buffer = LOG_BUFFER):
    if not log_buffer:
        return "Waiting for logs..."
    return "\n".join(log_buffer)

@app.callback(Output('upload-data', 'children'),
          Input('upload-data', 'filename'),
          prevent_initial_call=True)
def update_upload_field(filename):
    if (filename is None):
        default = create_upload_field("upload-data", button_text="Select File")
        return default
    return create_file_handle(filename)

@app.callback(
        Output('start-upload', 'disabled'),
        Input('start-upload', 'n_clicks'),
        State('upload-to', 'value'),
        State('upload-data', 'filename'),
        prevent_initial_call=True)
def run_upload(upload_click, location, filename, 
               log_buffer = LOG_BUFFER):
    log_buffer.clear()
    if (location is None) or (filename is None):
        log_buffer.append("ERROR: Ensure filename and location are specified!")
        return no_update
    result_queue = Queue()
    job_thread = threading.Thread(target=upload_action, args=(filename, location, log_buffer), daemon=True)
    job_thread.start()
    success_state = result_queue.get()
    if not success_state:
        return no_update
    return True


if __name__ == '__main__':
    app.run(debug=True)
