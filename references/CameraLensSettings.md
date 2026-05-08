# `unreal.CameraLensSettings`

_class_ unreal.CameraLensSettings( _min_focal_length=50.0_, _max_focal_length=50.0_, _min_f_stop=2.0_, _max_f_stop=2.0_, _minimum_focus_distance=15.0_, _diaphragm_blade_count=5_)

Bases: `unreal.StructBase`

#note, this struct has a details customization in CameraLensSettingsCustomization.cpp/h

**C++ Source:**

- **Module**: CinematicCamera

- **File**: CineCameraComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `diaphragm_blade_count` (int32): [Read-Write] Number of blades of diaphragm.

- `max_f_stop` (float): [Read-Write] Maximum aperture for this lens (e.g. 2.8 for an f/2.8 lens)

- `max_focal_length` (float): [Read-Write] Maximum focal length for this lens

- `min_f_stop` (float): [Read-Write] Minimum aperture for this lens (e.g. 2.8 for an f/2.8 lens)

- `min_focal_length` (float): [Read-Write] Minimum focal length for this lens

- `minimum_focus_distance` (float): [Read-Write] Shortest distance this lens can focus on.

_property_ diaphragm_blade_count

[Read-Write] Number of blades of diaphragm.

Type

(int32)

_property_ max_f_stop

[Read-Write] Maximum aperture for this lens (e.g. 2.8 for an f/2.8 lens)

Type

( float)

_property_ max_focal_length

[Read-Write] Maximum focal length for this lens

Type

( float)

_property_ min_f_stop

[Read-Write] Minimum aperture for this lens (e.g. 2.8 for an f/2.8 lens)

Type

( float)

_property_ min_focal_length

[Read-Write] Minimum focal length for this lens

Type

( float)

_property_ minimum_focus_distance

[Read-Write] Shortest distance this lens can focus on.

Type

( float)
