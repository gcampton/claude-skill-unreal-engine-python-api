# `unreal.ChaosBreakingEventRequestSettings`

_class_ unreal.ChaosBreakingEventRequestSettings( _max_number_of_results=0_, _min_radius=0.0_, _min_speed=0.0_, _min_mass=0.0_, _max_distance=0.0_, _sort_method=ChaosBreakingSortMethod.SORT_BY_HIGHEST_MASS_)

Bases: `unreal.StructBase`

Settings used to refine breaking event requests

**C++ Source:**

- **Module**: GeometryCollectionEngine

- **File**: ChaosBreakingEventFilter.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `max_distance` (float): [Read-Write] The maximum distance threshold for the results.

- `max_number_of_results` (int32): [Read-Write] The maximum number of results to return.

- `min_mass` (float): [Read-Write] The minimum mass threshold for the results.

- `min_radius` (float): [Read-Write] The minimum breaking radius threshold for the results.

- `min_speed` (float): [Read-Write] The minimum speed threshold for the results.

- `sort_method` (ChaosBreakingSortMethod): [Read-Write] The method used to sort the breaking events.

_property_ max_distance

[Read-Write] The maximum distance threshold for the results.

Type

( float)

_property_ max_number_of_results

[Read-Write] The maximum number of results to return.

Type

(int32)

_property_ min_mass

[Read-Write] The minimum mass threshold for the results.

Type

( float)

_property_ min_radius

[Read-Write] The minimum breaking radius threshold for the results.

Type

( float)

_property_ min_speed

[Read-Write] The minimum speed threshold for the results.

Type

( float)

_property_ sort_method

[Read-Write] The method used to sort the breaking events.

Type

( ChaosBreakingSortMethod)
