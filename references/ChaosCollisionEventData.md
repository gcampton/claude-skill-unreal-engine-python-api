# `unreal.ChaosCollisionEventData`

_class_ unreal.ChaosCollisionEventData( _location=[0.0,0.0,0.0]_, _normal=[0.0,0.0,0.0]_, _velocity1=[0.0,0.0,0.0]_, _velocity2=[0.0,0.0,0.0]_, _mass1=0.0_, _mass2=0.0_, _impulse=[0.0,0.0,0.0]_)

Bases: `unreal.StructBase`

A collision event data structure

**C++ Source:**

- **Module**: GeometryCollectionEngine

- **File**: ChaosCollisionEventFilter.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `impulse` (Vector): [Read-Write] The accumulated impulse vector of the collision event

- `location` (Vector): [Read-Write] Location of the collision event

- `mass1` (float): [Read-Write] The mass of object 1 of the collision event

- `mass2` (float): [Read-Write] The mass of object 2 of the collision event

- `normal` (Vector): [Read-Write] Normal of the collision event

- `velocity1` (Vector): [Read-Write] The velocity of object 1 of the collision event

- `velocity2` (Vector): [Read-Write] The velocity of object 2 of the collision event

_property_ impulse

[Read-Only] The accumulated impulse vector of the collision event

Type

( Vector)

_property_ location

[Read-Only] Location of the collision event

Type

( Vector)

_property_ mass1

[Read-Only] The mass of object 1 of the collision event

Type

( float)

_property_ mass2

[Read-Only] The mass of object 2 of the collision event

Type

( float)

_property_ normal

[Read-Only] Normal of the collision event

Type

( Vector)

_property_ velocity1

[Read-Only] The velocity of object 1 of the collision event

Type

( Vector)

_property_ velocity2

[Read-Only] The velocity of object 2 of the collision event

Type

( Vector)
