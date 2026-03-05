"""chain_splitter_tool.launcher

Entrypoint for Chain Splitter.
"""
from __future__ import annotations

from .state import new_state
from .ui import create_ui


def launch():
    """Launch the Chain Splitter UI."""
    return create_ui(new_state())
