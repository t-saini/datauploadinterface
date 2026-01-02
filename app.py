from dash import Dash, html, dcc, callback, Output, Input, State, ctx, no_update
from pathlib import Path
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
import threading
import logging
from upload_headers import create_dropdown_options, create_upload_field, create_file_handle
from utils import setup_logger
import time

#----- The following space can be reserved for global variables, preparing workers for parsing, etc etc -------

PROPER_EXTENSIONS = [".csv", ".xlsx"]
logger, log_buffer = setup_logger()

def upload_to_database_one(filename, location):
    logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S')
    logging.info(f"Contents from {filename} will be uploaded to {location}")
    for i in range(120):
        logging.info(f"Parsing Line {i+1}")
        time.sleep(1)
    logging.info("Job Complete.")
    return 1

#------------

app = Dash(external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.BOOTSTRAP])

app.layout = [
    html.Br(),
    html.Div(children=[
        dbc.Stack(
            [   create_dropdown_options("upload-to", ['Database 1', 'Database 2', 'Database3'], "Select destination database", 300),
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
            dcc.Interval(id="updater", interval=1000)
    ])
]

#---- Callbacks begin here ------

@app.callback(
    Output('terminal-output', 'children'),
    Input('updater', 'n_intervals')
)
def update_terminal_display(n):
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

@app.callback(Output('start-upload', 'disabled'),
          Input('start-upload', 'n_clicks'),
          State('upload-to', 'value'),
          State('upload-data', 'filename'),
          prevent_initial_call=True)
def run_upload(upload_click, location, filename, approved_extensions = PROPER_EXTENSIONS):
    if (location is None) or (filename is None):
        log_buffer.append("ERROR: Ensure filename and location are specified!")
        return no_update
    file_ext = str(Path(filename).suffix).lower()
    if file_ext not in approved_extensions:
        log_buffer.append(f"Submited file ends in {file_ext} only {', '.join(approved_extensions)} are allowed.")
        return no_update
    job_thread = threading.Thread(target=upload_to_database_one, args=(filename, location), daemon=True)
    job_thread.start()
    return True

if __name__ == '__main__':
    app.run(debug=True)
