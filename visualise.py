import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.gridspec as gridspec
import matplotlib.ticker as ticker
from matplotlib.widgets import Button
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
from datetime import timedelta
from load import read_all

# ── Accent colours (same in both themes) ────────────────────────────────────
ACCENT1 = "#58A6FF"   # blue  – temperature
ACCENT2 = "#3FB950"   # green – humidity
ACCENT3 = "#FF7B72"   # red   – feels like
ACCENT4 = "#D2A8FF"   # purple – pressure
ACCENT5 = "#FFA657"   # orange – wind / temp-max

# ── Theme palettes ───────────────────────────────────────────────────────────
THEMES = {
    "dark": {
        "bg_fig":    "#0D1117",
        "bg_card":   "#161B22",
        "bg_plot":   "#0D1117",
        "text_pri":  "#F0F6FC",
        "text_sec":  "#8B949E",
        "grid":      "#21262D",
        "btn_bg":    "#21262D",
        "btn_edge":  ACCENT1,
        "btn_text":  "#F0F6FC",
        "btn_hover": "#1F3A5F",
        "btn_label": "Light Mode",
    },
    "light": {
        "bg_fig":    "#F6F8FA",
        "bg_card":   "#FFFFFF",
        "bg_plot":   "#FAFBFC",
        "text_pri":  "#1F2328",
        "text_sec":  "#656D76",
        "grid":      "#D1D9E0",
        "btn_bg":    "#FFFFFF",
        "btn_edge":  "#0969DA",
        "btn_text":  "#0969DA",
        "btn_hover": "#DDF4FF",
        "btn_label": "Dark Mode",
    },
}

# ── Shared mutable state ─────────────────────────────────────────────────────
_state = {"theme": "dark", "btn": None}


# ── Helpers ──────────────────────────────────────────────────────────────────
def gradient_fill(ax, x, y, color, alpha_top=0.30, alpha_bot=0.0, n=200):
    """Vertical gradient fill under a line."""
    z   = np.empty((n, 1, 4), dtype=float)
    rgb = plt.matplotlib.colors.to_rgb(color)
    for i in range(n):
        a = alpha_top * (1 - i / n) + alpha_bot * (i / n)
        z[i, 0, :] = (*rgb, a)
    xmin  = mdates.date2num(x.min())
    xmax  = mdates.date2num(x.max())
    ymin, ymax = ax.get_ylim()
    ax.imshow(z, aspect="auto", extent=[xmin, xmax, ymin, ymax],
              origin="upper", zorder=0)


def stat_card(fig, left, bottom, width, height,
              label, value, unit, color, tag, t):
    ax = fig.add_axes([left, bottom, width, height])
    ax.set_facecolor(t["bg_card"])
    for sp in ax.spines.values():
        sp.set_edgecolor(color)
        sp.set_linewidth(1.4)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(0.5, 0.78, tag, transform=ax.transAxes, ha="center",
            va="center", fontsize=7, color=color, fontweight="bold")
    ax.text(0.5, 0.42, value, transform=ax.transAxes, ha="center",
            va="center", fontsize=19, color=color, fontweight="bold")
    ax.text(0.5, 0.14, f"{label} · {unit}", transform=ax.transAxes,
            ha="center", va="center", fontsize=7, color=t["text_sec"])


def style_ax(ax, title, ylabel, t):
    ax.set_facecolor(t["bg_plot"])
    ax.set_title(title, fontsize=9, color=t["text_pri"],
                 fontweight="bold", loc="left", pad=7)
    ax.set_ylabel(ylabel, fontsize=8, color=t["text_sec"])
    ax.tick_params(labelsize=7, colors=t["text_sec"])
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b\n%H:%M"))
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=0, ha="center",
             color=t["text_sec"])
    ax.yaxis.set_major_locator(ticker.MaxNLocator(5))
    for sp in ax.spines.values():
        sp.set_edgecolor(t["grid"])
    ax.tick_params(axis="both", which="both",
                   bottom=False, left=False)
    ax.grid(True, color=t["grid"], linewidth=0.6, alpha=0.9)


