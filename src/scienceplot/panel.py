"""The Panels of a Figure: an axes and the margins it reserves around itself."""

import abc
from typing import Literal, override

from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.text import Text

from scienceplot.configuration import active_configuration


class Panel(abc.ABC):
    """One axes of a Figure, with its margin switches, its axes and its Panel label."""

    def __init__(self, left: bool, bottom: bool, top: bool) -> None:
        self._left = left
        self._bottom = bottom
        self._top = top
        self._ax: Axes | None = None
        self._label: Text | None = None

    @property
    def ax(self) -> Axes:
        """The axes, created when the Panel's Figure is built."""
        if self._ax is None:
            raise RuntimeError("The Panel has no axes until its Figure is built.")
        return self._ax

    @property
    def label(self) -> Text | None:
        """The Panel label, if the Figure gave one."""
        return self._label

    def left_margin(self) -> float:
        """Return the margin reserved left of the axes."""
        configuration = active_configuration()
        if self._left:
            return configuration.left_margin
        return configuration.reduced_margin

    @abc.abstractmethod
    def right_margin(self) -> float:
        """Return the margin reserved right of the axes."""

    def bottom_margin(self) -> float:
        """Return the margin reserved below the axes."""
        configuration = active_configuration()
        if self._bottom:
            return configuration.bottom_margin
        return configuration.reduced_margin

    def top_margin(self) -> float:
        """Return the margin reserved above the axes."""
        configuration = active_configuration()
        if self._top:
            return configuration.top_margin
        return configuration.reduced_margin

    def place(
        self,
        figure: Figure,
        x: float,
        y: float,
        axes_width: float,
        axes_height: float,
    ) -> None:
        """Create the axes with its lower-left corner at (x, y), in inches."""
        figure_width, figure_height = figure.get_size_inches()
        self._ax = figure.add_axes(
            (
                x / figure_width,
                y / figure_height,
                axes_width / figure_width,
                axes_height / figure_height,
            )
        )

    def add_label(self, letter: str) -> None:
        """Write the Panel label for the letter at the top left inside the axes."""
        self._label = self.ax.text(
            0.03,
            0.96,
            f"$({letter})$",
            transform=self.ax.transAxes,
            fontsize=active_configuration().tick_size,
            verticalalignment="top",
            horizontalalignment="left",
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.5, "alpha": 0.85},
        )

    def set_label_position(
        self,
        x: float,
        y: float,
        horizontal_alignment: Literal["left", "center", "right"] = "left",
        vertical_alignment: Literal[
            "bottom", "baseline", "center", "center_baseline", "top"
        ] = "top",
    ) -> None:
        """Move the Panel label, in axes coordinates, and set its alignment."""
        if self._label is None:
            raise RuntimeError("The Panel has no Panel label to move.")
        self._label.set_position((x, y))
        self._label.set_horizontalalignment(horizontal_alignment)
        self._label.set_verticalalignment(vertical_alignment)


class LinePanel(Panel):
    """A Line panel: a Panel for curves, reserving no right margin by default."""

    def __init__(
        self,
        left: bool = True,
        bottom: bool = True,
        top: bool = True,
        right: bool = False,
    ) -> None:
        super().__init__(left=left, bottom=bottom, top=top)
        self._right = right

    @override
    def right_margin(self) -> float:
        configuration = active_configuration()
        if self._right:
            return configuration.right_margin
        return configuration.reduced_margin
