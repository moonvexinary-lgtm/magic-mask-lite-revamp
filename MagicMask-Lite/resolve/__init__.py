"""
MagicMask-Lite Resolve API Package.

This package provides the foundation for connecting MagicMask-Lite
to DaVinci Resolve using the official scripting API.
"""

from .resolve_api import connect_to_resolve, get_resolve_instance, GetResolve
from .media import (
    get_current_clip,
    get_timeline_media,
    get_media_path,
    validate_media,
    get_media_info
)

__all__ = [
    "connect_to_resolve",
    "get_resolve_instance", 
    "GetResolve",
    "get_current_clip",
    "get_timeline_media",
    "get_media_path",
    "validate_media",
    "get_media_info"
]
