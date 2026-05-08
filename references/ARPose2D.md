# `unreal.ARPose2D`

_class_ unreal.ARPose2D( _skeleton_definition=[0,[],[]]_, _joint_locations=[]_, _is_joint_tracked=[]_)

Bases: `unreal.StructBase`

Represents a human pose tracked in the 2D space

**C++ Source:**

- **Module**: AugmentedReality

- **File**: ARTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `is_joint_tracked` (Array(bool)): [Read-Write] Flags indicating if each joint is tracked

- `joint_locations` (Array(Vector2D)): [Read-Write] The location of each joint in 2D normalized space

- `skeleton_definition` (ARSkeletonDefinition): [Read-Write] The definition of this skeleton

_property_ is_joint_tracked

[Read-Only] Flags indicating if each joint is tracked

Type

( Array( bool))

_property_ joint_locations

[Read-Only] The location of each joint in 2D normalized space

Type

( Array( Vector2D))

_property_ skeleton_definition

[Read-Only] The definition of this skeleton

Type

( ARSkeletonDefinition)
