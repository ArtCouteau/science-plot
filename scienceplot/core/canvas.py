from __future__ import annotations

import copy
import os
from typing import Any, TypeVar

import matplotlib.pyplot
from matplotlib.figure import Figure

from scienceplot.core import config, plot

P = TypeVar('P', bound=plot.Plot)


class Canvas:
    _fig: Figure
    _rows: list[Row]
    config: dict[str, Any]

    def __init__(self):
        self._rows = []
        self.config = copy.deepcopy(config.get())

    def overwrite_config_key(self, path: str, value: Any):
        node = self.config
        keys = path.split('/')
        for key in keys[:-1]:
            node = node[key]
        node[keys[-1]] = value

    def add_row(self, specs: list[dict[str, Any]]):
        self._rows.append(Row(specs, self))

    def plot(self, row: int, col: int, asType: type[P]) -> P:
        return self._rows[row].plot(col, asType)

    def generate(self):
        if len(self._rows) == 0:
            raise ValueError(f'Expected at least one row before canvas generation.')

        figWidth = self.config['textWidth']
        figHeight = (
            2*self.config['margin']['vertical']
            + sum(row.height() for row in self._rows)
            + self.config['spacing']['vertical'] * (len(self._rows) - 1)
        )

        for i, row in enumerate(self._rows):
            if row.width() > figWidth:
                raise ValueError(f'Row {i} width {row.width():.3f} exceeds available width ({figWidth:.3f})')

        self._fig = Figure(figsize=(figWidth, figHeight))

        subplotLabels = {
            id(p): chr(ord('a') + i)
            for i, p in enumerate([p for row in self._rows for p in row.plots()])
        }

        _y = self.config['margin']['vertical']
        for row in reversed(self._rows):
            _marginWidth = figWidth - row.width()

            _x = _marginWidth / 2
            for plot in row.plots():
                plot.generate_axes(self._fig, _x, _y)
                label = subplotLabels[id(plot)]
                if not len(subplotLabels.keys()) == 1:
                    plot.add_label(
                        plot.ax.text(
                            0.03, 0.96, f'$({label})$',
                            transform=plot.ax.transAxes,
                            fontsize=self.config['font']['size']['tick'],
                            verticalalignment='top',
                            horizontalalignment='left',
                            bbox=dict(facecolor='white', edgecolor='none', pad=0.5, alpha=0.85),
                        )
                    )
                _x += plot.width() + self.config['spacing']['horizontal']

            _y += row.height() + self.config['spacing']['vertical']

    def width_details(self) -> str:
        parts: list[str] = []
        for i, row in enumerate(self._rows):
            margin = (self.config['textWidth'] - row.width()) / 2
            body = '\n'.join('  ' + line for line in row.width_details().splitlines())
            parts.append(f'row {i + 1}:\n  margin: {margin:.2f}\n{body}\n  margin: {margin:.2f}')
        return '\n\n'.join(parts)

    def close(self):
        matplotlib.pyplot.close(self._fig)

    def save(self, filename: str, dpi: int = 300, close: bool = True):
        os.makedirs(filename.rsplit('/', 1)[0], exist_ok=True)
        self._fig.savefig(f'{filename}.{os.getenv("SCPL_SAVE_FORMAT", "pdf")}', dpi=dpi)

        if close:
            self.close()


class Row:
    _plots: list[plot.Plot]
    _config: dict[str, Any]

    def __init__(self, specs: list[dict[str, Any]], canvas: Canvas):
        self._config = canvas.config
        self._plots = [plot.get(spec, self) for spec in specs]

    def plot(self, col: int, asType: type[P]) -> P:
        _plot = self._plots[col]
        assert isinstance(_plot, asType)
        return _plot

    def plots(self) -> list[plot.Plot]:
        return self._plots

    def width(self) -> float:
        return (
            sum(p.width() for p in self._plots)
            + self._config['spacing']['horizontal'] * (len(self._plots) - 1)
        )

    def width_details(self) -> str:
        spacing = self._config['spacing']['horizontal']
        return f'spacing: {spacing:.2f}\n'.join(p.width_details() for p in self._plots)

    def height(self) -> float:
        return max(p.height() for p in self._plots)
