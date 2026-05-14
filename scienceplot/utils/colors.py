import numpy as np
import matplotlib.cm
import matplotlib.colors

PALETTE = {
    'blue': [
        '#fff7fb', '#ece7f2', '#d0d1e6', '#a6bddb', '#74a9cf',
        '#3690c0', '#0570b0', '#045a8d', '#023858'
    ],
    'green': [
        '#f7fcfd', '#e5f5f9', '#ccece6', '#99d8c9', '#66c2a4',
        '#41ae76', '#238b45', '#006d2c', '#00441b'
    ],
    'purple': [
        '#f7fcfd', '#e0ecf4', '#bfd3e6', '#9ebcda', '#8c96c6',
        '#8c6bb1', '#88419d', '#810f7c', '#4d004b'
    ],
    'red': [
        '#fff7ec', '#fee8c8', '#fdd49e', '#fdbb84', '#fc8d59',
        '#ef6548', '#d7301f', '#b30000', '#7f0000'
    ]
}


def _create_diverging_cmap(
    blue_cmap: str = 'Blues_r',
    red_cmap: str = 'OrRd',
    n_levels: int = 256,
    blendFactor: float = 0.2
) -> matplotlib.colors.LinearSegmentedColormap:
    nHalf = n_levels // 2 - 1
    nBlend = int(blendFactor * nHalf)
    nFull = nHalf - nBlend

    # Center color
    center_color = np.array([1.0, 1.0, 1.0, 1.0])

    # Reds
    fullRed = matplotlib.cm.get_cmap(red_cmap)(np.linspace(blendFactor, 1, nFull))
    blendRed = np.zeros((nBlend, 4))
    for i in range(nBlend):
        blendRed[i, :] = (
            fullRed[0, :] * (i + 1) / nBlend +
            center_color * (nBlend - i - 1) / nBlend
        )

    # Blues
    fullBlue = matplotlib.cm.get_cmap(blue_cmap)(np.linspace(0, 1 - blendFactor, nFull))
    blendBlue = np.zeros((nBlend, 4))
    for i in range(nBlend):
        blendBlue[i, :] = (
            center_color * (i + 1) / nBlend +
            fullBlue[-1, :] * (nBlend - i - 1) / nBlend
        )

    return matplotlib.colors.LinearSegmentedColormap.from_list(
        'diverging_cmap',
        np.vstack([
            fullBlue,
            blendBlue,
            center_color.reshape(1, 4),
            center_color.reshape(1, 4),
            blendRed,
            fullRed
        ])
    )


CMAPS: dict[str, matplotlib.colors.Colormap] = {
    'red': matplotlib.cm.get_cmap('OrRd'),
    'red_r': matplotlib.cm.get_cmap('OrRd_r'),
    'blue': matplotlib.cm.get_cmap('Blues'),
    'blue_r': matplotlib.cm.get_cmap('Blues_r'),
    'diverging': _create_diverging_cmap()
}


def cmap_norm(span: float) -> matplotlib.colors.Normalize:
    return matplotlib.colors.CenteredNorm(vcenter=0.0, halfrange=span)
