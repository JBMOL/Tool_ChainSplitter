"""chain_splitter_tool.ui

Maya cmds UI for Chain Splitter.
"""
from __future__ import annotations

from maya import cmds # type: ignore

from .constants import (
    TOOL_VERSION,
    TOOL_DATE,
    TOOL_AUTHOR,
    WINDOW_NAME,
    DIV_SLIDER_NAME,
)

from .state import UIState, new_state
from . import core

def create_ui(state: UIState | None = None):
    """Create the Chain Splitter UI and return the state."""
    if state is None:
        state = new_state()

    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)

    window = cmds.window(
        WINDOW_NAME,
        title=f"Chain Splitter V{TOOL_VERSION}",
        widthHeight=(400, 780),
        sizeable=False
    )

    cmds.columnLayout(adjustableColumn=True)

    cmds.text(
        label=f"{TOOL_AUTHOR}",
        align='center',
        font="smallPlainLabelFont"
    )

    cmds.text(
        label=f"v{TOOL_VERSION} | {TOOL_DATE}",
        align='center',
        font="smallPlainLabelFont"
    )


    cmds.separator(style='in', height=10)
    cmds.text(label="Ensure you select the first joint manually")
    cmds.separator(style='in', height=10)

    cmds.button(
        label="Select Joint Chain / Update Selection",
        command=lambda *_: update_selection(state)
    )

    cmds.separator(style='in', height=10)
    cmds.text(label="Select the number of divisions:")
    cmds.intSliderGrp(
        DIV_SLIDER_NAME,
        field=True,
        minValue=1,
        maxValue=50,
        value=1
    )

    cmds.separator(style='in', height=10)
    cmds.button(
        label="Split Chain",
        command=lambda *_: execute_split(
            state,
            cmds.intSliderGrp(DIV_SLIDER_NAME, query=True, value=True)
        )
    )
    cmds.separator(style='in', height=10)

    cmds.rowLayout(numberOfColumns=2, adjustableColumn=2)
    cmds.text(label="First Joint:")
    state.first_joint_text = cmds.text(label="None", width=120)
    cmds.setParent("..")

    cmds.rowLayout(numberOfColumns=2, adjustableColumn=2)
    cmds.text(label="Last Joint:")
    state.last_joint_text = cmds.text(label="None", width=120)
    cmds.setParent("..")

    cmds.separator(style='in', height=5)

    cmds.showWindow(window)
    return state

def update_selection(state: UIState, *_):
    current_selection = cmds.ls(selection=True, type='joint')
    if not current_selection:
        cmds.warning("No joints selected. Please select the first joint of the hierarchy.")
        return

    first_joint = current_selection[0]
    state.selected_joints = core.get_joint_chain_from_first(first_joint)

    cmds.select(state.selected_joints, replace=True)

    if state.first_joint_text:
        cmds.text(state.first_joint_text, edit=True, label=f"{first_joint}")
    if state.last_joint_text:
        cmds.text(state.last_joint_text, edit=True, label=f"{state.selected_joints[-1]}")

    if first_joint == state.selected_joints[-1]:
        cmds.warning("The first and last joints are the same. Please select a valid joint chain.")


def execute_split(state: UIState, divisions: int, *_):
    if not state.selected_joints or len(state.selected_joints) < 2:
        cmds.warning("Please ensure you have selected at least two joints in the chain.")
        return
    core.split_chain(state.selected_joints, divisions)
