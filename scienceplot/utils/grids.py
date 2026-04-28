import numpy as np


def linear_1D(vmin: float, vmax: float, n_levels: int = 33):
    return np.linspace(vmin, vmax, n_levels)


def symlinear_1D(vmax: float, n_levels: int = 50):
    return np.linspace(-vmax, vmax, n_levels)


def log_1D(vmin: float, vmax: float, n_levels: int = 16):
    return np.logspace(np.log10(vmin), np.log10(vmax), n_levels)


def symlog_1D(linthresh: float, vmax: float, n_levels: int = 33):
    pos_levels = np.logspace(np.log10(linthresh), np.log10(vmax), n_levels//2)
    neg_levels = -pos_levels[::-1]
    return np.concatenate([neg_levels, [0], pos_levels])
