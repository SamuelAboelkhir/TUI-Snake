from map import *
from snake import *
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header


class SnakeApp(App):
    """Main snake game class"""

    BINDINGS = [
        ("d", "toggle_dark", "Toggle dark mode"),
        ("Up", "move_up", "Up"),
        ("Right", "move_right", "Right"),
        ("Down", "move_down", "Down"),
        ("Left", "move_left", "Left")
                ]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()
        yield Snake()

    def action_toogle_dark(self) -> None:
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = SnakeApp()
    app.run()
