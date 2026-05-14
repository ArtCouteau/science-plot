from __future__ import annotations

from typing import Any, Literal, Type

from matplotlib.axes import Axes
from matplotlib.cm import ScalarMappable
from matplotlib.colorbar import Colorbar
from matplotlib.figure import Figure
from matplotlib.text import Text

from scienceplot.core import config


class Plot:
    ax: Axes
    label: Text
    _settings: dict[str, Any]

    def __init__(self, settings: dict[str, Any]):
        self._settings = settings

    def _left_width(self) -> float:
        if self._settings.get('leftInfo', 'on') == 'on':
            return config.get()['elements']['leftInfo']
        else:
            return config.get()['elements']['default']

    def _ax_width(self) -> float:
        return self._settings.get('axWidth', config.get()['elements']['default'])

    def _right_width(self) -> float:
        if self._settings.get('rightInfo', 'on') == 'on':
            return config.get()['elements']['rightInfo']
        else:
            return config.get()['elements']['default']

    def width(self) -> float:
        return self._left_width() + self._ax_width() + self._right_width()

    def width_details(self) -> str:
        return f'  left: {self._left_width():.2f}\n  ax: {self._ax_width():.2f}\n  right: {self._right_width():.2f}\n'

    def _bot_height(self) -> float:
        if self._settings.get('botInfo', 'on') == 'on':
            return config.get()['elements']['botInfo']
        else:
            return config.get()['elements']['default']

    def _ax_height(self) -> float:
        return self._settings.get('aspectRatio', 1.0) * self._ax_width()

    def _top_height(self) -> float:
        if self._settings.get('topInfo', 'on') == 'on':
            return config.get()['elements']['topInfo']
        else:
            return config.get()['elements']['default']

    def height(self) -> float:
        return self._bot_height() + self._ax_height() + self._top_height()

    def add_label(self, text: Text):
        self.label = text

    def set_label_position(
            self,
            x: float,
            y: float,
            horizontalAlignment: Literal['left', 'center', 'right'] = 'left',
            verticalAlignment: Literal['bottom', 'baseline', 'center', 'center_baseline', 'top'] = 'top'
    ):
        self.label.set_position((x, y))
        self.label.set_horizontalalignment(horizontalAlignment)
        self.label.set_verticalalignment(verticalAlignment)

    def generate_axes(self, fig: Figure, left: float, bot: float):
        figWidth, figHeight = fig.get_size_inches()

        self.ax = fig.add_axes((
            (left + self._left_width())/figWidth,
            (bot + self._bot_height())/figHeight,
            (self._settings['axWidth'])/figWidth,
            (self._settings['aspectRatio']*self._settings['axWidth'])/figHeight
        ))


class Line(Plot):
    def _right_width(self) -> float:
        if self._settings.get('rightInfo', 'off') == 'on':
            return config.get()['elements']['rightInfo']
        else:
            return config.get()['elements']['default']


class Image(Plot):
    cax: Axes
    cbar: Colorbar

    def __init__(self, settings: dict[str, Any]):
        super().__init__(settings)

    def _right_width(self) -> float:
        _config = config.get()
        if self._settings.get('cbar', 'on') == 'on':
            return (
                _config['elements']['cbarGap']
                + _config['elements']['cbarWidth']
                + _config['elements']['cbarRight']
            )
        else:
            return config.get()['elements']['default']

    def generate_axes(self, fig: Figure, left: float, bot: float):
        _config = config.get()
        figWidth, figHeight = fig.get_size_inches()

        self.ax = fig.add_axes((
            (left + self._left_width())/figWidth,
            (bot + self._bot_height())/figHeight,
            (self._settings['axWidth'])/figWidth,
            (self._settings['aspectRatio']*self._settings['axWidth'])/figHeight
        ))

        if self._settings.get('cbar', 'on') == 'on':
            self.cax = fig.add_axes((
                (left + self._left_width() + self._settings['axWidth'] + _config['elements']['cbarGap'])/figWidth,
                (bot + self._bot_height())/figHeight,
                (_config['elements']['cbarWidth'])/figWidth,
                (self._settings['aspectRatio']*self._settings['axWidth'])/figHeight
            ))

    def generate_colorbar(self):
        mappables = [c for c in self.ax.get_children() if isinstance(c, ScalarMappable)]
        if not mappables:
            raise ValueError('No mappable data found in ax to create a colorbar')
        self.cbar = Colorbar(self.cax, mappables[-1])


_PLOTS: dict[str, Type[Plot]] = {
    'image': Image,
    'line': Line
}


def get(settings: dict[str, Any]) -> Plot:
    return _PLOTS[settings['type']](settings)
