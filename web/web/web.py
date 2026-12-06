from fnmatch import filterfalse
import os

import reflex as rx
import reflex_mapcn as mapcn
from dotenv import load_dotenv

from src.sab import RailAPI, name_code

load_dotenv("../.env")

rail_api = RailAPI()

class State(rx.State):
    """The app state."""

class InfoState(rx.State):
    switch_state: bool = False

    @rx.event
    def switch(self, switch: bool):
        self.switch_state = switch

def get_markers():
    return [mapcn.map_marker(
        mapcn.marker_content(),
        mapcn.marker_label(stat.name),
        longitude = float(stat.long),
        latitude = float(stat.lat),
        on_click=rx.redirect(f"/{stat.code}")
    ) for stat in rail_api.get_stations()]

def train_info(train):
    return rx.cond(train["Origin"] == None, rx.vstack(
        rx.heading(
            f"{train["Origin"]} - {train["Destination"]}",
            as_="h5",
            size="4",
            weight="bold",
            color="black"
        ),
        rx.text(
            f"Late: {train["Lastlocation"]}",
            size="3",
            color="black"
        ),
        rx.text(
            f"Late: {train["Late"]}",
            size="3",
            color="black"
        ),
        rx.text(
            f"Arriving at: {train["Exparrival"]}",
            size="3",
            color="black"
        )
    ), rx.vstack(rx.heading(
        "No trains at this station",
        as_="h5",
        size="4",
        weight="bold",
        color="black"
    ),))

def index() -> rx.Component:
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
                rx.State.station_code.is_not_none(),
                rx.box(
                    rx.box(
                        rx.icon(tag="arrow_left", color="black", on_click=rx.call_script("window.history.back()"), style={
                            "height":"100%",
                            "display": "flex",
                            "align-items": "center"
                        }),
                        rx.heading(
                            name_code[State.station_code],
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
                    rx.box(
                        rx.heading(
                            "Arrivals",
                            as_="h4",
                            size="5",
                            color="black",
                            style={
                                "display": "flex",
                                "align-items": "center",
                                "padding": "0.2em",
                            }
                        ),
                        rx.switch(
                            on_change=InfoState.switch,
                            style = {
                                "display": "flex",
                                "align-items": "center",
                            }
                        ),
                        rx.heading(
                            "Departures",
                            as_="h4",
                            size="5",
                            color="black",
                            style={
                                "display": "flex",
                                "align-items": "center",
                                "padding": "0.2em",
                                "border-radius": "0.5em",
                                "border-colour": "grey",
                                "border-thickness": "1px",
                            }
                        ),
                        style={
                            "display": "flex",
                            "flex-direction": "row",
                            "gap": "3em",
                            "align-items": "center"
                        }
                    ),
                    rx.box(
                        rx.cond(
                            InfoState.switch_state,
                            rx.foreach(
                                rail_api.get_trains_dest(State.station_code),
                                train_info
                            ),
                            rx.foreach(
                                rail_api.get_trains_origin(State.station_code),
                                train_info
                            )
                        ),
                        style={
                            "display": "flex",
                            "flex-direction": "row",
                            "gap": "3em",
                            "align-items": "center"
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
                        "flex-direction": "column",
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
