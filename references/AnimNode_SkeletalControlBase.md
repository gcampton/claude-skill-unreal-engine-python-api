# `unreal.AnimNode_SkeletalControlBase`

_class_ unreal.AnimNode_SkeletalControlBase( _component_pose=[]_, _lod_threshold=-1_, _alpha_input_type=AnimAlphaInputType.FLOAT_, _alpha_bool_enabled=True_, _alpha=1.0_, _alpha_scale_bias=[1.0,0.0]_, _alpha_bool_blend=[0.0,0.0,AlphaBlendOption.LINEAR,None]_, _alpha_curve_name='None'_, _alpha_scale_bias_clamp=[False,False,False,[0.0,1.0],[0.0,1.0],1.0,0.0,0.0,1.0,10.0,10.0]_)

Bases: `unreal.AnimNode_Base`

Anim Node Skeletal Control Base

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_SkeletalControlBase.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `alpha` (float): [Read-Write] Current strength of the skeletal control

- `alpha_bool_blend` (InputAlphaBoolBlend): [Read-Write] Alpha Bool Blend

- `alpha_bool_enabled` (bool): [Read-Write] Alpha Bool Enabled

- `alpha_curve_name` (Name): [Read-Write] Alpha Curve Name

- `alpha_input_type` (AnimAlphaInputType): [Read-Write] Alpha Input Type

- `alpha_scale_bias` (InputScaleBias): [Read-Write] Alpha Scale Bias

- `alpha_scale_bias_clamp` (InputScaleBiasClamp): [Read-Write] Alpha Scale Bias Clamp

- `component_pose` (ComponentSpacePoseLink): [Read-Write] Input link

- `lod_threshold` (int32): [Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

_property_ alpha

[Read-Write] Current strength of the skeletal control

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

_property_ component_pose

[Read-Write] Input link

Type

( ComponentSpacePoseLink)

_property_ lod_threshold

[Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

Type

(int32)
