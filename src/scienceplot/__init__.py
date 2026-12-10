"""Single-row Figures sized to the active Configuration of a target document."""

from scienceplot import colors
from scienceplot.configuration import set_config, set_save_format
from scienceplot.figure import Figure
from scienceplot.panel import ImagePanel, LinePanel

__all__ = [
    "Figure",
    "ImagePanel",
    "LinePanel",
    "colors",
    "set_config",
    "set_save_format",
]
