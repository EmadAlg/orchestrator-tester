"""Simple test application."""

CALENDAR_COLOUR = "white"
PROJECT_NAME = "361 Demo Project"


def get_status():
    return {"project": PROJECT_NAME, "colour": CALENDAR_COLOUR, "status": "active"}


if __name__ == "__main__":
    print(get_status())
