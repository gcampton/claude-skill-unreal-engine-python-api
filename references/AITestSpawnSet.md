# `unreal.AITestSpawnSet`

_class_ unreal.AITestSpawnSet( _name='None'_, _enabled=True_, _fallback_spawn_location=None_, _spawn_info_container=[]_)

Bases: `unreal.AITestSpawnSetBase`

FAITestSpawnSet

Generic AI Test Spawn Set that is used in regular AFunctionalAITest tests.

**C++ Source:**

- **Module**: FunctionalTesting

- **File**: FunctionalAITest.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `enabled` (bool): [Read-Write] Enabled

- `fallback_spawn_location` (Actor): [Read-Write] location used for spawning if spawn info doesn’t define one

- `name` (Name): [Read-Write] give the set a name to help identify it if need be

- `spawn_info_container` (Array(AITestSpawnInfo)): [Read-Write] what to spawn

_property_ spawn_info_container

[Read-Write] what to spawn

Type

( Array( AITestSpawnInfo))
