# `unreal.AnimNode_HandIKRetargeting`

_class_ unreal.AnimNode_HandIKRetargeting( _component_pose=[]_, _lod_threshold=-1_, _alpha_input_type=AnimAlphaInputType.FLOAT_, _alpha_bool_enabled=True_, _alpha=1.0_, _alpha_scale_bias=[1.0,0.0]_, _alpha_bool_blend=[0.0,0.0,AlphaBlendOption.LINEAR,None]_, _alpha_curve_name='None'_, _alpha_scale_bias_clamp=[False,False,False,[0.0,1.0],[0.0,1.0],1.0,0.0,0.0,1.0,10.0,10.0]_, _hand_fk_weight=0.5_)

Bases: `unreal.AnimNode_SkeletalControlBase`

Node to handle re-targeting of Hand IK bone chain.
It looks at position in Mesh Space of Left and Right IK bones, and moves Left and Right IK bones to those.
based on HandFKWeight. (0 = favor left hand, 1 = favor right hand, 0.5 = equal weight).
This is used so characters of different proportions can handle the same props.

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_HandIKRetargeting.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `alpha` (float): [Read-Write] Current strength of the skeletal control

- `alpha_bool_blend` (InputAlphaBoolBlend): [Read-Write] Alpha Bool Blend

- `alpha_bool_enabled` (bool): [Read-Write] Alpha Bool Enabled

- `alpha_curve_name` (Name): [Read-Write] Alpha Curve Name

- `alpha_input_type` (AnimAlphaInputType): [Read-Write] Alpha Input Type

- `alpha_scale_bias` (InputScaleBias): [Read-Write] Alpha Scale Bias

- `alpha_scale_bias_clamp` (InputScaleBiasClamp): [Read-Write] Alpha Scale Bias Clamp

- `component_pose` (ComponentSpacePoseLink): [Read-Write] Input link

- `hand_fk_weight` (float): [Read-Write] Which hand to favor. 0.5 is equal weight for both, 1 = right hand, 0 = left hand.

- `ik_bones_to_move` (Array(BoneReference)): [Read-Write] IK Bones to move.

- `left_hand_fk` (BoneReference): [Read-Write] Bone for Left Hand FK

- `left_hand_ik` (BoneReference): [Read-Write] Bone for Left Hand IK

- `lod_threshold` (int32): [Read-Write] * Max LOD that this node is allowed to run
\* For example if you have LODThreadhold to be 2, it will run until LOD 2 (based on 0 index)
\* when the component LOD becomes 3, it will stop update/evaluate
\* currently transition would be issue and that has to be re-visited

- `right_hand_fk` (BoneReference): [Read-Write] Bone for Right Hand FK

- `right_hand_ik` (BoneReference): [Read-Write] Bone for Right Hand IK

_property_ hand_fk_weight

[Read-Write] Which hand to favor. 0.5 is equal weight for both, 1 = right hand, 0 = left hand.

Type

( float)
