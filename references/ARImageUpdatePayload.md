# `unreal.ARImageUpdatePayload`

_class_ unreal.ARImageUpdatePayload( _session_payload=[0,None,None]_, _world_transform=[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]]_, _detected_image=None_, _estimated_size=[0.0,0.0]_)

Bases: `unreal.StructBase`

ARImage Update Payload

**C++ Source:**

- **Module**: AugmentedReality

- **File**: ARComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `detected_image` (ARCandidateImage): [Read-Write] Detected Image

- `estimated_size` (Vector2D): [Read-Write] Estimated Size

- `session_payload` (ARSessionPayload): [Read-Write] Session Payload

- `world_transform` (Transform): [Read-Write] World Transform

_property_ detected_image

[Read-Only] Detected Image

Type

( ARCandidateImage)

_property_ estimated_size

[Read-Only] Estimated Size

Type

( Vector2D)

_property_ session_payload

[Read-Only] Session Payload

Type

( ARSessionPayload)

_property_ world_transform

[Read-Only] World Transform

Type

( Transform)
