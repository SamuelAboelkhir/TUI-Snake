from typing import List
from textual.app import ComposeResult
from textual.containers import HorizontalGroup
from textual.reactive import reactive
from textual.widgets import Static


class Snake(Static):
    """Snake movement controle"""

    DEFAULT_CSS = """
        #snake {
            width: 5;
            height: 2;
    }
    """
    position = reactive([0, 0])
    test_position = reactive(0)

    def compose(self) -> ComposeResult:
        self.snake = Static(''.join(map(chr, [10241, 10241, 10241, 10241, 10241])), id="snake")
        yield HorizontalGroup(self.snake)

    # def validate_test_position(self, test_position: int) -> int:
    #     if test_position == 10:
    #         test_position = 0
    #     return test_position

    def on_mount(self) -> None:
        self.set_interval(1, self.add_one, pause=False)

    def add_one(self) -> None:
        # self.position[0] += 1
        self.test_position += 1
        self.log(self.position[0])

    def watch_position(self, test_position: int) -> None:
        # self.query_one('#snake').styles.offset = (position[0], position[1])
        self.query_one('#snake').styles.offset = (test_position, 0)
