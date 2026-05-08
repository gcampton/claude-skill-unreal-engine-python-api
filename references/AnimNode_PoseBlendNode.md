# `unreal.AnimNode_PoseBlendNode`

_class_ unreal.AnimNode_PoseBlendNode( _ignore_for_relevancy_test=False_, _blend_weight=0.0_, _internal_time_accumulator=0.0_, _pose_asset=None_, _source_pose=[]_)

Bases: `unreal.AnimNode_PoseHandler`

Evaluates a point in an anim sequence, using a specific time input rather than advancing time internally.
Typically the playback position of the animation for this node will represent something other than time, like jump height.
This node will not trigger any notifies present in the associated sequence.

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_PoseBlendNode.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `blend_option` (AlphaBlendOption): [Read-Write] Type of blending used (Linear, Cubic, etc.)

- `blend_weight` (float): [Read-Write] Last encountered blendweight for this node

- `custom_curve` (CurveFloat): [Read-Write] If you’re using Custom BlendOption, you can specify curve

- `ignore_for_relevancy_test` (bool): [Read-Write] If true, “Relevant anim” nodes that look for the highest weighted animation in a state will ignore
this node

- `internal_time_accumulator` (float): [Read-Write] Accumulated time used to reference the asset in this node

- `pose_asset` (PoseAsset): [Read-Write] The animation sequence asset to evaluate

- `source_pose` (PoseLink): [Read-Write] Source Pose

_property_ source_pose

[Read-Write] Source Pose

Type

( PoseLink)
