# `unreal.AITestSpawnSetBase`

_class_ unreal.AITestSpawnSetBase( _name='None'_, _enabled=True_, _fallback_spawn_location=None_)

Bases: `unreal.StructBase`

FAITestSpawnSetBase

Base struct defining an AI Test Spawn Set that are used in AFunctionalAITestBase tests.

**C++ Source:**

- **Module**: FunctionalTesting

- **File**: FunctionalAITest.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `enabled` (bool): [Read-Write] Enabled

- `fallback_spawn_location` (Actor): [Read-Write] location used for spawning if spawn info doesn’t define one

- `name` (Name): [Read-Write] give the set a name to help identify it if need be

_property_ enabled

[Read-Write] Enabled

Type

( bool)

_property_ fallback_spawn_location

[Read-Write] location used for spawning if spawn info doesn’t define one

Type

( Actor)

_property_ name

[Read-Write] give the set a name to help identify it if need be

Type

( Name)
