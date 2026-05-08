# `unreal.AnimNode_BlendListByInt`

_class_ unreal.AnimNode_BlendListByInt( _blend_pose=[]_, _blend_time=[]_, _transition_type=BlendListTransitionType.STANDARD_BLEND_, _active_child_index=0_)

Bases: `unreal.AnimNode_BlendListBase`

Blend list node; has many children

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_BlendListByInt.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `active_child_index` (int32): [Read-Write] Active Child Index

- `blend_pose` (Array(PoseLink)): [Read-Write] Blend Pose

- `blend_profile` (BlendProfile): [Read-Write] Blend Profile

- `blend_time` (Array(float)): [Read-Write] Blend Time

- `blend_type` (AlphaBlendOption): [Read-Write] Blend Type

- `custom_blend_curve` (CurveFloat): [Read-Write] Custom Blend Curve

- `reset_child_on_activation` (bool): [Read-Write] This reinitializes child pose when re-activated. For example, when active child changes

- `transition_type` (BlendListTransitionType): [Read-Write] Transition Type

_property_ active_child_index

[Read-Write] Active Child Index

Type

(int32)
