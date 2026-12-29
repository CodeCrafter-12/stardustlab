"""Single source of truth for the stardustlab version."""

__all__ = ["__version__", "__version_info__"]

# Change only this tuple when releasing a new version.
__version_info__ = (1, 0, 0)
__version__ = ".".join(map(str, __version_info__))
