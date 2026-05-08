# `unreal.AINoiseEvent`

_class_ unreal.AINoiseEvent( _noise_location=[3.4028234663852886e+38,3.4028234663852886e+38,3.4028234663852886e+38]_, _loudness=1.0_, _max_range=0.0_, _instigator=None_, _tag='None'_)

Bases: `unreal.StructBase`

AINoise Event

**C++ Source:**

- **Module**: AIModule

- **File**: AISense_Hearing.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `instigator` (Actor): [Read-Write] Actor triggering the sound.

- `loudness` (float): [Read-Write] Loudness modifier of the sound.
If MaxRange is non-zero, this modifies the range (by multiplication).
If there is no MaxRange, then if Square(DistanceToSound) <= Square(HearingRange) * Loudness, the sound is heard, false otherwise.

- `max_range` (float): [Read-Write] Max range at which the sound can be heard. Multiplied by Loudness.
A value of 0 indicates that there is no range limit, though listeners are still limited by their own hearing range.

- `noise_location` (Vector): [Read-Write] if not set Instigator’s location will be used

- `tag` (Name): [Read-Write] Named identifier for the noise.

_property_ instigator

[Read-Write] Actor triggering the sound.

Type

( Actor)

_property_ loudness

[Read-Write] Loudness modifier of the sound.
If MaxRange is non-zero, this modifies the range (by multiplication).
If there is no MaxRange, then if Square(DistanceToSound) <= Square(HearingRange) * Loudness, the sound is heard, false otherwise.

Type

( float)

_property_ max_range

[Read-Write] Max range at which the sound can be heard. Multiplied by Loudness.
A value of 0 indicates that there is no range limit, though listeners are still limited by their own hearing range.

Type

( float)

_property_ noise_location

[Read-Write] if not set Instigator’s location will be used

Type

( Vector)

_property_ tag

[Read-Write] Named identifier for the noise.

Type

( Name)
