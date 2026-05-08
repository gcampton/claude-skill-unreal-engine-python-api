# `unreal.BodyInstanceCore`

_class_ unreal.BodyInstanceCore( _simulate_physics=False_, _enable_gravity=True_, _auto_weld=False_, _start_awake=True_, _generate_wake_events=False_)

Bases: `unreal.StructBase`

Body Instance Core

**C++ Source:**

- **Module**: PhysicsCore

- **File**: BodyInstanceCore.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `auto_weld` (bool): [Read-Write] If true and is attached to a parent, the two bodies will be joined into a single rigid body. Physical settings like collision profile and body settings are determined by the root

- `enable_gravity` (bool): [Read-Write] If object should have the force of gravity applied

- `generate_wake_events` (bool): [Read-Write] Should ‘wake/sleep’ events fire when this object is woken up or put to sleep by the physics simulation.

- `override_mass` (bool): [Read-Write] If true, mass will not be automatically computed and you must set it directly

- `simulate_physics` (bool): [Read-Write] If true, this body will use simulation. If false, will be ‘fixed’ (ie kinematic) and move where it is told.
For a Skeletal Mesh Component, simulating requires a physics asset setup and assigned on the SkeletalMesh asset.
For a Static Mesh Component, simulating requires simple collision to be setup on the StaticMesh asset.

- `start_awake` (bool): [Read-Write] If object should start awake, or if it should initially be sleeping

_property_ auto_weld

[Read-Write] If true and is attached to a parent, the two bodies will be joined into a single rigid body. Physical settings like collision profile and body settings are determined by the root

Type

( bool)

_property_ enable_gravity

[Read-Only] If object should have the force of gravity applied

Type

( bool)

_property_ generate_wake_events

[Read-Only] Should ‘wake/sleep’ events fire when this object is woken up or put to sleep by the physics simulation.

Type

( bool)

_property_ simulate_physics

[Read-Write] If true, this body will use simulation. If false, will be ‘fixed’ (ie kinematic) and move where it is told.
For a Skeletal Mesh Component, simulating requires a physics asset setup and assigned on the SkeletalMesh asset.
For a Static Mesh Component, simulating requires simple collision to be setup on the StaticMesh asset.

Type

( bool)

_property_ start_awake

[Read-Only] If object should start awake, or if it should initially be sleeping

Type

( bool)
