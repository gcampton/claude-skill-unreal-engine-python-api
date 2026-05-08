# `unreal.AbcCompressionSettings`

_class_ unreal.AbcCompressionSettings( _merge_meshes=False_, _bake_matrix_animation=True_, _base_calculation_type=BaseCalculationType.PERCENTAGE_BASED_, _percentage_of_total_bases=100.0_, _max_number_of_bases=0_, _minimum_number_of_vertex_influence_percentage=0.0_)

Bases: `unreal.StructBase`

Abc Compression Settings

**C++ Source:**

- **Plugin**: AlembicImporter

- **Module**: AlembicLibrary

- **File**: AbcImportSettings.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `bake_matrix_animation` (bool): [Read-Write] Whether or not Matrix-only animation should be baked out as vertex animation (or skipped?)

- `base_calculation_type` (BaseCalculationType): [Read-Write] Determines how the final number of bases that are stored as morph targets are calculated

- `max_number_of_bases` (int32): [Read-Write] Will generate given fixed number of bases as morph targets

- `merge_meshes` (bool): [Read-Write] Whether or not the individual meshes should be merged for compression purposes

- `minimum_number_of_vertex_influence_percentage` (float): [Read-Write] Minimum percentage of influenced vertices required for a morph target to be valid

- `percentage_of_total_bases` (float): [Read-Write] Will generate given percentage of the given bases as morph targets

_property_ bake_matrix_animation

[Read-Write] Whether or not Matrix-only animation should be baked out as vertex animation (or skipped?)

Type

( bool)

_property_ base_calculation_type

[Read-Write] Determines how the final number of bases that are stored as morph targets are calculated

Type

( BaseCalculationType)

_property_ max_number_of_bases

[Read-Write] Will generate given fixed number of bases as morph targets

Type

(int32)

_property_ merge_meshes

[Read-Write] Whether or not the individual meshes should be merged for compression purposes

Type

( bool)

_property_ minimum_number_of_vertex_influence_percentage

[Read-Write] Minimum percentage of influenced vertices required for a morph target to be valid

Type

( float)

_property_ percentage_of_total_bases

[Read-Write] Will generate given percentage of the given bases as morph targets

Type

( float)
