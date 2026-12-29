"""stardustlab: explore, compare and visualise astronomical data.

For the love of all things space.
"""

import logging

from ._version import __version__, __version_info__

# Libraries should not configure logging; the application decides.
logging.getLogger(__name__).addHandler(logging.NullHandler())

__all__ = ["__version__", "__version_info__"]
