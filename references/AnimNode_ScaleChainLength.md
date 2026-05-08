# `unreal.AnimNode_ScaleChainLength`

_class_ unreal.AnimNode_ScaleChainLength( _default_chain_length=0.0_, _target_location=[0.0,0.0,0.0]_, _alpha=1.0_)

Bases: `unreal.AnimNode_Base`

Scale the length of a chain of bones.

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_ScaleChainLength.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `alpha` (float): [Read-Write] Alpha

- `alpha_scale_bias` (InputScaleBias): [Read-Write] Alpha Scale Bias

- `chain_end_bone` (BoneReference): [Read-Write] Chain End Bone

- `chain_initial_length` (ScaleChainInitialLength): [Read-Write] Chain Initial Length

- `chain_start_bone` (BoneReference): [Read-Write] Chain Start Bone

- `default_chain_length` (float): [Read-Write] Default chain length, as animated.

- `input_pose` (PoseLink): [Read-Write] Input Pose

- `target_location` (Vector): [Read-Write] Target Location

_property_ alpha

[Read-Write] Alpha

Type

( float)

_property_ default_chain_length

[Read-Write] Default chain length, as animated.

Type

( float)

_property_ target_location

[Read-Write] Target Location

Type

( Vector)
