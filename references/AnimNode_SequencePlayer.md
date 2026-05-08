# `unreal.AnimNode_SequencePlayer`

_class_ unreal.AnimNode_SequencePlayer( _ignore_for_relevancy_test=False_, _blend_weight=0.0_, _internal_time_accumulator=0.0_, _sequence=None_, _play_rate_basis=1.0_, _play_rate=1.0_, _play_rate_scale_bias_clamp=[False,False,False,[0.0,1.0],[0.0,1.0],1.0,0.0,0.0,1.0,10.0,10.0]_, _start_position=0.0_, _loop_animation=True_)

Bases: `unreal.AnimNode_AssetPlayerBase`

Sequence player node

**C++ Source:**

- **Module**: Engine

- **File**: AnimNode_SequencePlayer.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `blend_weight` (float): [Read-Write] Last encountered blendweight for this node

- `ignore_for_relevancy_test` (bool): [Read-Write] If true, “Relevant anim” nodes that look for the highest weighted animation in a state will ignore
this node

- `internal_time_accumulator` (float): [Read-Write] Accumulated time used to reference the asset in this node

- `loop_animation` (bool): [Read-Write] Should the animation continue looping when it reaches the end?

- `play_rate` (float): [Read-Write] The play rate multiplier. Can be negative, which will cause the animation to play in reverse.

- `play_rate_basis` (float): [Read-Write] The Basis in which the PlayRate is expressed in. This is used to rescale PlayRate inputs.
For example a Basis of 100 means that the PlayRate input will be divided by 100.

- `play_rate_scale_bias_clamp` (InputScaleBiasClamp): [Read-Write] Additional scaling, offsetting and clamping of PlayRate input.
Performed after PlayRateBasis.

- `sequence` (AnimSequenceBase): [Read-Write] The animation sequence asset to play

- `start_position` (float): [Read-Write] The start up position, it only applies when reinitialized
if you loop, it will still start from 0.f after finishing the round

_property_ loop_animation

[Read-Write] Should the animation continue looping when it reaches the end?

Type

( bool)

_property_ play_rate

[Read-Write] The play rate multiplier. Can be negative, which will cause the animation to play in reverse.

Type

( float)

_property_ play_rate_basis

[Read-Write] The Basis in which the PlayRate is expressed in. This is used to rescale PlayRate inputs.
For example a Basis of 100 means that the PlayRate input will be divided by 100.

Type

( float)

_property_ play_rate_scale_bias_clamp

[Read-Write] Additional scaling, offsetting and clamping of PlayRate input.
Performed after PlayRateBasis.

Type

( InputScaleBiasClamp)

_property_ sequence

[Read-Write] The animation sequence asset to play

Type

( AnimSequenceBase)

_property_ start_position

[Read-Write] The start up position, it only applies when reinitialized
if you loop, it will still start from 0.f after finishing the round

Type

( float)
