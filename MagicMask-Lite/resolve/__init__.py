"""
MagicMask-Lite Resolve API Package.

This package provides the foundation for connecting MagicMask-Lite
to DaVinci Resolve using the official scripting API.
"""

from .resolve_api import connect_to_resolve, get_resolve_instance

__all__ = ["connect_to_resolve", "get_resolve_instance"]
