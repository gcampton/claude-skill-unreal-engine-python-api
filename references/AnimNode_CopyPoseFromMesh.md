# `unreal.AnimNode_CopyPoseFromMesh`

_class_ unreal.AnimNode_CopyPoseFromMesh( _source_mesh_component=None_, _use_attached_parent=False_, _copy_curves=False_, _copy_custom_attributes=False_, _use_mesh_pose=False_, _root_bone_to_copy='None'_)

Bases: `unreal.AnimNode_Base`

Simple controller to copy a bone’s transform to another one.

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_CopyPoseFromMesh.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `copy_curves` (bool): [Read-Write] Copy curves also from SouceMeshComponent. This will copy the curves if this instance also contains

- `copy_custom_attributes` (bool): [Read-Write] Copy custom attributes from SouceMeshComponent

- `root_bone_to_copy` (Name): [Read-Write] If you want to specify copy root, use this - this will ensure copy only below of this joint (inclusively)

- `source_mesh_component` (SkeletalMeshComponent): [Read-Write] This is used by default if it’s valid

- `use_attached_parent` (bool): [Read-Write] If SourceMeshComponent is not valid, and if this is true, it will look for attahced parent as a source

- `use_mesh_pose` (bool): [Read-Write] Use root space transform to copy to the target pose. By default, it copies their relative transform (bone space)

_property_ copy_curves

[Read-Write] Copy curves also from SouceMeshComponent. This will copy the curves if this instance also contains

Type

( bool)

_property_ copy_custom_attributes

[Read-Write] Copy custom attributes from SouceMeshComponent

Type

( bool)

_property_ root_bone_to_copy

[Read-Write] If you want to specify copy root, use this - this will ensure copy only below of this joint (inclusively)

Type

( Name)

_property_ source_mesh_component

[Read-Write] This is used by default if it’s valid

Type

( SkeletalMeshComponent)

_property_ use_attached_parent

[Read-Write] If SourceMeshComponent is not valid, and if this is true, it will look for attahced parent as a source

Type

( bool)

_property_ use_mesh_pose

[Read-Write] Use root space transform to copy to the target pose. By default, it copies their relative transform (bone space)

Type

( bool)
