"""chain_splitter_tool.core

Core logic for splitting a joint chain (maya.cmds only).
No UI code here.
"""
from __future__ import annotations

from maya import cmds # type: ignore
from typing import List, Tuple, Optional


def get_joint_chain_from_first(first_joint: str) -> List[str]:
    """Return ordered joint chain starting at first_joint down to last descendant."""
    joints = cmds.listRelatives(first_joint, allDescendents=True, type='joint') or []
    joints.append(first_joint)
    joints = list(reversed(joints))
    return joints


def validate_chain(chain: List[str]) -> Tuple[bool, str]:
    if not chain or len(chain) < 2:
        return False, "Please ensure you have selected at least two joints in the chain."
    if chain[0] == chain[-1]:
        return False, "The first and last joints are the same. Please select a valid joint chain."
    return True, ""


def split_chain(chain: List[str], divisions: int) -> Optional[str]:
    """Split each segment in `chain` into `divisions` intermediate joints.

    Returns:
        last_created_joint (str|None): last inserted joint created (for parenting last original joint).
    """
    if divisions < 1:
        cmds.warning("The number of divisions must be at least 1.")
        return None

    ok, msg = validate_chain(chain)
    if not ok:
        cmds.warning(msg)
        return None

    cmds.select(clear=True)

    original_parents = []
    for j in chain:
        parent = cmds.listRelatives(j, parent=True)
        original_parents.append(parent[0] if parent else None)

    last_created_joint = None

    try:
        for i in range(len(chain) - 1):
            start_joint = chain[i]
            end_joint = chain[i + 1]

            start_pos = cmds.xform(start_joint, query=True, translation=True, worldSpace=True)
            end_pos = cmds.xform(end_joint, query=True, translation=True, worldSpace=True)

            children = cmds.listRelatives(start_joint, children=True, type='joint') or []
            if end_joint in children:
                children.remove(end_joint)
            if children:
                cmds.delete(children)

            new_joints = [start_joint]
            cmds.select(start_joint)
            for j in range(1, divisions + 1):
                t = j / (divisions + 1)
                new_pos = [
                    start_pos[0] * (1 - t) + end_pos[0] * t,
                    start_pos[1] * (1 - t) + end_pos[1] * t,
                    start_pos[2] * (1 - t) + end_pos[2] * t
                ]
                new_joint = cmds.joint(position=new_pos)
                cmds.makeIdentity(new_joint, apply=True, translate=True, rotate=True, scale=True)
                new_joints.append(new_joint)

            cmds.parent(end_joint, new_joints[-1])
            last_created_joint = new_joints[-1]

    except Exception as e:
        cmds.warning(f"Error while splitting joint chain: {e}")
        return None

    for joint, parent in zip(chain, original_parents):
        if parent:
            try:
                cmds.parent(joint, parent)
            except Exception:
                pass

    if last_created_joint:
        last_original_joint = chain[-1]
        try:
            cmds.parent(last_original_joint, last_created_joint)
        except Exception:
            pass

    return last_created_joint
