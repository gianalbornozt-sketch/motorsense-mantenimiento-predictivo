"""Panel de control del operador en Plotly Dash."""

from __future__ import annotations

import os
import threading
import time

import plotly.graph_objects as go
from dash import Dash, Input, Output, State, dcc, html

from mqtt_client import start_subscriber
from pdm.config import FEATURES, THRESHOLDS
from pdm.forecast import project_reading
from pdm.model import fault_probability, load_or_train, predict_label, predict_proba
from pdm.rules import channel_alerts
from pdm.simulate import run_scenario
from pdm.trend import classify_trend
from state import TelemetryBuffer

THEMES = {
    "dark": {
        "bg": "#0d0f12", "card": "#16191f", "alt": "#1c2028", "border": "#262b36",
        "txt": "#f1f5f9", "muted": "#9ca3af", "line": "#38bdf8",
        "fill": "rgba(56, 189, 248, 0.08)", "shadow": "0 6px 18px rgba(0, 0, 0, 0.28)",
        "steps": ["#132a1c", "#2e220c", "#331416"],
        "colors": {"Normal": "#22c55e", "Warning": "#f59e0b", "Critical": "#ef4444", "Waiting": "#6b7280"},
        "track": "#1a1e26", "knob": "#0d0f12", "sun": "#9ca3af", "moon": "#e2e8f0",
    },
    "light": {
        "bg": "#ece9e2", "card": "#f8f6f1", "alt": "#efece4", "border": "#d6d1c7",
        "txt": "#1e242b", "muted": "#575e66", "line": "#0369a1",
        "fill": "rgba(3, 105, 161, 0.09)", "shadow": "0 3px 12px rgba(30, 36, 43, 0.05)",
        "steps": ["#dcebe1", "#f3e7c9", "#f2d6d4"],
        "colors": {"Normal": "#15803d", "Warning": "#b45309", "Critical": "#b91c1c", "Waiting": "#64748b"},
        "track": "#e6e1d6", "knob": "#faf8f3", "sun": "#b45309", "moon": "#6b7280",
    },
}

CHANNELS = [("temperature", "Temperatura", "°C", 100), ("current", "Corriente", "A", 7), ("vibration", "Vibración", "pulsos", 12)]
ES = {"Normal": "Normal", "Warning": "Advertencia", "Critical": "Crítico", "Waiting": "Esperando"}
CH_ES = {"temperature": "Temperatura", "current": "Corriente", "vibration": "Vibración", "Forecast": "Pronóstico"}
TREND_ES = {"Rising": "Subiendo ↑", "Falling": "Bajando ↓", "Stable": "Estable →"}

DEMO_MODE = os.environ.get("PDM_DEMO") == "1"
SOURCE_LABEL = "Modo Simulación (Demo)" if DEMO_MODE else "Circuito / Broker MQTT"

model = load_or_train()
buffer = TelemetryBuffer()


def _demo_feeder() -> None:
    while True:
        for _, reading in run_scenario():
            from pdm.rules import classify_reading
            buffer.add({**reading, "state": classify_reading(**reading)})
            time.sleep(2)


if DEMO_MODE:
    threading.Thread(target=_demo_feeder, daemon=True).start()
else:
    start_subscriber(buffer)

app = Dash(__name__, title="Panel de Mantenimiento Predictivo")
server = app.server


def theme_switch(mode: str, t: dict):
    is_light = mode == "light"
    knob_style = {"width": "22px", "height": "22px", "borderRadius": "50%", "display": "inline-flex", "alignItems": "center", "justifyContent": "center", "transition": "all 0.25s ease"}
    sun_knob = {**knob_style, "background": t["knob"] if is_light else "transparent", "border": f"1px solid {t['border']}" if is_light else "1px solid transparent", "color": t["sun"]}
    moon_knob = {**knob_style, "background": t["knob"] if not is_light else "transparent", "border": f"1px solid {t['border']}" if not is_light else "1px solid transparent", "color": t["moon"]}
    return html.Button(
        id="theme-toggle", n_clicks=0,
        title="Cambiar a modo oscuro" if is_light else "Cambiar a modo claro",
        style={"width": "62px", "height": "30px", "borderRadius": "999px", "border": f"1px solid {t['border']}", "background": t["track"], "cursor": "pointer", "padding": "3px", "display": "inline-flex", "alignItems": "center", "justifyContent": "space-between", "flexShrink": "0"},
        children=[
            html.Span("☀", style={**sun_knob, "fontSize": "13px"}),
            html.Span("☾", style={**moon_knob, "fontSize": "12px"}),
        ],
    )


def card(t: dict, *children, accent: str | None = None, **style):
    s = {"background": t["card"], "border": f"1px solid {t['border']}", "borderRadius": "12px", "padding": "15px 18px", "boxShadow": t["shadow"], **style}
    if accent:
        s["borderTop"] = f"3px solid {accent}"
    return html.Div(children, style=s)


