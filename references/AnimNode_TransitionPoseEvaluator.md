# `unreal.AnimNode_TransitionPoseEvaluator`

_class_ unreal.AnimNode_TransitionPoseEvaluator( _frames_to_cache_pose=1_, _data_source=EvaluatorDataSource.EDS_SOURCE_POSE_, _evaluator_mode=EvaluatorMode.EM_STANDARD_)

Bases: `unreal.AnimNode_Base`

Animation data node for state machine transitions.
Can be set to supply either the animation data from the transition source (From State) or the transition destination (To State).

**C++ Source:**

- **Module**: Engine

- **File**: AnimNode_TransitionPoseEvaluator.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `data_source` (EvaluatorDataSource): [Read-Write] Data Source

- `evaluator_mode` (EvaluatorMode): [Read-Write] Evaluator Mode

- `frames_to_cache_pose` (int32): [Read-Write] Frames to Cache Pose

_property_ data_source

[Read-Write] Data Source

Type

( EvaluatorDataSource)

_property_ evaluator_mode

[Read-Write] Evaluator Mode

Type

( EvaluatorMode)

_property_ frames_to_cache_pose

[Read-Write] Frames to Cache Pose

Type

(int32)
