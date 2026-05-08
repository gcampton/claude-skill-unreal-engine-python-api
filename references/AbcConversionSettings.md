# `unreal.AbcConversionSettings`

_class_ unreal.AbcConversionSettings( _preset=AbcConversionPreset.MAYA_, _flip_u=False_, _flip_v=True_, _scale=[1.0,-1.0,1.0]_, _rotation=[0.0,0.0,0.0]_)

Bases: `unreal.StructBase`

Abc Conversion Settings

**C++ Source:**

- **Plugin**: AlembicImporter

- **Module**: AlembicLibrary

- **File**: AbcImportSettings.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `flip_u` (bool): [Read-Write] Flag whether or not to flip the U channel in the Texture Coordinates

- `flip_v` (bool): [Read-Write] Flag whether or not to flip the V channel in the Texture Coordinates

- `preset` (AbcConversionPreset): [Read-Write] Currently preset that should be applied

- `rotation` (Vector): [Read-Write] Rotation in Euler angles that should be applied

- `scale` (Vector): [Read-Write] Scale value that should be applied

_property_ flip_u

[Read-Write] Flag whether or not to flip the U channel in the Texture Coordinates

Type

( bool)

_property_ flip_v

[Read-Write] Flag whether or not to flip the V channel in the Texture Coordinates

Type

( bool)

_property_ preset

[Read-Write] Currently preset that should be applied

Type

( AbcConversionPreset)

_property_ rotation

[Read-Write] Rotation in Euler angles that should be applied

Type

( Vector)

_property_ scale

[Read-Write] Scale value that should be applied

Type

( Vector)