def lbl(t: dict, text: str):
    return html.Div(text, style={"color": t["muted"], "fontSize": "11px", "fontWeight": 600, "letterSpacing": "1.3px", "textTransform": "uppercase"})


def gauge(t: dict, key, title, unit, vmax, value):
    lim = THRESHOLDS[key]
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=value,
        number={"suffix": f" {unit}", "font": {"color": t["txt"], "size": 25}},
        title={"text": title, "font": {"color": t["txt"], "size": 14}},
        gauge={"axis": {"range": [0, vmax], "tickcolor": t["muted"], "tickfont": {"size": 11}}, "bar": {"color": t["line"], "thickness": 0.22}, "bgcolor": t["alt"], "borderwidth": 1, "bordercolor": t["border"],
               "steps": [{"range": [0, lim["warning"]], "color": t["steps"][0]}, {"range": [lim["warning"], lim["critical"]], "color": t["steps"][1]}, {"range": [lim["critical"], vmax], "color": t["steps"][2]}]},
    ))
    fig.update_layout(height=195, margin=dict(l=22, r=22, t=42, b=8), paper_bgcolor=t["card"], font={"color": t["txt"], "family": "Inter, Segoe UI, sans-serif"})
    return fig


def trend_fig(t: dict, key, title, unit, times, values):
    lim = THRESHOLDS[key]
    fig = go.Figure(go.Scatter(x=times, y=values, mode="lines", line={"color": t["line"], "width": 2.2}, fill="tozeroy", fillcolor=t["fill"]))
    fig.add_hline(y=lim["warning"], line={"color": t["colors"]["Warning"], "dash": "dot", "width": 1.2})
    fig.add_hline(y=lim["critical"], line={"color": t["colors"]["Critical"], "dash": "dot", "width": 1.2})
    fig.update_layout(
        title={"text": f"{title} ({unit})", "font": {"size": 13, "color": t["txt"]}}, height=220, margin=dict(l=42, r=14, t=38, b=32),
        paper_bgcolor=t["card"], plot_bgcolor=t["alt"], font={"color": t["muted"], "size": 11, "family": "Inter, Segoe UI, sans-serif"},
        xaxis={"showgrid": False, "nticks": 4, "linecolor": t["border"]}, yaxis={"gridcolor": t["border"], "zerolinecolor": t["border"]},
    )
    return fig


def prob_bar(t: dict, name, p):
    return html.Div([
        html.Div([html.Span(ES.get(name, name)), html.Span(f"{p * 100:.1f}%", style={"fontWeight": 600})], style={"display": "flex", "justifyContent": "space-between", "fontSize": "13px"}),
        html.Div(html.Div(style={"width": f"{p * 100:.1f}%", "height": "100%", "background": t["colors"][name], "borderRadius": "999px", "transition": "width .5s ease"}),
                 style={"height": "8px", "background": t["alt"], "border": f"1px solid {t['border']}", "borderRadius": "999px", "margin": "5px 0 10px", "overflow": "hidden"}),
    ])


def stat(t: dict, title, value, sub="", color=None):
    c = color or t["txt"]
    return card(t, lbl(t, title), html.Div(value, style={"fontSize": "25px", "fontWeight": 700, "color": c, "margin": "7px 0 3px"}),
                html.Div(sub, style={"color": t["muted"], "fontSize": "12px"}), accent=c if color else t["border"], flex="1", minWidth="175px")


app.layout = html.Div(id="page-root", children=[
    dcc.Store(id="theme-store", data="dark"),
    html.Div(id="header-bar", children=[
        html.Div([
            html.H2("Sistema de Mantenimiento Predictivo", style={"margin": 0, "fontSize": "21px", "fontWeight": 700}),
            html.Span(id="source-badge", children=SOURCE_LABEL),
        ], style={"display": "flex", "alignItems": "center", "gap": "12px", "flexWrap": "wrap"}),
        html.Div(id="link"),
    ]),
    html.Div(id="body"),
    dcc.Interval(id="tick", interval=2000, n_intervals=0),
])


@app.callback(Output("theme-store", "data"), Input("theme-toggle", "n_clicks"), State("theme-store", "data"), prevent_initial_call=True)
def toggle_theme(n_clicks, current):
    return ("light" if current == "dark" else "dark") if n_clicks else (current or "dark")


