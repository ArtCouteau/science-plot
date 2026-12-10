"""The Figure: a single row of Panels sized to the active Configuration."""

from collections.abc import Sequence
from pathlib import Path

import matplotlib.figure

from scienceplot.configuration import active_configuration, save_format
from scienceplot.panel import Panel

_LETTERS = 26


class Figure:
    """A single row of Panels whose axes share one width and one height."""

    def __init__(
        self,
        panels: Sequence[Panel],
        width: float = 1.0,
        aspect: float = 1.0,
        labels: bool = True,
    ) -> None:
        if not panels:
            raise ValueError("A Figure needs at least one Panel.")
        if len({id(panel) for panel in panels}) != len(panels):
            raise ValueError("A Figure cannot hold the same Panel twice.")
        if any(panel.placed for panel in panels):
            raise ValueError("A Panel already belongs to another Figure.")
        if labels and len(panels) > _LETTERS:
            raise ValueError(
                f"Panel labels run from a to z: {len(panels)} Panels exceed {_LETTERS}."
            )
        if width <= 0:
            raise ValueError(f"The width must be positive, got {width}.")
        if aspect <= 0:
            raise ValueError(f"The aspect must be positive, got {aspect}.")
        configuration = active_configuration()
        figure_width = width * configuration.text_width
        margins = sum(panel.left_margin() + panel.right_margin() for panel in panels)
        spacing = configuration.horizontal_spacing * (len(panels) - 1)
        axes_width = (figure_width - margins - spacing) / len(panels)
        if axes_width <= 0:
            raise ValueError(
                f"No width remains for the axes: figure width {figure_width:.3f} in, "
                f"margins {margins:.3f} in, spacing {spacing:.3f} in."
            )
        axes_height = aspect * axes_width
        bottom = max(panel.bottom_margin() for panel in panels)
        top = max(panel.top_margin() for panel in panels)
        figure_height = 2 * configuration.vertical_margin + bottom + axes_height + top

        self._panels = list(panels)
        self._figure = matplotlib.figure.Figure(figsize=(figure_width, figure_height))
        x = 0.0
        y = configuration.vertical_margin + bottom
        for panel in self._panels:
            x += panel.left_margin()
            panel.place(self._figure, x, y, axes_width, axes_height)
            x += axes_width + panel.right_margin() + configuration.horizontal_spacing

        if labels and len(self._panels) > 1:
            for index, panel in enumerate(self._panels):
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
