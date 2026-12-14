"""Student identity, state, and legacy compatibility models."""

from .models import (
    DATA_ORIGINS,
    StudentRecord,
    StudentStateRecord,
    normalize_data_origin,
)

__all__ = [
    "DATA_ORIGINS",
    "StudentRecord",
    "StudentStateRecord",
    "normalize_data_origin",
]
