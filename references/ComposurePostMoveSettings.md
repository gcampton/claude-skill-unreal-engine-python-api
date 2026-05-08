# `unreal.ComposurePostMoveSettings`

_class_ unreal.ComposurePostMoveSettings( _pivot=[0.5,0.5]_, _translation=[0.0,0.0]_, _rotation_angle=0.0_, _scale=1.0_)

Bases: `unreal.StructBase`

Composure Post Move Settings

**C++ Source:**

- **Plugin**: Composure

- **Module**: Composure

- **File**: ComposurePostMoves.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `pivot` (Vector2D): [Read-Write] The normalized pivot point for applying rotation and scale to the image. The x and y values are normalized to the range 0-1 where 1 represents the full width and height of the image.

- `rotation_angle` (float): [Read-Write] The anti clockwise rotation to apply to the image in degrees.

- `scale` (float): [Read-Write] The scale to apply to the image.

- `translation` (Vector2D): [Read-Write] The translation to apply to the image. The x and y values are normalized to the range 0-1 where 1 represents the full width and height of the image.

_property_ pivot

[Read-Write] The normalized pivot point for applying rotation and scale to the image. The x and y values are normalized to the range 0-1 where 1 represents the full width and height of the image.

Type

( Vector2D)

_property_ rotation_angle

[Read-Write] The anti clockwise rotation to apply to the image in degrees.

Type

( float)

_property_ scale

[Read-Write] The scale to apply to the image.

Type

( float)

_property_ translation

[Read-Write] The translation to apply to the image. The x and y values are normalized to the range 0-1 where 1 represents the full width and height of the image.

Type

( Vector2D)
