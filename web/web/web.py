import os

import reflex as rx
import reflex_mapcn as mapcn
from dotenv import load_dotenv

from src.sab import RailAPI, Station

load_dotenv("../.env")

rail_api = RailAPI()

class State(rx.State):
    """The app state."""

def get_markers():
    return [mapcn.map_marker(
        mapcn.marker_content(),
        mapcn.marker_label(stat.name),
        mapcn.marker_tooltip(rx.text("At some point this will bring up a list of arrivals and departures for the station you selected.")),
        longitude = float(stat.long),
        latitude = float(stat.lat),
        on_click=rx.redirect(f"/{stat.code}")
    ) for stat in rail_api.get_stations()]

def get_station_details(code):
    stations = rail_api.get_stations()
    # Defensive: handle None and ensure string comparison
    if not code:
        return None
    for stat in stations:
        if str(stat.code) == str(code):
            return stat
    return None  # Return None if not found

def redir():
    rx.call_script("window.history.back()")

def index(station_code: str | None = None) -> rx.Component:
    print("station_code:", station_code)  # Debug: see what is passed
    # Get the station details or fallback
    station = get_station_details(station_code) if station_code else None
    return rx.box(
            mapcn.map(
                mapcn.map_controls(position="top-right", show_compass=True),
                mapcn.map_raster_layer(tiles=["https://api.thunderforest.com/transport-dark/" + "{z}/{x}/{y}.png?apikey=" + os.environ["TILES_API_KEY"]],
                    attribution="© <a href=\"https://www.thunderforest.com\">Thunderforest<a/>"),
                *get_markers(),
                center=[-7.5029786, 53.4494762],
                zoom=6,
                styles={
                    "light": "https://tiles.openfreemap.org/styles/positron",
                },
                style={"position": "absolute", "z-index": "0"}
            ),
            rx.cond(
                station is not None,
                rx.box(
                    rx.box(
                        rx.icon(tag="arrow_left", color="black", onclick=redir(), style={
                            "height":"100%",
                            "display": "flex",
                            "align-items": "center"
                        }),
                        rx.heading(
                            station.name if hasattr(station, "name") else f"Not found: {station_code}",
                            as_="h2",
                            size="7",
                            weight="bold",
                            color="black",
                            style={
                                "display": "flex",
                                "align-items": "center"
                        }),
                        style={
                            "display": "flex",
                            "flex-direction": "row",
                            "justify-content": "center",
                            "height": "10%",
                            "gap": "0.5em"
                        }
                    ),
                    style={
                        "position": "fixed",
                        "z-index": "10",
                        "top": "0px",
                        "background": "white",
                        "margin": "0.75em",
                        "border-radius": "0.75em",
                        "display": "flex",
                        "padding": "0.6em",
                        "flex-direction": "row",
                        "justify-content": "left",
                        "min-width": "20vw"
                    },
                    height="50vh",
                )
            ),
            height="100vh",
            style={"position": "relative"}
        )


app = rx.App()
app.add_page(index, route="/[station_code]", title="Seachain an Bhearna")
app.add_page(index, title="Seachain an Bhearna")
