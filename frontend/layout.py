from dash import html, dcc

def build_layout():
    return html.Div([
        html.H2("To‑Do (FastAPI + Dash)"),
        html.Div([
            dcc.Input(id="task-input", type="text", placeholder="Add a task", debounce=True),
            html.Button("Add", id="add-btn", n_clicks=0),
        ], style={"display":"flex", "gap":"8px"}),
        html.Div(id="list-container", children=[]),
        dcc.Interval(id="poll", interval=3000, n_intervals=0),
        dcc.Store(id="version"),
    ], style={"maxWidth":"640px", "margin":"40px auto", "fontFamily":"system-ui"})
