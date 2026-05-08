# `unreal.ControlRigComponentMappedElement`

_class_ unreal.ControlRigComponentMappedElement( _component_reference=[None,'None']_, _transform_index=-1_, _transform_name='None'_, _element_type=RigElementType.BONE_, _element_name='None'_, _direction=ControlRigComponentMapDirection.OUTPUT_, _offset=[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]]_, _weight=1.0_, _space=ControlRigComponentSpace.WORLD_SPACE_)

Bases: `unreal.StructBase`

Control Rig Component Mapped Element

**C++ Source:**

- **Plugin**: ControlRig

- **Module**: ControlRig

- **File**: ControlRigComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `component_reference` (ComponentReference): [Read-Write] The component to map to the Control Rig

- `direction` (ControlRigComponentMapDirection): [Read-Write] The direction (input / output) to be used for mapping an element

- `element_name` (Name): [Read-Write] The name of the element to map to

- `element_type` (RigElementType): [Read-Write] The type of element this is mapped to

- `offset` (Transform): [Read-Write] The offset transform to apply

- `space` (ControlRigComponentSpace): [Read-Write] space in which the mapping happens

- `transform_index` (int32): [Read-Write] An optional index that can be used with components
with multiple transforms (for example the InstancedStaticMechComponent)

- `transform_name` (Name): [Read-Write] An optional name that can be used with components
that have sockets (for example the SkeletalMeshComponent)

- `weight` (float): [Read-Write] defines how much the mapped element should be driven

_property_ component_reference

[Read-Write] The component to map to the Control Rig

Type

( ComponentReference)

_property_ direction

[Read-Write] The direction (input / output) to be used for mapping an element

Type

( ControlRigComponentMapDirection)

_property_ element_name

[Read-Write] The name of the element to map to

Type

( Name)

_property_ element_type

[Read-Write] The type of element this is mapped to

Type

( RigElementType)

_property_ offset

[Read-Write] The offset transform to apply

Type

( Transform)

_property_ space

[Read-Write] space in which the mapping happens

Type

( ControlRigComponentSpace)

_property_ transform_index

[Read-Write] An optional index that can be used with components
with multiple transforms (for example the InstancedStaticMechComponent)

Type

(int32)

_property_ transform_name

[Read-Write] An optional name that can be used with components
that have sockets (for example the SkeletalMeshComponent)

Type

( Name)

_property_ weight

[Read-Write] defines how much the mapped element should be driven

Type

( float)
