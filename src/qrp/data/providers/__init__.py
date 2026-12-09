# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Built-in data providers."""

from .akshare import AkshareProvider
from .fred import FredProvider
from .tushare import TushareProvider

__all__ = ["AkshareProvider", "FredProvider", "TushareProvider"]