@app.callback(
    Output("page-root", "style"), Output("header-bar", "style"), Output("source-badge", "style"),
    Output("body", "children"), Output("link", "children"),
    Input("tick", "n_intervals"), Input("theme-store", "data"),
)
def refresh(_, theme_mode):
    t = THEMES[theme_mode if theme_mode in THEMES else "dark"]
    colors = t["colors"]
    row_style = {"display": "flex", "gap": "14px", "flexWrap": "wrap", "marginBottom": "14px"}

    page_style = {"background": t["bg"], "minHeight": "100vh", "color": t["txt"], "fontFamily": "Inter, Segoe UI, sans-serif", "padding": "22px", "transition": "background 0.25s ease, color 0.25s ease"}
    header_style = {"display": "flex", "justifyContent": "space-between", "alignItems": "center", "flexWrap": "wrap", "gap": "10px", "marginBottom": "18px", "paddingBottom": "12px", "borderBottom": f"1px solid {t['border']}"}
    badge_style = {"background": t["alt"], "color": t["line"] if DEMO_MODE else colors["Normal"], "border": f"1px solid {t['border']}", "borderRadius": "999px", "padding": "4px 10px", "fontSize": "11px", "fontWeight": 600}
    link_style = {"color": t["muted"], "fontSize": "13px"}

    snap = buffer.snapshot()
    if not snap["temperature"]:
        return page_style, header_style, badge_style, card(t, html.Div("Esperando la primera lectura del nodo…", style={"color": t["muted"]})), html.Span("● sin datos aún", style=link_style)

    reading = {f: snap[f][-1] for f in FEATURES}
    probs = predict_proba(model, reading)
    state = predict_label(model, reading)
    projected = project_reading(snap)
    future_state = predict_label(model, projected) if projected else "Waiting"
    trend = classify_trend(snap)
    age = time.time() - snap["last_update"]
    alerts = channel_alerts(reading)
    if projected and future_state != "Normal" and state == "Normal":
        alerts.append({"channel": "Forecast", "level": "Warning", "value": 0, "unit": ""})

    def alert_row(a):
        c = colors[a["level"]]
        if a["channel"] == "Forecast":
            text = f"Proyección de {ES.get(future_state, future_state)} en ~20 s - actuar pronto"
        else:
            unit_es = "pulsos" if a["unit"] == "pulses" else a["unit"]
            text = (
                f"{CH_ES.get(a['channel'], a['channel'])} ({ES.get(a['level'], a['level'])}): {a['value']:g} {unit_es}".strip()
                .replace("Current", "Corriente").replace("Temperature", "Temperatura").replace("Vibration", "Vibración").replace("pulses", "pulsos")
            )
        return html.Div("■ " + text, style={"color": c, "fontSize": "13.5px", "fontWeight": 500, "padding": "4px 8px", "marginTop": "6px", "background": t["alt"], "borderRadius": "6px", "borderLeft": f"3px solid {c}"})

    top_accent = colors["Critical"] if any(a["level"] == "Critical" for a in alerts) else (colors["Warning"] if alerts else colors["Normal"])
    alerts_header = html.Div([lbl(t, "Alertas activas"), theme_switch(theme_mode or "dark", t)], style={"display": "flex", "justifyContent": "space-between", "alignItems": "center", "gap": "8px"})
    proj_sub = "requiere 3+ lecturas" if not projected else f"{projected['temperature']:.1f} °C · {projected['current']:.2f} A · {projected['vibration']:.1f} pls"

    body = html.Div([
        html.Div([
            card(t, lbl(t, "Estado de la máquina"),
                 html.Div(ES.get(state, state).upper(), style={"fontSize": "38px", "fontWeight": 800, "color": colors[state], "marginTop": "4px"}),
                 html.Div(f"Estado del firmware: {ES.get(snap['state'][-1], snap['state'][-1])}", style={"color": t["muted"], "fontSize": "12px", "marginTop": "4px"}),
                 accent=colors[state], flex="1", minWidth="260px"),
            card(t, alerts_header,
                 *([alert_row(a) for a in alerts] or [html.Div("Sin alertas activas - operando con normalidad", style={"color": colors["Normal"], "marginTop": "10px", "fontSize": "14px"})]),
                 accent=top_accent, flex="2", minWidth="300px"),
        ], style=row_style),
        html.Div([
            card(t, dcc.Graph(figure=gauge(t, k, tl, u, m, reading[k]), config={"displayModeBar": False}), padding="8px 10px", flex="1", minWidth="245px")
            for k, tl, u, m in CHANNELS
        ], style=row_style),
        html.Div([
            stat(t, "Estado Random Forest", ES.get(state, state), f"P(falla) {fault_probability(probs) * 100:.1f}%", colors[state]),
            stat(t, "Pronóstico (~20 s)", ES.get(future_state, future_state), proj_sub, colors[future_state]),
            stat(t, "Tendencia del sensor", TREND_ES.get(trend, trend), "últimas 5 vs 5 lecturas anteriores", colors["Warning"] if trend == "Rising" else t["txt"]),
            card(t, lbl(t, "Probabilidades de clase"), html.Div([prob_bar(t, c, probs[c]) for c in ("Normal", "Warning", "Critical")], style={"marginTop": "8px"}), accent=t["border"], flex="2", minWidth="260px"),
        ], style=row_style),
        html.Div([
            card(t, dcc.Graph(figure=trend_fig(t, k, tl, u, snap["time"], snap[k]), config={"displayModeBar": False}), padding="8px 10px", flex="1", minWidth="265px")
            for k, tl, u, _ in CHANNELS
        ], style={k: v for k, v in row_style.items() if k != "marginBottom"}),
    ])

    return page_style, header_style, badge_style, body, html.Span(f"● en vivo · última lectura hace {age:.0f}s", style=link_style)


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", 8050)))