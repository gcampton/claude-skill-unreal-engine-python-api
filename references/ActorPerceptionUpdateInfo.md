# `unreal.ActorPerceptionUpdateInfo`

_class_ unreal.ActorPerceptionUpdateInfo( _target_id=-1_, _target=None_, _stimulus=[3.4028234663852886e+38,3.4028234663852886e+38,-1.0,[3.4028234663852886e+38,3.4028234663852886e+38,3.4028234663852886e+38],[3.4028234663852886e+38,3.4028234663852886e+38,3.4028234663852886e+38],'None',False]_)

Bases: `unreal.StructBase`

Actor Perception Update Info

**C++ Source:**

- **Module**: AIModule

- **File**: AIPerceptionComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `stimulus` (AIStimulus): [Read-Write] Updated stimulus

- `target` (Actor): [Read-Write] Actor associated to the stimulus (can be null)

- `target_id` (int32): [Read-Write] Id of to the stimulus source

_property_ stimulus

[Read-Write] Updated stimulus

Type

( AIStimulus)

_property_ target

[Read-Write] Actor associated to the stimulus (can be null)

Type

( Actor)

_property_ target_id

[Read-Write] Id of to the stimulus source

Type

(int32)
