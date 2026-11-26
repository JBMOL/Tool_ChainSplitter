"""
Chain Splitter installer for Autodesk Maya.

Drag this file onto the Maya viewport to install Chain Splitter.
The installer copies the launcher and package to Maya's user scripts
directory and creates a button in the currently selected Shelf.
"""

from __future__ import print_function

import os
import shutil
import traceback


TOOL_NAME = "Chain Splitter"
PACKAGE_NAME = "chain_splitter_tool"
LAUNCHER_NAME = "ChainSplitter_Launcher.py"
SHELF_LABEL = "Chain Splitter"
ICON_FILENAME = "chainIcon.png"


def _maya_modules():
    try:
        from maya import cmds
        from maya import mel
        return cmds, mel
    except Exception:
        raise RuntimeError(
            "This installer must be run inside Autodesk Maya. "
            "Drag install_chain_splitter.py onto the Maya viewport."
        )


def _install_files(cmds):
    source_dir = os.path.dirname(os.path.abspath(__file__))
    scripts_dir = cmds.internalVar(userScriptDir=True)
    scripts_dir = os.path.normpath(scripts_dir)

    source_launcher = os.path.join(source_dir, LAUNCHER_NAME)
    source_package = os.path.join(source_dir, PACKAGE_NAME)
    source_icon = os.path.join(source_dir, "icons", ICON_FILENAME)

    if not os.path.isfile(source_launcher):
        raise RuntimeError("Could not find {}".format(LAUNCHER_NAME))
    if not os.path.isdir(source_package):
        raise RuntimeError("Could not find the {} package".format(PACKAGE_NAME))
    if not os.path.isfile(source_icon):
        raise RuntimeError("Could not find {}".format(ICON_FILENAME))

    if not os.path.isdir(scripts_dir):
        os.makedirs(scripts_dir)

    destination_launcher = os.path.join(scripts_dir, LAUNCHER_NAME)
    destination_package = os.path.join(scripts_dir, PACKAGE_NAME)

    # Replace the installed files so re-running the installer updates the tool.
    if os.path.isdir(destination_package):
        shutil.rmtree(destination_package)
    elif os.path.exists(destination_package):
        os.remove(destination_package)

    shutil.copytree(
        source_package,
        destination_package,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git")
    )
    shutil.copy2(source_launcher, destination_launcher)

    icons_dir = cmds.internalVar(userBitmapsDir=True)
    if not os.path.isdir(icons_dir):
        os.makedirs(icons_dir)
    shutil.copy2(source_icon, os.path.join(icons_dir, ICON_FILENAME))

    return scripts_dir


def _create_shelf_button(cmds, mel):
    command = (
        "import sys, importlib\n"
        "import maya.cmds as cmds\n"
        "scripts_dir = cmds.internalVar(userScriptDir=True)\n"
        "if scripts_dir not in sys.path:\n"
        "    sys.path.insert(0, scripts_dir)\n"
        "import ChainSplitter_Launcher\n"
        "importlib.reload(ChainSplitter_Launcher)\n"
        "ChainSplitter_Launcher.launch()"
    )

    shelf_name = None
    try:
        shelf_name = cmds.shelfTabLayout("ShelfLayout", query=True, selectTab=True)
    except Exception:
        shelf_name = None

    if not shelf_name:
        try:
            shelf_name = mel.eval('$tmp = $gShelfTopLevel')
            shelf_name = cmds.shelfTabLayout(
                shelf_name, query=True, selectTab=True
            )
        except Exception:
            shelf_name = None

    if not shelf_name or not cmds.shelfLayout(shelf_name, exists=True):
        raise RuntimeError(
            "Files were installed, but Maya's selected Shelf could not be found. "
            "You can still launch the tool from the Script Editor."
        )

    # Remove an existing button with the same annotation to avoid duplicates.
    for child in cmds.shelfLayout(shelf_name, query=True, childArray=True) or []:
        try:
            annotation = cmds.shelfButton(child, query=True, annotation=True)
            if annotation == "Launch Chain Splitter":
                cmds.deleteUI(child)
        except Exception:
            pass

    cmds.shelfButton(
        parent=shelf_name,
        label=SHELF_LABEL,
        annotation="Launch Chain Splitter",
        image=ICON_FILENAME,
        sourceType="python",
        command=command
    )


def install():
    cmds, mel = _maya_modules()
    scripts_dir = _install_files(cmds)

    shelf_message = ""
    try:
        _create_shelf_button(cmds, mel)
        shelf_message = "\nA Chain Splitter button was added to the selected Shelf."
    except Exception as shelf_error:
        shelf_message = (
            "\nFiles were installed, but the Shelf button could not be created: "
            "{}".format(shelf_error)
        )

    message = (
        "Chain Splitter installed successfully.\n\n"
        "Location: {}".format(scripts_dir)
    ) + shelf_message

    try:
        cmds.confirmDialog(
            title="Chain Splitter Installer",
            message=message,
            button=["OK"],
            defaultButton="OK"
        )
    except Exception:
        print(message)

    return True


def onMayaDroppedPythonFile(*args):
    """Maya calls this when the installer is dropped onto the viewport."""
    try:
        install()
    except Exception as error:
        details = traceback.format_exc()
        try:
            cmds, _ = _maya_modules()
            cmds.confirmDialog(
                title="Chain Splitter Installation Error",
                message="Installation failed:\\n{}".format(error),
                button=["OK"],
                defaultButton="OK"
            )
        except Exception:
            print("Chain Splitter installation failed: {}".format(error))
            print(details)
        raise
