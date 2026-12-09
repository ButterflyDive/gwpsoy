# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Canonical data contracts, providers, and storage."""

from .contracts import (
    DataContractError,
    normalize_cn_instrument_symbol,
    normalize_cn_symbol,
    validate_dataset,
)
from .providers.base import FetchResult, ProviderError
from .storage import ParquetLake

__all__ = [
    "DataContractError",
    "FetchResult",
    "ParquetLake",
    "ProviderError",
    "normalize_cn_instrument_symbol",
    "normalize_cn_symbol",
    "validate_dataset",
]
