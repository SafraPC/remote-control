"""Conector Samsung TV - Biblioteca Python para controlar TVs Samsung via WebSocket"""

from .core.connector import SamsungTVConnector

# Importar comandos do arquivo commands.py na raiz
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from commands import (
    KEY_POWER, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT,
    KEY_ENTER, KEY_RETURN, KEY_HOME, KEY_MENU, KEY_BACK,
    KEY_VOLUP, KEY_VOLDOWN, KEY_MUTE,
    KEY_CHUP, KEY_CHDOWN,
    KEY_0, KEY_1, KEY_2, KEY_3, KEY_4, KEY_5, KEY_6, KEY_7, KEY_8, KEY_9,
    KEY_PLAY, KEY_PAUSE, KEY_STOP, KEY_FF, KEY_REWIND, KEY_PREV, KEY_NEXT,
    KEY_SOURCE, KEY_GUIDE, KEY_INFO, KEY_TOOLS, KEY_EXIT,
    KEY_RED, KEY_GREEN, KEY_YELLOW, KEY_BLUE,
    ALL_COMMANDS
)

__version__ = "1.0.0"

__all__ = [
    "SamsungTVConnector",
    "KEY_POWER", "KEY_UP", "KEY_DOWN", "KEY_LEFT", "KEY_RIGHT",
    "KEY_ENTER", "KEY_RETURN", "KEY_HOME", "KEY_MENU", "KEY_BACK",
    "KEY_VOLUP", "KEY_VOLDOWN", "KEY_MUTE",
    "KEY_CHUP", "KEY_CHDOWN",
    "KEY_0", "KEY_1", "KEY_2", "KEY_3", "KEY_4", "KEY_5", "KEY_6", "KEY_7", "KEY_8", "KEY_9",
    "KEY_PLAY", "KEY_PAUSE", "KEY_STOP", "KEY_FF", "KEY_REWIND", "KEY_PREV", "KEY_NEXT",
    "KEY_SOURCE", "KEY_GUIDE", "KEY_INFO", "KEY_TOOLS", "KEY_EXIT",
    "KEY_RED", "KEY_GREEN", "KEY_YELLOW", "KEY_BLUE",
    "ALL_COMMANDS"
]

