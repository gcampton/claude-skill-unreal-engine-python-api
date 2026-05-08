# `unreal.AnimNode_SequenceEvaluator`

_class_ unreal.AnimNode_SequenceEvaluator( _ignore_for_relevancy_test=False_, _blend_weight=0.0_, _internal_time_accumulator=0.0_, _sequence=None_, _explicit_time=0.0_, _should_loop=False_, _teleport_to_explicit_time=True_, _reinitialization_behavior=SequenceEvalReinit.EXPLICIT_TIME_, _start_position=0.0_)

Bases: `unreal.AnimNode_AssetPlayerBase`

Evaluates a point in an anim sequence, using a specific time input rather than advancing time internally.
Typically the playback position of the animation for this node will represent something other than time, like jump height.
This node will not trigger any notifies present in the associated sequence.

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_SequenceEvaluator.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `blend_weight` (float): [Read-Write] Last encountered blendweight for this node

- `explicit_time` (float): [Read-Write] The time at which to evaluate the associated sequence

- `ignore_for_relevancy_test` (bool): [Read-Write] If true, “Relevant anim” nodes that look for the highest weighted animation in a state will ignore
this node

- `internal_time_accumulator` (float): [Read-Write] Accumulated time used to reference the asset in this node

- `reinitialization_behavior` (SequenceEvalReinit): [Read-Write] What to do when SequenceEvaluator is reinitialized

- `sequence` (AnimSequenceBase): [Read-Write] The animation sequence asset to evaluate

- `should_loop` (bool): [Read-Write] This only works if bTeleportToExplicitTime is false OR this node is set to use SyncGroup

- `start_position` (float): [Read-Write] The start up position, it only applies when ReinitializationBehavior == StartPosition. Only used when bTeleportToExplicitTime is false.

- `teleport_to_explicit_time` (bool): [Read-Write] If true, teleport to explicit time, does NOT advance time (does not trigger notifies, does not extract Root Motion, etc.)

If false, will advance time (will trigger notifies, extract root motion if applicable, etc.)
Note: using a sync group forces advancing time regardless of what this option is set to.

_property_ b_should_loop_when_in_sync_group

‘b_should_loop_when_in_sync_group’ was renamed to ‘should_loop’.

Type

deprecated

_property_ explicit_time

[Read-Write] The time at which to evaluate the associated sequence

Type

( float)

_property_ reinitialization_behavior

[Read-Write] What to do when SequenceEvaluator is reinitialized

Type

( SequenceEvalReinit)

_property_ sequence

[Read-Write] The animation sequence asset to evaluate

Type

( AnimSequenceBase)

_property_ should_loop

[Read-Write] This only works if bTeleportToExplicitTime is false OR this node is set to use SyncGroup

Type

( bool)

_property_ start_position

[Read-Write] The start up position, it only applies when ReinitializationBehavior == StartPosition. Only used when bTeleportToExplicitTime is false.

Type

( float)

_property_ teleport_to_explicit_time

[Read-Write] If true, teleport to explicit time, does NOT advance time (does not trigger notifies, does not extract Root Motion, etc.)
If false, will advance time (will trigger notifies, extract root motion if applicable, etc.)
Note: using a sync group forces advancing time regardless of what this option is set to.

Type

( bool)