# ── Main render function ─────────────────────────────────────────────────────
def render(fig, df):
    t = THEMES[_state["theme"]]
    fig.clear()
    fig.set_facecolor(t["bg_fig"])

    # ── Latest snapshot ──────────────────────────────────────────────────────
    latest      = df.iloc[-1]
    city        = latest["city"]
    country     = latest["country"]
    description = str(latest["description"]).title()
    temp        = f'{latest["temperature"]:.1f}'
    feels       = f'{latest["feels_like"]:.1f}'
    hum         = f'{int(latest["humidity"])}'
    wind        = f'{latest["wind_speed"]:.1f}'
    press       = f'{int(latest["pressure"])}'
    t_min       = f'{latest["temp_min"]:.1f}'
    t_max       = f'{latest["temp_max"]:.1f}'

    # ── Title bar ────────────────────────────────────────────────────────────
    fig.text(0.04, 0.975, "Weather Dashboard",
             fontsize=18, color=t["text_pri"], fontweight="bold", va="top")
    fig.text(0.04, 0.942,
             f"{city}, {country}  |  {description}  |  "
             f"Last updated: {latest['recorded_at'].strftime('%d %b %Y  %H:%M')}",
             fontsize=9, color=t["text_sec"], va="top")
    fig.add_artist(Line2D([0.04, 0.96], [0.930, 0.930],
                          transform=fig.transFigure,
                          color=t["grid"], linewidth=0.9))

    # ── Toggle button ────────────────────────────────────────────────────────
    ax_btn = fig.add_axes([0.862, 0.952, 0.112, 0.033])
    ax_btn.set_facecolor(t["btn_bg"])
    for sp in ax_btn.spines.values():
        sp.set_edgecolor(t["btn_edge"])
        sp.set_linewidth(1.2)
    btn = Button(ax_btn, t["btn_label"],
                 color=t["btn_bg"], hovercolor=t["btn_hover"])
    btn.label.set_color(t["btn_text"])
    btn.label.set_fontsize(8)
    btn.label.set_fontweight("bold")

    def toggle(event):
        _state["theme"] = "light" if _state["theme"] == "dark" else "dark"
        render(fig, df)
        fig.canvas.draw_idle()

    btn.on_clicked(toggle)
    _state["btn"] = btn   # keep reference – prevents GC

    # ── Stat cards ───────────────────────────────────────────────────────────
    card_y = 0.800
    card_h = 0.110
    card_w = 0.138
    gap    = 0.015
    x0     = 0.04
    cards  = [
        ("Temperature", temp,   "deg C", ACCENT1, "TEMP"),
        ("Feels Like",  feels,  "deg C", ACCENT3, "FEELS"),
        ("Humidity",    hum,    "%",     ACCENT2, "HUM"),
        ("Wind Speed",  wind,   "m/s",   ACCENT5, "WIND"),
        ("Pressure",    press,  "hPa",   ACCENT4, "PRESS"),
        ("Min / Max",   t_min,  f"up {t_max} C", "#79C0FF", "RANGE"),
    ]
    for i, (label, value, unit, color, tag) in enumerate(cards):
        stat_card(fig, x0 + i * (card_w + gap), card_y,
                  card_w, card_h, label, value, unit, color, tag, t)

    # ── Plot grid ────────────────────────────────────────────────────────────
    gs = gridspec.GridSpec(
        2, 3,
        left=0.04, right=0.97,
        top=0.775, bottom=0.07,
        hspace=0.55, wspace=0.32,
        figure=fig,
    )

    ax_temp  = fig.add_subplot(gs[0, :])
    ax_hum   = fig.add_subplot(gs[1, 0])
    ax_wind  = fig.add_subplot(gs[1, 1])
    ax_press = fig.add_subplot(gs[1, 2])

    x = df["recorded_at"]

    # ── Temperature chart ────────────────────────────────────────────────────
    ax_temp.plot(x, df["temperature"], color=ACCENT1,
                 linewidth=2.2, marker="o", markersize=5, zorder=3,
                 label="Temperature")
    ax_temp.plot(x, df["feels_like"], color=ACCENT3,
                 linewidth=1.5, linestyle="--", marker="s", markersize=4,
                 zorder=3, label="Feels Like", alpha=0.85)
    ax_temp.plot(x, df["temp_max"], color=ACCENT5,
                 linewidth=1.0, linestyle=":", marker="^", markersize=3,
                 zorder=3, label="Max", alpha=0.75)
    ax_temp.fill_between(x, df["temp_min"], df["temp_max"],
                         color=ACCENT1, alpha=0.07, label="Min-Max band")
    ax_temp.set_ylim(bottom=df["temperature"].min() - 3)
    gradient_fill(ax_temp, x, df["temperature"], ACCENT1)
    ax_temp.annotate(
        f'{df["temperature"].iloc[-1]:.1f} C',
        xy=(x.iloc[-1], df["temperature"].iloc[-1]),
        xytext=(8, 6), textcoords="offset points",
        fontsize=8, color=ACCENT1, fontweight="bold",
    )
    style_ax(ax_temp, "Temperature", "deg C", t)
    leg = ax_temp.legend(
        fontsize=7.5, facecolor=t["bg_card"],
        edgecolor=t["grid"], labelcolor=t["text_pri"], loc="upper left",
    )

    # ── Humidity bars ────────────────────────────────────────────────────────
    bar_w = timedelta(minutes=20)
    bars  = ax_hum.bar(x, df["humidity"], width=bar_w,
                       color=ACCENT2, alpha=0.75, zorder=3)
    for bar, val in zip(bars, df["humidity"]):
        bar.set_alpha(0.40 + 0.60 * (val / 100))
    ax_hum.set_ylim(0, 110)
    style_ax(ax_hum, "Humidity", "%", t)

    # ── Wind speed ───────────────────────────────────────────────────────────
    ax_wind.plot(x, df["wind_speed"], color=ACCENT5,
                 linewidth=2, marker="D", markersize=4, zorder=3)
    ax_wind.fill_between(x, df["wind_speed"], alpha=0.15, color=ACCENT5)
    ax_wind.set_ylim(bottom=0)
    style_ax(ax_wind, "Wind Speed", "m/s", t)

    # ── Pressure ─────────────────────────────────────────────────────────────
    ax_press.plot(x, df["pressure"], color=ACCENT4,
                  linewidth=2, marker="o", markersize=4, zorder=3)
    ax_press.fill_between(x, df["pressure"], alpha=0.15, color=ACCENT4)
    style_ax(ax_press, "Pressure", "hPa", t)

    # ── Footer ───────────────────────────────────────────────────────────────
    fig.text(
        0.96, 0.015,
        f"Records in DB: {len(df)}   |   Source: RapidAPI weather-api167",
        fontsize=7, color=t["text_sec"], ha="right",
    )


# ── Entry point ───────────────────────────────────────────────────────────────
def plot_dashboard():
    df = read_all()

    if df.empty:
        print("No data yet — run pipeline.py a few times first.")
        return

    df["recorded_at"] = pd.to_datetime(df["recorded_at"])
    df = df.sort_values("recorded_at").reset_index(drop=True)

    fig = plt.figure(figsize=(16, 11))
    render(fig, df)

    plt.savefig("weather_dashboard.png", dpi=160,
                bbox_inches="tight",
                facecolor=THEMES[_state["theme"]]["bg_fig"])
    plt.show()
    print("Dashboard saved -> weather_dashboard.png")


if __name__ == "__main__":
    plot_dashboard()
