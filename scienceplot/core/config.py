
from typing import Any
import matplotlib as mpl

mpl.use('Agg')
mpl.set_loglevel('error')

_STATE: dict[str, dict[str, Any]] = {'config': {}}

_CONFIGURATIONS: dict[str, dict[str, Any]] = {
    'arxiv': {
        'textWidth': 6.50,
        'font': {
            'family': 'serif',
            'serif': 'Computer Modern',
            'size': {'label': 10, 'tick': 9, 'legend': 9},
        },
        'line': {'width': 1.2},
        'spacing': {'horizontal': 0.20, 'vertical': 0.20},
        'margin': {'vertical': 0.05},
        'elements': {
            'leftInfo':   0.55,
            'rightInfo':  0.30,
            'botInfo':    0.40,
            'topInfo':    0.20,
            'cbarGap':    0.05,
            'cbarWidth':  0.05,
            'cbarRight':  0.70,
            'default':    0.05,
        },
    },
    'JFM': {
        'textWidth': 5.34,
        'font': {
            'family': 'serif',
            'serif': 'Times New Roman',
            'size': {'label': 10, 'tick': 9, 'legend': 9},
        },
        'line': {'width': 1.2},
        'spacing': {'horizontal': 0.20, 'vertical': 0.20},
        'margin': {'vertical': 0.05},
        'elements': {
            'leftInfo':   0.55,
            'rightInfo':  0.30,
            'botInfo':    0.40,
            'topInfo':    0.20,
            'cbarGap':    0.05,
            'cbarWidth':  0.05,
            'cbarRight':  0.70,
            'default':    0.05,
        },
    }
}


def get() -> dict[str, Any]:
    if not _STATE['config']:
        raise RuntimeError('No config loaded; call set_config() first.')
    else:
        return _STATE['config']


def set_config(name: str):
    if name not in _CONFIGURATIONS.keys():
        raise ValueError(f'Unknown configuration "{name}". Available: {list(_CONFIGURATIONS.keys())}')

    _STATE['config'] = _CONFIGURATIONS[name]
    set_mpl_defaults()


def set_mpl_defaults():
    serif = _STATE['config']['font']['serif']
    preamble = r'\usepackage{xcolor}' + '\n' + r'\usepackage{bm}'
    if serif == 'Times New Roman':
        preamble += '\n' + r'\usepackage{newtxtext}' + '\n' + r'\usepackage{newtxmath}'

    mpl.rcParams.update({
        'text.usetex': True,
        'font.family': _STATE['config']['font']['family'],
        'font.serif': [serif],
        'text.latex.preamble': preamble,
        'font.size': _STATE['config']['font']['size']['label'],
        'axes.labelsize': _STATE['config']['font']['size']['label'],
        'xtick.labelsize': _STATE['config']['font']['size']['tick'],
        'ytick.labelsize': _STATE['config']['font']['size']['tick'],
        'legend.fontsize': _STATE['config']['font']['size']['legend'],
        'lines.linewidth': _STATE['config']['line']['width'],
        'lines.dash_capstyle': 'round'
    })
