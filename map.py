from textual.app import ComposeResult, RenderResult
from textual.containers import Horizontal, HorizontalGroup, VerticalGroup
from textual.reactive import reactive
from textual.widgets import Placeholder


class Map(HorizontalGroup):
    """The game map"""

    # map = ''.join(map(chr, [10241, 10241, 10241, 10241]))
    # field = reactive([])
    #
    # def on_mount(self) -> None:
    #     self.grid()
    #
    # def grid(self) -> None:
    #     for i in range(0,99):
    #         self.field.append(10241)
    #     self.log("field length is2 ", self.field)

    # def compose(self) -> ComposeResult:
        # self.log("field length is ", self.field)
