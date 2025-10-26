from typing import List
from textual.app import ComposeResult
from textual.containers import HorizontalGroup
from textual.reactive import reactive
from textual.widget import Widget
from textual.widgets import Static


class Snake(Widget):
    """Snake movement controle"""

    DEFAULT_CSS = """
        #snake {
            width: 100vw;
            height: 100vh;
    }
    """
    position = reactive([0, 0])

    def compose(self) -> ComposeResult:
        self.snake = Static(''.join(map(chr, [10241, 10241, 10241, 10241, 10241])), id="snake")
        yield HorizontalGroup(self.snake)

    # def validate_test_position(self, test_position: int) -> int:
    #     if test_position == 10:
    #         test_position = 0
    #     return test_position

    # def on_mount(self) -> None:
    #     self.set_interval(1, self.add_one, pause=False)

    def move_up(self) -> None:
        """moves up"""
        new_y = self.position[1] - 1
        self.position = [self.position[0], new_y]
        self.log(self.position)

    def move_right(self) -> None:
        """moves right"""
        new_x = self.position[0] + 1
        self.position = [new_x, self.position[1]]
        self.log(self.position)

    def move_down(self) -> None:
        """moves down"""
        new_y = self.position[1] + 1
        self.position = [self.position[0], new_y]
        self.log(self.position)

    def move_left(self) -> None:
        """moves left"""
        new_x = self.position[0] - 1
        self.position = [new_x, self.position[1]]
        self.log(self.position)

    # def add_one(self) -> None:
    #     new_x = self.position[0] + 1
    #     self.position = [new_x, 0]
    #     self.log(self.position[0])

    def watch_position(self, position: List[int]) -> None:
        self.query_one('#snake').styles.offset = (position[0], position[1])
