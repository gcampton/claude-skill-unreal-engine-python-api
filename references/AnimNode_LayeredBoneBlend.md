# `unreal.AnimNode_LayeredBoneBlend`

_class_ unreal.AnimNode_LayeredBoneBlend( _base_pose=[]_, _blend_poses=[]_, _blend_weights=[]_, _mesh_space_rotation_blend=False_, _mesh_space_scale_blend=False_, _curve_blend_option=CurveBlendOption.OVERRIDE_, _lod_threshold=-1_)

Bases: `unreal.AnimNode_Base`

Layered blend (per bone); has dynamic number of blendposes that can blend per different bone sets

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_LayeredBoneBlend.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `base_pose` (PoseLink): [Read-Write] The source pose

- `blend_poses` (Array(PoseLink)): [Read-Write] Each layer’s blended pose

- `blend_root_motion_based_on_root_bone` (bool): [Read-Write] Whether to incorporate the per-bone blend weight of the root bone when lending root motion

- `blend_weights` (Array(float)): [Read-Write] The weights of each layer

- `curve_blend_option` (CurveBlendOption): [Read-Write] How to blend the layers together

- `layer_setup` (Array(InputBlendPose)): [Read-Write] Configuration for the parts of the skeleton to blend for each layer. Allows
certain parts of the tree to be blended out or omitted from the pose.

- `lod_threshold` (int32): [Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

- `mesh_space_rotation_blend` (bool): [Read-Write] Whether to blend bone rotations in mesh space or in local space

- `mesh_space_scale_blend` (bool): [Read-Write] Whether to blend bone scales in mesh space or in local space

_property_ base_pose

[Read-Write] The source pose

Type

( PoseLink)

_property_ blend_poses

[Read-Write] Each layer’s blended pose

Type

( Array( PoseLink))

_property_ blend_weights

[Read-Write] The weights of each layer

Type

( Array( float))

_property_ curve_blend_option

[Read-Write] How to blend the layers together

Type

( CurveBlendOption)

_property_ lod_threshold

[Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

Type

(int32)

_property_ mesh_space_rotation_blend

[Read-Write] Whether to blend bone rotations in mesh space or in local space

Type

( bool)

_property_ mesh_space_scale_blend

[Read-Write] Whether to blend bone scales in mesh space or in local space

Type

( bool)
