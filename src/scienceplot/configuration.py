"""The Configurations of the target documents, the active one and the save format."""

import dataclasses

import matplotlib
from matplotlib.backend_bases import FigureCanvasBase


@dataclasses.dataclass(frozen=True)
class Configuration:
    """The typesetting of one target document; lengths are in inches."""

    text_width: float
    usetex: bool
    font_family: str
    font_serif: str
    label_size: float
    tick_size: float
    legend_size: float
    preamble: str
    line_width: float
    horizontal_spacing: float
    vertical_spacing: float
    vertical_margin: float
    left_margin: float
    right_margin: float
    bottom_margin: float
    top_margin: float
    reduced_margin: float
    colorbar_gap: float
    colorbar_width: float
    colorbar_right_margin: float


_SHARED_PREAMBLE = "\\usepackage{xcolor}\n\\usepackage{bm}"

ARXIV = Configuration(
    text_width=7.46,
    usetex=True,
    font_family="serif",
    font_serif="Computer Modern",
    label_size=10,
    tick_size=9,
    legend_size=9,
    preamble="",
    line_width=1.2,
    horizontal_spacing=0.20,
    vertical_spacing=0.20,
    vertical_margin=0.05,
    left_margin=0.55,
    right_margin=0.30,
    bottom_margin=0.40,
    top_margin=0.20,
    reduced_margin=0.05,
    colorbar_gap=0.05,
    colorbar_width=0.05,
    colorbar_right_margin=0.70,
)

JFM = Configuration(
    text_width=5.34,
    usetex=True,
    font_family="serif",
    font_serif="Times New Roman",
    label_size=10,
    tick_size=9,
    legend_size=9,
    preamble="\\usepackage{newtxtext}\n\\usepackage{newtxmath}",
    line_width=1.2,
    horizontal_spacing=0.20,
    vertical_spacing=0.20,
    vertical_margin=0.05,
    left_margin=0.55,
    right_margin=0.30,
    bottom_margin=0.40,
    top_margin=0.20,
    reduced_margin=0.05,
    colorbar_gap=0.05,
    colorbar_width=0.05,
    colorbar_right_margin=0.70,
)

THESIS = dataclasses.replace(
    ARXIV, text_width=12.0 / 2.54, font_serif="Computer Modern"
)
"""The thesis: text width and font face known, the rest copied from arxiv."""

MARKDOWN = dataclasses.replace(ARXIV, text_width=8.0, usetex=False, font_serif="cmr10")
"""A Markdown document: about GitHub's README column, drawn without LaTeX."""

REPORT = dataclasses.replace(ARXIV, text_width=17.0 / 2.54)
"""An internal report: 17 cm wide on A4 with 2 cm margins, the rest from arxiv."""

_CONFIGURATIONS = {
    "arxiv": ARXIV,
    "jfm": JFM,
    "thesis": THESIS,
    "markdown": MARKDOWN,
    "report": REPORT,
}


@dataclasses.dataclass
class _State:
    """The process-wide state: the active Configuration and the save format."""

    configuration: Configuration | None = None
    save_format: str = "pdf"


_STATE = _State()


def set_config(name: str) -> None:
    """Select the active Configuration by name and apply its typesetting."""
    if name not in _CONFIGURATIONS:
        known = ", ".join(_CONFIGURATIONS)
        raise ValueError(f"Unknown Configuration {name!r}; known names: {known}.")
    configuration = _CONFIGURATIONS[name]
    _STATE.configuration = configuration
    matplotlib.rcParams.update(
        {
            "text.usetex": configuration.usetex,
            "font.family": configuration.font_family,
            "font.serif": [configuration.font_serif],
            "text.latex.preamble": _preamble(configuration),
            "mathtext.fontset": "dejavusans" if configuration.usetex else "cm",
            "axes.formatter.use_mathtext": not configuration.usetex,
            "font.size": configuration.label_size,
            "axes.labelsize": configuration.label_size,
            "xtick.labelsize": configuration.tick_size,
            "ytick.labelsize": configuration.tick_size,
            "legend.fontsize": configuration.legend_size,
            "lines.linewidth": configuration.line_width,
            "lines.dash_capstyle": "round",
        }
    )


def _preamble(configuration: Configuration) -> str:
    if not configuration.usetex:
        return ""
    return "\n".join(filter(None, [_SHARED_PREAMBLE, configuration.preamble]))


def set_save_format(fmt: str) -> None:
    """Select the format, given as its file extension, in which Figures are saved."""
    supported = FigureCanvasBase.get_supported_filetypes()
    if fmt not in supported:
        known = ", ".join(sorted(supported))
        raise ValueError(f"Unknown save format {fmt!r}; known formats: {known}.")
    _STATE.save_format = fmt


def active_configuration() -> Configuration:
    """Return the active Configuration, failing when none has been selected."""
    if _STATE.configuration is None:
        raise RuntimeError("No Configuration is active; call set_config() first.")
    return _STATE.configuration


def save_format() -> str:
    """Return the selected save format."""
    return _STATE.save_format
