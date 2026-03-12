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

p = r"Toolkit/HoldFetch_Launcher.py"  # Update to your actual path

spec = importlib.util.spec_from_file_location("ChainSplitter_Launcher", p)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)

mod.launch()
"""

from __future__ import annotations

import os
import sys
import importlib


def _ensure_package_on_syspath():
    tool_dir = os.path.dirname(os.path.abspath(__file__))
    if tool_dir not in sys.path:
        sys.path.insert(0, tool_dir)
    return tool_dir


def launch():
    _ensure_package_on_syspath()

    package_name = "chain_splitter_tool"

    for module_name in list(sys.modules):
        if module_name.startswith(package_name):
            importlib.reload(sys.modules[module_name])

    from chain_splitter_tool import launcher as pkg_launcher
    return pkg_launcher.launch()


if __name__ == "__main__":
    launch()