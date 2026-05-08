# `unreal.CameraLookatTrackingSettings`

_class_ unreal.CameraLookatTrackingSettings( _enable_look_at_tracking=False_, _draw_debug_look_at_tracking_position=False_, _look_at_tracking_interp_speed=0.0_, _actor_to_track=None_, _relative_offset=[0.0,0.0,0.0]_, _allow_roll=False_)

Bases: `unreal.StructBase`

Settings to control the camera’s lookat feature

**C++ Source:**

- **Module**: CinematicCamera

- **File**: CineCameraActor.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `actor_to_track` (Actor): [Read-Write] If set, camera will track this actor’s location

- `allow_roll` (bool): [Read-Write] True to allow user-defined roll, false otherwise.

- `draw_debug_look_at_tracking_position` (bool): [Read-Write] True to draw a debug representation of the lookat location

- `enable_look_at_tracking` (bool): [Read-Write] True to enable lookat tracking, false otherwise.

- `look_at_tracking_interp_speed` (float): [Read-Write] Controls degree of smoothing. 0.f for no smoothing, higher numbers for faster/tighter tracking.

- `relative_offset` (Vector): [Read-Write] Offset from actor position to look at. Relative to actor if tracking an actor, relative to world otherwise.

_property_ actor_to_track

[Read-Write] If set, camera will track this actor’s location

Type

( Actor)

_property_ allow_roll

[Read-Write] True to allow user-defined roll, false otherwise.

Type

( bool)

_property_ draw_debug_look_at_tracking_position

[Read-Write] True to draw a debug representation of the lookat location

Type

( bool)

_property_ enable_look_at_tracking

[Read-Write] True to enable lookat tracking, false otherwise.

Type

( bool)

_property_ look_at_tracking_interp_speed

[Read-Write] Controls degree of smoothing. 0.f for no smoothing, higher numbers for faster/tighter tracking.

Type

( float)

_property_ relative_offset

[Read-Write] Offset from actor position to look at. Relative to actor if tracking an actor, relative to world otherwise.

Type

( Vector)
