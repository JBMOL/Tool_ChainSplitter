Chain Splitter V0.5 (Modular)

This is a modularized version of ChainSplitter_V05.py.

Modules:
- chain_splitter_tool/constants.py : version, UI ids
- chain_splitter_tool/state.py     : UI session state (selected chain + label controls)
- chain_splitter_tool/core.py      : core chain utilities + split_chain()
- chain_splitter_tool/ui.py        : cmds UI + callbacks
- chain_splitter_tool/launcher.py  : entrypoint launch()

Single-file launcher:
- ChainSplitter_Launcher.py (place next to the package folder)
