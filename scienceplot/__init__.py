__author__ = 'Arthur Couteau <acouteau@ethz.ch>'
__license__ = 'GNU Lesser GPL version 3 or any later version'

from .core import set_config, overwrite_config_key, Canvas, Image
from .utils import colors, grids

__all__ = ['colors', 'grids', 'set_config', 'overwrite_config_key', 'Canvas', 'Image']
