"""Módulos principais do conector"""

from .authentication import TokenManager
from .connection import WebSocketConnection

__all__ = ["TokenManager", "WebSocketConnection"]

