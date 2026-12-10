"""The Home style: the palette and colormaps shared by every Configuration."""

import matplotlib
import matplotlib.colors
import numpy as np

PALETTE = {
    "blue": [
        "#fff7fb",
        "#ece7f2",
        "#d0d1e6",
        "#a6bddb",
        "#74a9cf",
        "#3690c0",
        "#0570b0",
        "#045a8d",
        "#023858",
    ],
    "green": [
        "#f7fcfd",
        "#e5f5f9",
        "#ccece6",
        "#99d8c9",
        "#66c2a4",
        "#41ae76",
        "#238b45",
        "#006d2c",
        "#00441b",
    ],
    "purple": [
        "#f7fcfd",
        "#e0ecf4",
        "#bfd3e6",
        "#9ebcda",
        "#8c96c6",
        "#8c6bb1",
        "#88419d",
        "#810f7c",
        "#4d004b",
    ],
    "red": [
        "#fff7ec",
        "#fee8c8",
        "#fdd49e",
        "#fdbb84",
        "#fc8d59",
        "#ef6548",
        "#d7301f",
        "#b30000",
        "#7f0000",
    ],
}


def _create_diverging_cmap(
    blue_cmap: str = "Blues_r",
    red_cmap: str = "OrRd",
    n_levels: int = 256,
    blend_factor: float = 0.2,
) -> matplotlib.colors.LinearSegmentedColormap:
    n_half = n_levels // 2 - 1
    n_blend = int(blend_factor * n_half)
    n_full = n_half - n_blend

    center_color = np.array([1.0, 1.0, 1.0, 1.0])

    full_red = matplotlib.colormaps[red_cmap](np.linspace(blend_factor, 1, n_full))
    blend_red = np.zeros((n_blend, 4))
    for i in range(n_blend):
        blend_red[i, :] = (
            full_red[0, :] * (i + 1) / n_blend
            + center_color * (n_blend - i - 1) / n_blend
        )

    full_blue = matplotlib.colormaps[blue_cmap](
        np.linspace(0, 1 - blend_factor, n_full)
    )
    blend_blue = np.zeros((n_blend, 4))
    for i in range(n_blend):
        blend_blue[i, :] = (
            center_color * (i + 1) / n_blend
            + full_blue[-1, :] * (n_blend - i - 1) / n_blend
        )

    return matplotlib.colors.LinearSegmentedColormap.from_list(
        "diverging_cmap",
        np.vstack(
            [
                full_blue,
                blend_blue,
                center_color.reshape(1, 4),
                center_color.reshape(1, 4),
                blend_red,
                full_red,
            ]
        ),
    )


CMAPS: dict[str, matplotlib.colors.Colormap] = {
    "red": matplotlib.colormaps["OrRd"],
    "red_r": matplotlib.colormaps["OrRd_r"],
    "blue": matplotlib.colormaps["Blues"],
    "blue_r": matplotlib.colormaps["Blues_r"],
    "diverging": _create_diverging_cmap(),
}


def cmap_norm(span: float) -> matplotlib.colors.Normalize:
    """Return a norm centered on zero with the given half range."""
    return matplotlib.colors.CenteredNorm(vcenter=0.0, halfrange=span)
