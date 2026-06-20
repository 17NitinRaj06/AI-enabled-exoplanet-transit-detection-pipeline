"""
exopipe : AI-enabled detection & classification of exoplanet transits
         from noisy TESS light curves.
"""
from . import synthetic, preprocess, search, features, classify, fit, visualize
try:
    from . import data
except Exception:
    data = None

__all__ = ["synthetic", "data", "preprocess", "search",
           "features", "classify", "fit", "visualize"]
__version__ = "1.0"
