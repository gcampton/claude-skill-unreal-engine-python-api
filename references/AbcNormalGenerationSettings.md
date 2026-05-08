# `unreal.AbcNormalGenerationSettings`

_class_ unreal.AbcNormalGenerationSettings( _force_one_smoothing_group_per_object=False_, _hard_edge_angle_threshold=0.9_, _recompute_normals=False_, _ignore_degenerate_triangles=True_, _skip_computing_tangents=False_)

Bases: `unreal.StructBase`

Abc Normal Generation Settings

**C++ Source:**

- **Plugin**: AlembicImporter

- **Module**: AlembicLibrary

- **File**: AbcImportSettings.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `force_one_smoothing_group_per_object` (bool): [Read-Write] Whether or not to force smooth normals for each individual object rather than calculating smoothing groups

- `hard_edge_angle_threshold` (float): [Read-Write] Threshold used to determine whether an angle between two normals should be considered hard, closer to 0 means more smooth vs 1

- `ignore_degenerate_triangles` (bool): [Read-Write] Determines whether or not the degenerate triangles should be ignored when calculating tangents/normals

- `recompute_normals` (bool): [Read-Write] Determines whether or not the normals should be forced to be recomputed

- `skip_computing_tangents` (bool): [Read-Write] Determines whether tangents are computed for GeometryCache. Skipping them can improve streaming performance but may cause visual artifacts where they are required

_property_ force_one_smoothing_group_per_object

[Read-Write] Whether or not to force smooth normals for each individual object rather than calculating smoothing groups

Type

( bool)

_property_ hard_edge_angle_threshold

[Read-Write] Threshold used to determine whether an angle between two normals should be considered hard, closer to 0 means more smooth vs 1

Type

( float)

_property_ ignore_degenerate_triangles

[Read-Write] Determines whether or not the degenerate triangles should be ignored when calculating tangents/normals

Type

( bool)

_property_ recompute_normals

[Read-Write] Determines whether or not the normals should be forced to be recomputed

Type

( bool)

_property_ skip_computing_tangents

[Read-Write] Determines whether tangents are computed for GeometryCache. Skipping them can improve streaming performance but may cause visual artifacts where they are required

Type

( bool)
