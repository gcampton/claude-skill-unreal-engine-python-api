# `unreal.AnimNode_TwoWayBlend`

_class_ unreal.AnimNode_TwoWayBlend( _a=[]_, _b=[]_, _alpha_input_type=AnimAlphaInputType.FLOAT_, _alpha_bool_enabled=True_, _alpha=0.0_, _alpha_scale_bias=[1.0,0.0]_, _alpha_bool_blend=[0.0,0.0,AlphaBlendOption.LINEAR,None]_, _alpha_curve_name='None'_, _alpha_scale_bias_clamp=[False,False,False,[0.0,1.0],[0.0,1.0],1.0,0.0,0.0,1.0,10.0,10.0]_)

Bases: `unreal.AnimNode_Base`

This represents a baked transition

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_TwoWayBlend.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `a` (PoseLink): [Read-Write] A

- `alpha` (float): [Read-Write] The float value that controls the alpha blending when the alpha input type is set to ‘Float’

- `alpha_bool_blend` (InputAlphaBoolBlend): [Read-Write] Alpha Bool Blend

- `alpha_bool_enabled` (bool): [Read-Write] The boolean value that controls the alpha blending when the alpha input type is set to ‘Bool’

- `alpha_curve_name` (Name): [Read-Write] The animation curve that controls the alpha blending when the alpha input type is set to ‘Curve’

- `alpha_input_type` (AnimAlphaInputType): [Read-Write] The data type used to control the alpha blending between the A and B poses.

Note: Changing this value will disconnect alpha input pins.

- `alpha_scale_bias` (InputScaleBias): [Read-Write] Alpha Scale Bias

- `alpha_scale_bias_clamp` (InputScaleBiasClamp): [Read-Write] Alpha Scale Bias Clamp

- `b` (PoseLink): [Read-Write] B

- `reset_child_on_activation` (bool): [Read-Write] This reinitializes child pose when re-activated. For example, when active child changes

_property_ a

[Read-Write] A

Type

( PoseLink)

_property_ alpha

[Read-Write] The float value that controls the alpha blending when the alpha input type is set to ‘Float’

Type

( float)

_property_ alpha_bool_blend

[Read-Write] Alpha Bool Blend

Type

( InputAlphaBoolBlend)

_property_ alpha_bool_enabled

[Read-Write] The boolean value that controls the alpha blending when the alpha input type is set to ‘Bool’

Type

( bool)

_property_ alpha_curve_name

[Read-Write] The animation curve that controls the alpha blending when the alpha input type is set to ‘Curve’

Type

( Name)

_property_ alpha_input_type

[Read-Write] The data type used to control the alpha blending between the A and B poses.
Note: Changing this value will disconnect alpha input pins.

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

_property_ b

[Read-Write] B

Type

( PoseLink)
