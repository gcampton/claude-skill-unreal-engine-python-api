# `unreal.AITestSpawnInfo`

_class_ unreal.AITestSpawnInfo( _spawn_location=None_, _number_to_spawn=1_, _spawn_delay=0.0_, _pre_spawn_delay=0.0_, _pawn_class=None_, _controller_class=None_, _team_id=[255]_, _behavior_tree=None_)

Bases: `unreal.AITestSpawnInfoBase`

FAITestSpawnInfo

Generic AI Test Spawn Info used in FAITestSpawnSet within a generic AFunctionalAITest test.

**C++ Source:**

- **Module**: FunctionalTesting

- **File**: FunctionalAITest.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `behavior_tree` (BehaviorTree): [Read-Write] if set will be applied to spawned AI

- `controller_class` (type(Class)): [Read-Write] class to override default pawn’s controller class. If None the default will be used

- `number_to_spawn` (int32): [Read-Write] Number to Spawn

- `pawn_class` (type(Class)): [Read-Write] Determines AI to be spawned

- `pre_spawn_delay` (float): [Read-Write] delay before attempting first spawn

- `spawn_delay` (float): [Read-Write] delay between consecutive spawn attempts

- `spawn_location` (Actor): [Read-Write] Where should AI be spawned

- `team_id` (GenericTeamId): [Read-Write] Team ID

_property_ behavior_tree

[Read-Write] if set will be applied to spawned AI

Type

( BehaviorTree)

_property_ controller_class

[Read-Write] class to override default pawn’s controller class. If None the default will be used

Type

( type( Class))

_property_ pawn_class

[Read-Write] Determines AI to be spawned

Type

( type( Class))

_property_ team_id

[Read-Write] Team ID

Type

( GenericTeamId)
