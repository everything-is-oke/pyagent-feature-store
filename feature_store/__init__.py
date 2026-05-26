"""Feature store CLI that manages ML feature definitions, versioning, and online/offline serving consistency"""

from .core import FeatureStore

__all__ = ["FeatureStore"]
__version__ = "1.0.0"
