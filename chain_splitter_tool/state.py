"""chain_splitter_tool.state

Holds runtime state for the UI session.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class UIState:
    selected_joints: List[str]
    first_joint_text: Optional[str]
    last_joint_text: Optional[str]


def new_state() -> UIState:
    return UIState(selected_joints=[], first_joint_text=None, last_joint_text=None)
