from textual.getters import query_one
from map import *
from snake import *
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header


class SnakeApp(App):
    """Main snake game class"""

    BINDINGS = [
        ("d", "toggle_dark", "Toggle dark mode"),
        ("up", "move_up", "Up"),
        ("right", "move_right", "Right"),
        ("down", "move_down", "Down"),
        ("left", "move_left", "Left")
                ]

    snake = query_one(Snake)

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()
        yield Snake()

    def action_move_up(self) -> None:
        # self.query_one(Snake).move_up()
        self.snake.move_up()

    def action_move_right(self) -> None:
        # self.query_one(Snake).move_right()
        self.snake.move_right()

    def action_move_down(self) -> None:
        # self.query_one(Snake).move_down()
        self.snake.move_down()

    def action_move_left(self) -> None:
        # self.query_one(Snake).move_left()
        self.snake.move_left()

    def action_toogle_dark(self) -> None:
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = SnakeApp()
    app.run()
