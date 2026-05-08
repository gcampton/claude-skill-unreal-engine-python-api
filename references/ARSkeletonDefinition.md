# `unreal.ARSkeletonDefinition`

_class_ unreal.ARSkeletonDefinition( _num_joints=0_, _joint_names=[]_, _parent_indices=[]_)

Bases: `unreal.StructBase`

Represents a hierarchy of a human pose skeleton tracked by the AR system

**C++ Source:**

- **Module**: AugmentedReality

- **File**: ARTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `joint_names` (Array(Name)): [Read-Write] The name of each joint in this skeleton

- `num_joints` (int32): [Read-Write] How many joints this skeleton has

- `parent_indices` (Array(int32)): [Read-Write] The parent index of each joint in this skeleton

_property_ joint_names

[Read-Only] The name of each joint in this skeleton

Type

( Array( Name))

_property_ num_joints

[Read-Only] How many joints this skeleton has

Type

(int32)

_property_ parent_indices

[Read-Only] The parent index of each joint in this skeleton

Type

( Array(int32))
