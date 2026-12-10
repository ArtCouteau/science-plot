"""The Figure and its Rows of Panels, sized to the active Configuration."""

from collections.abc import Sequence
from pathlib import Path

import matplotlib.figure

from scienceplot.configuration import active_configuration, save_format
from scienceplot.panel import Panel


class Row:
    """A Row of Panels spanning its Figure's width, whose axes share one size."""

    def __init__(self, panels: Sequence[Panel], aspect: float = 1.0) -> None:
        if not panels:
            raise ValueError("A Row needs at least one Panel.")
        if aspect <= 0:
            raise ValueError(f"The aspect must be positive, got {aspect}.")
        self._panels = list(panels)
        self._aspect = aspect

    @property
    def panels(self) -> list[Panel]:
        """The Panels of the Row, from left to right."""
        return list(self._panels)

    def horizontal_margins(self) -> float:
        """Return the sum of the left and right margins of the Row's Panels."""
        return sum(panel.left_margin() + panel.right_margin() for panel in self._panels)

    def spacing(self) -> float:
        """Return the horizontal spacing between the Row's Panels."""
        return active_configuration().horizontal_spacing * (len(self._panels) - 1)

    def axes_width(self, figure_width: float) -> float:
        """Return the axes width in a Figure of the width, possibly not positive."""
        remaining = figure_width - self.horizontal_margins() - self.spacing()
        return remaining / len(self._panels)

    def axes_height(self, figure_width: float) -> float:
        """Return the axes height in a Figure of the width."""
        return self._aspect * self.axes_width(figure_width)

    def bottom_margin(self) -> float:
        """Return the largest bottom margin of the Row's Panels."""
        return max(panel.bottom_margin() for panel in self._panels)

    def top_margin(self) -> float:
        """Return the largest top margin of the Row's Panels."""
        return max(panel.top_margin() for panel in self._panels)

    def height(self, figure_width: float) -> float:
        """Return the Row's height in a Figure of the width."""
        return self.bottom_margin() + self.axes_height(figure_width) + self.top_margin()

    def place(self, figure: matplotlib.figure.Figure, y: float) -> None:
        """Create the axes of the Row's Panels, the Row's bottom edge at y inches."""
        figure_width = float(figure.get_size_inches()[0])
        axes_width = self.axes_width(figure_width)
        axes_height = self.axes_height(figure_width)
        spacing = active_configuration().horizontal_spacing
        x = 0.0
        axes_y = y + self.bottom_margin()
        for panel in self._panels:
            x += panel.left_margin()
            panel.place(figure, x, axes_y, axes_width, axes_height)
            x += axes_width + panel.right_margin() + spacing


class Figure:
    """Rows of Panels stacked top to bottom, each Row laid out independently."""

    def __init__(
        self,
        rows: Sequence[Row],
        width: float = 1.0,
        labels: bool = True,
    ) -> None:
        if not rows:
            raise ValueError("A Figure needs at least one Row.")
        if width <= 0:
            raise ValueError(f"The width must be positive, got {width}.")
        configuration = active_configuration()
        figure_width = width * configuration.text_width
        for index, row in enumerate(rows):
            if row.axes_width(figure_width) <= 0:
                raise ValueError(
                    f"No width remains for the axes of the Row at index {index} "
                    "from the top: "
                    f"figure width {figure_width:.3f} in, "
                    f"margins {row.horizontal_margins():.3f} in, "
                    f"spacing {row.spacing():.3f} in."
                )
        figure_height = (
            2 * configuration.vertical_margin
            + sum(row.height(figure_width) for row in rows)
            + configuration.vertical_spacing * (len(rows) - 1)
        )

        self._figure = matplotlib.figure.Figure(figsize=(figure_width, figure_height))
        y = figure_height - configuration.vertical_margin
        for row in rows:
            y -= row.height(figure_width)
            row.place(self._figure, y)
            y -= configuration.vertical_spacing

        panels = [panel for row in rows for panel in row.panels]
        if labels and len(panels) > 1:
            for index, panel in enumerate(panels):
                panel.add_label(chr(ord("a") + index))

    def save(self, path: str | Path, dpi: int = 300) -> None:
        """Write the Figure to the path with the save format's extension appended."""
        path = Path(path)
        supported = self._figure.canvas.get_supported_filetypes()
        if path.suffix[1:].lower() in supported:
            raise ValueError(
                f"The path {str(path)!r} has an extension; the save format sets it."
            )
        if path.parent != Path():
            path.parent.mkdir(parents=True, exist_ok=True)
        self._figure.savefig(f"{path}.{save_format()}", dpi=dpi)
