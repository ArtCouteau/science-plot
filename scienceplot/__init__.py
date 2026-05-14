__author__ = 'Arthur Couteau <acouteau@ethz.ch>'
__license__ = 'GNU Lesser GPL version 3 or any later version'

from .core import set_config, Canvas, Image, Line
from .utils import colors, element, grids, io
from . import format

__all__ = [
    'colors', 'element', 'format', 'grids', 'io',
    'set_config',
    'Canvas', 'Image', 'Line'
]
