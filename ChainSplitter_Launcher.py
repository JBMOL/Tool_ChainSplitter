"""
Single-file Launcher for Chain Splitter V0.5 (modular)

Place this file next to the `chain_splitter_tool/` folder.

Expected folder layout:
- ChainSplitter_Launcher.py
- chain_splitter_tool/
    - __init__.py
    - constants.py
    - state.py
    - core.py
    - ui.py
    - launcher.py

Usage from Maya (Script Editor / Shelf):
---------------------------------------
import importlib.util, sys

p = r"E:/00_Programas/AutodeskMaya/Maya2026/Tools/00_Tools/2026/Tool_ChainSplitter/ChainSplitter_Launcher.py"

spec = importlib.util.spec_from_file_location("ChainSplitter_Launcher", p)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)

mod.launch()
"""

from __future__ import annotations

import os
import sys


def _ensure_package_on_syspath():
    tool_dir = os.path.dirname(os.path.abspath(__file__))
    if tool_dir not in sys.path:
        sys.path.insert(0, tool_dir)
    return tool_dir


def launch():
    _ensure_package_on_syspath()
    from chain_splitter_tool import launcher as pkg_launcher
    return pkg_launcher.launch()


if __name__ == "__main__":
    launch()
