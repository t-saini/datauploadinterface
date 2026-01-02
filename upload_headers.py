from dash import Dash, html, dcc
import dash_bootstrap_components as dbc

def create_dropdown_options(field_id:str, option_list:list, placeholder_text:str, width_size:int) -> dcc.Dropdown:
    width_size = str(width_size)+"px"
    dropdown = dcc.Dropdown(id = field_id, options = option_list, placeholder = placeholder_text, style = {'width':width_size})
    return dropdown

def create_upload_field(field_id:str, button_text=None) -> dbc.Stack:
    if button_text is None:
        button_text = "Click to upload file"
    body = html.Div(children=[dcc.Upload(id=field_id, children=[dbc.Button(button_text, color="primary", className="me-1")])])
    field = dbc.Stack([body], direction="horizontal", gap = 1)
    return field

def create_file_handle(filename:str, button_size="md") -> dbc.InputGroup:
    inputgrouptext = dbc.InputGroupText(filename, style={"flex-grow": "1"})
    button = dbc.Button(html.I(className="bi bi-file-earmark-arrow-up"), color="secondary", outline=True)
    file_handle = dbc.InputGroup([inputgrouptext, button], size=button_size)
    return file_handle