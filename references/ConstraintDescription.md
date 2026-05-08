# `unreal.ConstraintDescription`

_class_ unreal.ConstraintDescription( _translation=True_, _rotation=True_, _scale=False_, _parent=False_, _translation_axes=[True,True,True]_, _rotation_axes=[True,True,True]_, _scale_axes=[True,True,True]_)

Bases: `unreal.StructBase`

A description of how to apply a simple transform constraint

**C++ Source:**

- **Module**: AnimationCore

- **File**: Constraint.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `parent` (bool): [Read-Write] this does composed transform - where as individual will accumulate per component

- `rotation` (bool): [Read-Write] Rotation

- `rotation_axes` (FilterOptionPerAxis): [Read-Write] Rotation Axes

- `scale` (bool): [Read-Write] Scale

- `scale_axes` (FilterOptionPerAxis): [Read-Write] Scale Axes

- `translation` (bool): [Read-Write] Translation

- `translation_axes` (FilterOptionPerAxis): [Read-Write] Translation Axes

_property_ parent

[Read-Write] this does composed transform - where as individual will accumulate per component

Type

( bool)

_property_ rotation

[Read-Write] Rotation

Type

( bool)

_property_ rotation_axes

[Read-Write] Rotation Axes

Type

( FilterOptionPerAxis)

_property_ scale

[Read-Write] Scale

Type

( bool)

_property_ scale_axes

[Read-Write] Scale Axes

Type

( FilterOptionPerAxis)

_property_ translation

[Read-Write] Translation

Type

( bool)

_property_ translation_axes

[Read-Write] Translation Axes

Type

( FilterOptionPerAxis)
