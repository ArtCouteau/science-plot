from matplotlib.colorbar import Colorbar
import matplotlib.colors
import matplotlib.ticker


def set(cbar: Colorbar, nLocators: int = 3,  sciLimit: int = 2):
    cbar.ax.yaxis.get_offset_text().set_horizontalalignment('center')
    cbar.ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=nLocators))
    cbar.ax.ticklabel_format(style='scientific', scilimits=(-sciLimit, sciLimit))


def title(cbar: Colorbar, title: str, pad: int = 2):
    cbar.set_label(title, labelpad=pad, rotation=0, va='center', ha='left')
