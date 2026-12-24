from importlib.metadata import version

from .apps import DEFAULT_CONFIGURATION

__version__ = version("django-better-migrations")

__all__ = ["DEFAULT_CONFIGURATION"]
