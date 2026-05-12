import h5py  # type: ignore
import os
import numpy as np
import torch
import pandas


def make_dir(path: str):
    os.makedirs(path, exist_ok=True)


def read_tensor_slice(file: str, tag: str, fftshift: bool = True) -> torch.Tensor:
    with h5py.File(name=f'{file}.h5', mode='r') as h5file:
        _tmp = torch.from_numpy(np.array(h5file[tag]))

    if fftshift:
        return torch.fft.fftshift(_tmp, dim=(-2, -1))
    else:
        return _tmp


def read_tensor(file: str, tag: str) -> torch.Tensor:
    with h5py.File(name=f'{file}.h5', mode='r') as h5file:
        return torch.from_numpy(np.array(h5file[tag]))


def read_validation(file: str, columnIndex: int) -> torch.Tensor:
    _data = pandas.read_csv(
        file,
        skiprows=43,
        sep='  ',
        header=None,
        engine='python'
    )

    return torch.from_numpy(_data.iloc[1:, columnIndex].to_numpy())
