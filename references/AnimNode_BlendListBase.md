# `unreal.AnimNode_BlendListBase`

_class_ unreal.AnimNode_BlendListBase( _blend_pose=[]_, _blend_time=[]_, _transition_type=BlendListTransitionType.STANDARD_BLEND_)

Bases: `unreal.AnimNode_Base`

Blend list node; has many children

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_BlendListBase.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `blend_pose` (Array(PoseLink)): [Read-Write] Blend Pose

- `blend_profile` (BlendProfile): [Read-Write] Blend Profile

- `blend_time` (Array(float)): [Read-Write] Blend Time

- `blend_type` (AlphaBlendOption): [Read-Write] Blend Type

- `custom_blend_curve` (CurveFloat): [Read-Write] Custom Blend Curve

- `reset_child_on_activation` (bool): [Read-Write] This reinitializes child pose when re-activated. For example, when active child changes

- `transition_type` (BlendListTransitionType): [Read-Write] Transition Type

_property_ blend_pose

[Read-Write] Blend Pose

Type

( Array( PoseLink))

_property_ blend_time

[Read-Write] Blend Time

Type

( Array( float))

_property_ transition_type

[Read-Write] Transition Type

Type

( BlendListTransitionType)
