# `unreal.AnimNode_MakeDynamicAdditive`

_class_ unreal.AnimNode_MakeDynamicAdditive( _base=[]_, _additive=[]_, _mesh_space_additive=False_)

Bases: `unreal.AnimNode_Base`

Anim Node Make Dynamic Additive

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_MakeDynamicAdditive.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `additive` (PoseLink): [Read-Write] Pose to make additive

- `base` (PoseLink): [Read-Write] Reference pose for additive delta calculation

- `mesh_space_additive` (bool): [Read-Write] Do additive delta calculation in mesh space

_property_ additive

[Read-Write] Pose to make additive

Type

( PoseLink)

_property_ base

[Read-Write] Reference pose for additive delta calculation

Type

( PoseLink)

_property_ mesh_space_additive

[Read-Write] Do additive delta calculation in mesh space

Type

( bool)
