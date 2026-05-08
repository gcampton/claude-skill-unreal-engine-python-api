# `unreal.AnimNode_RotationOffsetBlendSpace`

_class_ unreal.AnimNode_RotationOffsetBlendSpace( _ignore_for_relevancy_test=False_, _blend_weight=0.0_, _internal_time_accumulator=0.0_, _x=0.0_, _y=0.0_, _z=0.0_, _play_rate=1.0_, _loop=True_, _reset_play_time_when_blend_space_changes=True_, _start_position=0.0_, _blend_space=None_, _base_pose=[]_, _lod_threshold=-1_, _alpha=1.0_, _alpha_scale_bias=[1.0,0.0]_, _alpha_bool_blend=[0.0,0.0,AlphaBlendOption.LINEAR,None]_, _alpha_curve_name='None'_, _alpha_scale_bias_clamp=[False,False,False,[0.0,1.0],[0.0,1.0],1.0,0.0,0.0,1.0,10.0,10.0]_, _alpha_input_type=AnimAlphaInputType.FLOAT_, _alpha_bool_enabled=False_)

Bases: `unreal.AnimNode_BlendSpacePlayer`

TODO:: Comment

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_RotationOffsetBlendSpace.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `alpha` (float): [Read-Write] Current strength of the AimOffset

- `alpha_bool_blend` (InputAlphaBoolBlend): [Read-Write] Alpha Bool Blend

- `alpha_bool_enabled` (bool): [Read-Write] Alpha Bool Enabled

- `alpha_curve_name` (Name): [Read-Write] Alpha Curve Name

- `alpha_input_type` (AnimAlphaInputType): [Read-Write] Alpha Input Type

- `alpha_scale_bias` (InputScaleBias): [Read-Write] Alpha Scale Bias

- `alpha_scale_bias_clamp` (InputScaleBiasClamp): [Read-Write] Alpha Scale Bias Clamp

- `base_pose` (PoseLink): [Read-Write] Base Pose

- `blend_space` (BlendSpaceBase): [Read-Write] The blendspace asset to play

- `blend_weight` (float): [Read-Write] Last encountered blendweight for this node

- `ignore_for_relevancy_test` (bool): [Read-Write] If true, “Relevant anim” nodes that look for the highest weighted animation in a state will ignore
this node

- `internal_time_accumulator` (float): [Read-Write] Accumulated time used to reference the asset in this node

- `lod_threshold` (int32): [Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

- `loop` (bool): [Read-Write] Should the animation continue looping when it reaches the end?

- `play_rate` (float): [Read-Write] The play rate multiplier. Can be negative, which will cause the animation to play in reverse.

- `reset_play_time_when_blend_space_changes` (bool): [Read-Write] Whether we should reset the current play time when the blend space changes

- `start_position` (float): [Read-Write] The start up position in [0, 1], it only applies when reinitialized
if you loop, it will still start from 0.f after finishing the round

- `x` (float): [Read-Write] The X coordinate to sample in the blendspace

- `y` (float): [Read-Write] The Y coordinate to sample in the blendspace

- `z` (float): [Read-Write] The Z coordinate to sample in the blendspace

_property_ alpha

[Read-Write] Current strength of the AimOffset

Type

( float)

_property_ alpha_bool_blend

[Read-Write] Alpha Bool Blend

Type

( InputAlphaBoolBlend)

_property_ alpha_bool_enabled

[Read-Write] Alpha Bool Enabled

Type

( bool)

_property_ alpha_curve_name

[Read-Write] Alpha Curve Name

Type

( Name)

_property_ alpha_input_type

[Read-Write] Alpha Input Type

Type

( AnimAlphaInputType)

_property_ alpha_scale_bias

[Read-Write] Alpha Scale Bias

Type

( InputScaleBias)

_property_ alpha_scale_bias_clamp

[Read-Write] Alpha Scale Bias Clamp

Type

( InputScaleBiasClamp)

_property_ base_pose

[Read-Write] Base Pose

Type

( PoseLink)

_property_ lod_threshold

[Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

Type

(int32)
