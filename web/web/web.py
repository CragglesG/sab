"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

# from rxconfig import config

import reflex_mapcn as mapcn


class State(rx.State):
    """The app state."""


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to rail tracker", size="9"),
            rx.text(
                "welcome  ",
               
            ),
            rx.box(
                mapcn.map(
                    mapcn.map_controls(position="top-right", show_compass=True),
                    mapcn.map_marker(
                        mapcn.marker_content(),          # default blue dot
                        mapcn.marker_tooltip("Caracas"),
                        mapcn.marker_popup(rx.text("Hello from Caracas"), close_button=True),
                        longitude=-66.9036,
                        latitude=10.4806,
                    ),
                    center=[-66.9036, 10.4806],
                    zoom=11,
                ),
                height="480px",
            ),
            rx.link(
                rx.button("Check out our docs!"),
                href="https://reflex.dev/docs/getting-started/introduction/",
                is_external=True,
            ),
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
   ),


app = rx.App()
app.add_page(index, route="/")



