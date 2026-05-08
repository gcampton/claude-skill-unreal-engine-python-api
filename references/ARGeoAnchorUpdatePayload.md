# `unreal.ARGeoAnchorUpdatePayload`

_class_ unreal.ARGeoAnchorUpdatePayload( _session_payload=[0,None,None]_, _world_transform=[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]]_, _longitude=0.0_, _latitude=0.0_, _altitude_meters=0.0_, _altitude_source=ARAltitudeSource.UNKNOWN_, _anchor_name=''_)

Bases: `unreal.StructBase`

ARGeo Anchor Update Payload

**C++ Source:**

- **Module**: AugmentedReality

- **File**: ARComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `altitude_meters` (float): [Read-Write] Altitude Meters

- `altitude_source` (ARAltitudeSource): [Read-Write] Altitude Source

- `anchor_name` (str): [Read-Write] Anchor Name

- `latitude` (float): [Read-Write] Latitude

- `longitude` (float): [Read-Write] Longitude

- `session_payload` (ARSessionPayload): [Read-Write] Session Payload

- `world_transform` (Transform): [Read-Write] World Transform

_property_ altitude_meters

[Read-Only] Altitude Meters

Type

( float)

_property_ altitude_source

[Read-Only] Altitude Source

Type

( ARAltitudeSource)

_property_ anchor_name

[Read-Only] Anchor Name

Type

( str)

_property_ latitude

[Read-Only] Latitude

Type

( float)

_property_ longitude

[Read-Only] Longitude

Type

( float)

_property_ session_payload

[Read-Only] Session Payload

Type

( ARSessionPayload)

_property_ world_transform

[Read-Write] World Transform

Type

( Transform)
