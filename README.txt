Chain Splitter (Modular)

INSTALLATION IN MAYA
--------------------
1. Extract the ZIP file.
2. In Maya, drag install_chain_splitter.py onto the viewport.
3. The installer copies ChainSplitter_Launcher.py and the
   chain_splitter_tool package into Maya's user scripts folder.
4. A Chain Splitter button is added to the currently selected Shelf.

The installer can be run again to replace/update the installed files.
It does not modify the tool's chain-splitting logic.

MANUAL LAUNCH
-------------
If you prefer, add Maya's user scripts folder to sys.path and run:

    import ChainSplitter_Launcher
    ChainSplitter_Launcher.launch()

PACKAGE CONTENTS
----------------
- install_chain_splitter.py : drag-and-drop installer
- ChainSplitter_Launcher.py : launcher
- chain_splitter_tool/      : modular tool package

FEATURES
--------
- Builds a complete joint chain from the selected first joint.
- Inserts 1 to 50 evenly spaced joints into every chain segment.
- Shows the detected first and last joints before splitting.
- Keeps the original chain hierarchy after inserting new joints.
- Provides warnings for missing, invalid, or too-short joint selections.

LICENSE
-------
This project is licensed under the MIT License.

Copyright (c) 2026 "JBMOL"

See the LICENSE file for the full license text.
