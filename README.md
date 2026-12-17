# science-plot

`scienceplot` lays out a Figure of Panels so that it fits the active Configuration of a target document (arXiv, JFM, thesis), and carries the Home style (palette and colormaps). One script, a correct Figure for every Configuration: the Figure's width is a fraction of the Configuration's text width, and within each Row the axes share what remains once margins and spacing are removed.

## Setup

```
uv sync
```

## Usage

```python
import numpy as np
import scienceplot as sp

sp.set_config("jfm")
sp.set_save_format("pdf")

x = np.linspace(0.0, 1.0, 100)
field = np.outer(np.sin(6 * x), np.cos(6 * x))

a, b, c = sp.LinePanel(), sp.LinePanel(left=False), sp.ImagePanel()
fig = sp.Figure([sp.Row([a, b], aspect=0.5), sp.Row([c])], width=1.0)
a.ax.plot(x, np.sin(6 * x))
b.ax.plot(x, np.cos(6 * x))
b.ax.tick_params(labelleft=False)
c.ax.pcolormesh(
    x, x, field, cmap=sp.colors.CMAPS["diverging"], norm=sp.colors.cmap_norm(1.0)
)
c.add_colorbar()
fig.save("figures/flux")
```

Every Figure takes Rows, a single Row included, stacked top to bottom in the order given. Each Row spans the Figure's full width and has its own aspect (axes height over axes width, default 1.0), so axes sizes differ from one Row to the next and columns don't line up across Rows. Panel labels (a), (b), ... run Row by Row from the top, left to right within a Row.

Configurations are `arxiv`, `jfm`, `thesis`, `markdown` and `report`. `report` fits a 17 cm text width, an A4 page with 2 cm margins. `markdown` sizes a self-standing Figure to GitHub's README column and draws its text with matplotlib's mathtext in Computer Modern, so it needs no TeX distribution; save it with `set_save_format("svg")` so it stays sharp at any zoom. Every other Configuration typesets its text with LaTeX. Without an argument, `add_colorbar()` uses the last field (image, mesh or filled contour) drawn on the Panel's axes. `ImagePanel(colorbar=False)` reserves no colorbar.
