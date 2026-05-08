# `unreal.AITestSpawnInfoBase`

_class_ unreal.AITestSpawnInfoBase( _spawn_location=None_, _number_to_spawn=1_, _spawn_delay=0.0_, _pre_spawn_delay=0.0_)

Bases: `unreal.StructBase`

FAITestSpawnInfoBase

Base struct defining where & when to spawn. Used within a FAITestSpawnSetBase class.

**C++ Source:**

- **Module**: FunctionalTesting

- **File**: FunctionalAITest.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `number_to_spawn` (int32): [Read-Write] Number to Spawn

- `pre_spawn_delay` (float): [Read-Write] delay before attempting first spawn

- `spawn_delay` (float): [Read-Write] delay between consecutive spawn attempts

- `spawn_location` (Actor): [Read-Write] Where should AI be spawned

_property_ number_to_spawn

[Read-Write] Number to Spawn

Type

(int32)

_property_ pre_spawn_delay

[Read-Write] delay before attempting first spawn

Type

( float)

_property_ spawn_delay

[Read-Write] delay between consecutive spawn attempts

Type

( float)

_property_ spawn_location

[Read-Write] Where should AI be spawned

Type

( Actor)
