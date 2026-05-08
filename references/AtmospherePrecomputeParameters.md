# `unreal.AtmospherePrecomputeParameters`

_class_ unreal.AtmospherePrecomputeParameters( _density_height=0.5_, _max_scattering_order=4_, _inscatter_altitude_sample_num=2_)

Bases: `unreal.StructBase`

Structure storing Data for pre-computation

**C++ Source:**

- **Module**: Engine

- **File**: AtmosphericFogComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `density_height` (float): [Read-Write] Rayleigh scattering density height scale, ranges from [0…1]

- `inscatter_altitude_sample_num` (int32): [Read-Write] Number of different altitudes at which to sample inscatter color (size of 3D texture Z dimension)

- `max_scattering_order` (int32): [Read-Write] Maximum scattering order

_property_ density_height

[Read-Only] Rayleigh scattering density height scale, ranges from [0…1]

Type

( float)

_property_ inscatter_altitude_sample_num

[Read-Only] Number of different altitudes at which to sample inscatter color (size of 3D texture Z dimension)

Type

(int32)

_property_ max_scattering_order

[Read-Only] Maximum scattering order

Type

(int32)
