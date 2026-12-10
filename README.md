# science-plot

`scienceplot` lays out a single-row Figure of Panels so that it fits the active Configuration of a target document (arXiv, JFM, thesis), and carries the Home style (palette and colormaps). One script, a correct Figure for every Configuration: the Figure's width is a fraction of the Configuration's text width, and its axes share what remains once margins and spacing are removed.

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

a, b = sp.LinePanel(), sp.ImagePanel()
fig = sp.Figure([a, b], width=1.0, aspect=1.0)
a.ax.plot(x, np.sin(6 * x))
mesh = b.ax.pcolormesh(
    x, x, field, cmap=sp.colors.CMAPS["diverging"], norm=sp.colors.cmap_norm(1.0)
)
b.add_colorbar(mesh)
fig.save("figures/flux")
```

Configurations are `arxiv`, `jfm` and `thesis`. Without an argument, `add_colorbar()` uses the last field (image, mesh or filled contour) drawn on the Panel's axes. `ImagePanel(colorbar=False)` reserves no colorbar.
