# `unreal.AnimNode_BlendSpacePlayer`

_class_ unreal.AnimNode_BlendSpacePlayer( _ignore_for_relevancy_test=False_, _blend_weight=0.0_, _internal_time_accumulator=0.0_, _x=0.0_, _y=0.0_, _z=0.0_, _play_rate=1.0_, _loop=True_, _reset_play_time_when_blend_space_changes=True_, _start_position=0.0_, _blend_space=None_)

Bases: `unreal.AnimNode_AssetPlayerBase`

TODO:: Comment

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_BlendSpacePlayer.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `blend_space` (BlendSpaceBase): [Read-Write] The blendspace asset to play

- `blend_weight` (float): [Read-Write] Last encountered blendweight for this node

- `ignore_for_relevancy_test` (bool): [Read-Write] If true, “Relevant anim” nodes that look for the highest weighted animation in a state will ignore
this node

- `internal_time_accumulator` (float): [Read-Write] Accumulated time used to reference the asset in this node

- `loop` (bool): [Read-Write] Should the animation continue looping when it reaches the end?

- `play_rate` (float): [Read-Write] The play rate multiplier. Can be negative, which will cause the animation to play in reverse.

- `reset_play_time_when_blend_space_changes` (bool): [Read-Write] Whether we should reset the current play time when the blend space changes

- `start_position` (float): [Read-Write] The start up position in [0, 1], it only applies when reinitialized
if you loop, it will still start from 0.f after finishing the round

- `x` (float): [Read-Write] The X coordinate to sample in the blendspace

- `y` (float): [Read-Write] The Y coordinate to sample in the blendspace

- `z` (float): [Read-Write] The Z coordinate to sample in the blendspace

_property_ blend_space

[Read-Write] The blendspace asset to play

Type

( BlendSpaceBase)

_property_ loop

[Read-Write] Should the animation continue looping when it reaches the end?

Type

( bool)

_property_ play_rate

[Read-Write] The play rate multiplier. Can be negative, which will cause the animation to play in reverse.

Type

( float)

_property_ reset_play_time_when_blend_space_changes

[Read-Write] Whether we should reset the current play time when the blend space changes

Type

( bool)

_property_ start_position

[Read-Write] The start up position in [0, 1], it only applies when reinitialized
if you loop, it will still start from 0.f after finishing the round

Type

( float)

_property_ x

[Read-Write] The X coordinate to sample in the blendspace

Type

( float)

_property_ y

[Read-Write] The Y coordinate to sample in the blendspace

Type

( float)

_property_ z

[Read-Write] The Z coordinate to sample in the blendspace

Type

( float)
