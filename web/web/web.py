"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

# from rxconfig import config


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
            rx.image(
                src="https://www.irishrail.ie/images/maps/pdf/intercity-map.pdf",
                alt="rail",
                width="100px",
                height="auto",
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



