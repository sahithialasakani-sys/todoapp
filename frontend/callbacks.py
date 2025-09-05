from dash import Input, Output, State, html, dcc, no_update, ALL
import requests

API = "http://localhost:8000"

def row(task):
    tid = task["id"]
    style = {"display":"flex","gap":"8px","alignItems":"center","padding":"6px 0"}
    title_style = {"textDecoration": "line-through" if task["done"] else "none"}
    return html.Div([
        dcc.Checklist(options=[{"label":"","value":"x"}], value=["x"] if task["done"] else [], id={"type":"done","tid":tid}, style={"width":"24px"}),
        html.Div(task["title"], style=title_style),
        html.Button("Delete", id={"type":"del","tid":tid}, n_clicks=0, style={"marginLeft":"auto"}),
    ], style=style)

def register_callbacks(app):
    @app.callback(
        Output("list-container","children"),
        Input("poll","n_intervals"),
        prevent_initial_call=False,
    )
    def refresh(_):
        try:
            r = requests.get(f"{API}/api/tasks", timeout=5)
            tasks = r.json()
            return [row(t) for t in tasks]
        except Exception:
            return [html.Div("Backend not reachable", style={"color":"crimson"})]

    @app.callback(
        Output("task-input","value"),
        Input("add-btn","n_clicks"),
        State("task-input","value"),
        prevent_initial_call=True,
    )
    def add(n, val):
        if not val:
            return no_update
        try:
            requests.post(f"{API}/api/tasks", json={"title": val}, timeout=5)
        except Exception:
            pass
        return ""

    @app.callback(
        Output({"type":"done","tid":0},"options"),
        Input({"type":"done","tid":ALL},"value"),
        State({"type":"done","tid":ALL},"id"),
        prevent_initial_call=True,
    )
    def toggle(_, ids):
        import json
        from dash._callback_context import context_value
        ctx = context_value()
        try:
            prop_id = json.loads(ctx.triggered_inputs_grouping)[0][0]["id"]
            tid = prop_id["tid"]
            requests.patch(f"{API}/api/tasks/{tid}", timeout=5)
        except Exception:
            pass
        return no_update

    @app.callback(
        Output({"type":"del","tid":0},"children"),
        Input({"type":"del","tid":ALL},"n_clicks"),
        State({"type":"del","tid":ALL},"id"),
        prevent_initial_call=True,
    )
    def delete(btns, ids):
        import json
        from dash._callback_context import context_value
        ctx = context_value()
        try:
            prop_id = json.loads(ctx.triggered_inputs_grouping)[0][0]["id"]
            tid = prop_id["tid"]
            requests.delete(f"{API}/api/tasks/{tid}", timeout=5)
        except Exception:
            pass
        return no_update
