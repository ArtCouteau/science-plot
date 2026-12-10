"""Figures of Rows of Panels sized to the active Configuration of a target document."""

from scienceplot import colors
from scienceplot.configuration import set_config, set_save_format
from scienceplot.figure import Figure, Row
from scienceplot.panel import ImagePanel, LinePanel

__all__ = [
    "Figure",
    "ImagePanel",
    "LinePanel",
    "Row",
    "colors",
    "set_config",
    "set_save_format",
]
