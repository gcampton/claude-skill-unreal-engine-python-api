# `unreal.ComposureUVMapSettings`

_class_ unreal.ComposureUVMapSettings( _pre_uv_displacement_matrix=[[0.0,1.0,0.0,0.0],[0.0,0.0,1.0,0.0],[0.0,0.0,0.0,1.0],[1.0,0.0,0.0,0.0]]_, _post_uv_displacement_matrix=[[0.0,1.0,0.0,0.0],[0.0,0.0,1.0,0.0],[0.0,0.0,0.0,1.0],[1.0,0.0,0.0,0.0]]_, _displacement_decode_parameters=[1.0,0.0]_, _displacement_texture=None_, _use_displacement_blue_and_alpha_channels=False_)

Bases: `unreal.StructBase`

Composure UVMap Settings

**C++ Source:**

- **Plugin**: Composure

- **Module**: Composure

- **File**: ComposureUVMap.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `displacement_decode_parameters` (Vector2D): [Read-Write] Decoding parameters for DisplacementTexture. DeltaUV = ((RedChannel, GreenChannel) - Y) * X.

- `displacement_texture` (Texture): [Read-Write] Displacement texture to use.

- `post_uv_displacement_matrix` (Matrix): [Read-Write] UV Matrix to apply after displacing UV using DisplacementTexture.

- `pre_uv_displacement_matrix` (Matrix): [Read-Write] UV Matrix to apply before sampling DisplacementTexture.

- `use_displacement_blue_and_alpha_channels` (bool): [Read-Write] Whether to use blue and alpha channel instead of red and green channel in computation of DeltaUV.

_property_ displacement_decode_parameters

[Read-Write] Decoding parameters for DisplacementTexture. DeltaUV = ((RedChannel, GreenChannel) - Y) * X.

Type

( Vector2D)

_property_ displacement_texture

[Read-Write] Displacement texture to use.

Type

( Texture)

_property_ post_uv_displacement_matrix

[Read-Write] UV Matrix to apply after displacing UV using DisplacementTexture.

Type

( Matrix)

_property_ pre_uv_displacement_matrix

[Read-Write] UV Matrix to apply before sampling DisplacementTexture.

Type

( Matrix)

_property_ use_displacement_blue_and_alpha_channels

[Read-Write] Whether to use blue and alpha channel instead of red and green channel in computation of DeltaUV.

Type

( bool)
