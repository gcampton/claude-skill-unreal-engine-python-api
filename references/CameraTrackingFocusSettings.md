# `unreal.CameraTrackingFocusSettings`

_class_ unreal.CameraTrackingFocusSettings( _actor_to_track=None_, _relative_offset=[0.0,0.0,0.0]_, _draw_debug_tracking_focus_point=False_)

Bases: `unreal.StructBase`

Settings to control tracking-focus mode.

**C++ Source:**

- **Module**: CinematicCamera

- **File**: CineCameraComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `actor_to_track` (Actor): [Read-Write] Focus distance will be tied to this actor’s location.

- `draw_debug_tracking_focus_point` (bool): [Read-Write] True to draw a debug representation of the tracked position.

- `relative_offset` (Vector): [Read-Write] Offset from actor position to track. Relative to actor if tracking an actor, relative to world otherwise.

_property_ actor_to_track

[Read-Write] Focus distance will be tied to this actor’s location.

Type

( Actor)

_property_ draw_debug_tracking_focus_point

[Read-Write] True to draw a debug representation of the tracked position.

Type

( bool)

_property_ relative_offset

[Read-Write] Offset from actor position to track. Relative to actor if tracking an actor, relative to world otherwise.

Type

( Vector)
