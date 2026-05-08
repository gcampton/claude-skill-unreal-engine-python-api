# `unreal.ARPlaneUpdatePayload`

_class_ unreal.ARPlaneUpdatePayload( _session_payload=[0,None,None]_, _world_transform=[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]]_, _center=[0.0,0.0,0.0]_, _extents=[0.0,0.0,0.0]_, _boundary_vertices=[]_, _object_classification=ARObjectClassification.UNKNOWN_)

Bases: `unreal.StructBase`

ARPlane Update Payload

**C++ Source:**

- **Module**: AugmentedReality

- **File**: ARComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `boundary_vertices` (Array(Vector)): [Read-Write] Boundary Vertices

- `center` (Vector): [Read-Write] Center

- `extents` (Vector): [Read-Write] Extents

- `object_classification` (ARObjectClassification): [Read-Write] Object Classification

- `session_payload` (ARSessionPayload): [Read-Write] Session Payload

- `world_transform` (Transform): [Read-Write] World Transform

_property_ boundary_vertices

[Read-Write] Boundary Vertices

Type

( Array( Vector))

_property_ center

[Read-Write] Center

Type

( Vector)

_property_ extents

[Read-Write] Extents

Type

( Vector)

_property_ object_classification

[Read-Only] Object Classification

Type

( ARObjectClassification)

_property_ session_payload

[Read-Only] Session Payload

Type

( ARSessionPayload)

_property_ world_transform

[Read-Write] World Transform

Type

( Transform)
