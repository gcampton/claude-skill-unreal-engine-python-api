# `unreal.AnimNode_CurveSource`

_class_ unreal.AnimNode_CurveSource( _source_pose=[]_, _source_binding='Default'_, _alpha=1.0_)

Bases: `unreal.AnimNode_Base`

Supply curves from some external source (e.g. audio)

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_CurveSource.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `alpha` (float): [Read-Write] How much we wan to blend the curve in by

- `source_binding` (Name): [Read-Write] The binding of the curve source we want to bind to.
We will bind to an object that implements ICurveSourceInterface. First we check
the actor that owns this (if any), then we check each of its components to see if we should
bind to the source that matches this name.

- `source_pose` (PoseLink): [Read-Write] Source Pose

_property_ alpha

[Read-Write] How much we wan to blend the curve in by

Type

( float)

_property_ source_binding

[Read-Write] The binding of the curve source we want to bind to.
We will bind to an object that implements ICurveSourceInterface. First we check
the actor that owns this (if any), then we check each of its components to see if we should
bind to the source that matches this name.

Type

( Name)

_property_ source_pose

[Read-Write] Source Pose

Type

( PoseLink)
