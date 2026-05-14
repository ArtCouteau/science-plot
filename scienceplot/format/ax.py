from matplotlib.axes import Axes

from ..utils import colors


def add_marker_at_point(ax: Axes, point: float, markerWidth: float = 1.5, markerSize: float = 4.0):
    _xticks = ax.get_xticks().tolist()
    if point > int(_xticks[-1]/1.2):
        print(f'WARNING: point {point} is out of the x-axis range. Not adding xtick.')
        return
    _xticks.insert(1, _xticks[0] + point)
    ax.set_xticks(_xticks)

    _xticks = ax.xaxis.get_major_ticks()
    _xticks[1].tick1line.set_markeredgewidth(markerWidth)
    _xticks[1].tick1line.set_markersize(markerSize)
    _xticks[1].tick1line.set_markeredgecolor(colors.PALETTE['green'][7])
    _xticks[1].tick2line.set_visible(True)
    _xticks[1].tick2line.set_markeredgewidth(markerWidth)
    _xticks[1].tick2line.set_markersize(markerSize)
    _xticks[1].tick2line.set_markeredgecolor(colors.PALETTE['green'][7])

    _xticklabels = [f'{tick.get_text()}' for tick in ax.get_xticklabels()]
    _xticklabels[1] = r""
    ax.set_xticklabels(_xticklabels)
