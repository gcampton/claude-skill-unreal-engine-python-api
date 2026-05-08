# `unreal.CameraFocusSettings`

_class_ unreal.CameraFocusSettings( _focus_method=CameraFocusMethod.MANUAL_, _manual_focus_distance=100000.0_, _tracking_focus_settings=[None,[0.0,0.0,0.0],False]_, _smooth_focus_changes=False_, _focus_smoothing_interp_speed=8.0_, _focus_offset=0.0_)

Bases: `unreal.StructBase`

Settings to control camera focus

**C++ Source:**

- **Module**: CinematicCamera

- **File**: CineCameraComponent.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `debug_focus_plane_color` (Color): [Read-Write] For customizing the focus plane color, in case the default doesn’t show up well in your scene.

- `draw_debug_focus_plane` (bool): [Read-Write] True to draw a translucent plane at the current focus depth, for easy tweaking.

- `focus_method` (CameraFocusMethod): [Read-Write] Which method to use to handle camera focus

- `focus_offset` (float): [Read-Write] Additional focus depth offset, used for manually tweaking if your chosen focus method needs adjustment

- `focus_smoothing_interp_speed` (float): [Read-Write] Controls interpolation speed when smoothing focus distance changes. Ignored if bSmoothFocusChanges is false.

- `manual_focus_distance` (float): [Read-Write] Manually-controlled focus distance (manual focus mode only)

- `smooth_focus_changes` (bool): [Read-Write] True to use interpolation to smooth out changes in focus distance, false for focus distance changes to be instantaneous.

- `tracking_focus_settings` (CameraTrackingFocusSettings): [Read-Write] Settings to control tracking focus (tracking focus mode only)

_property_ focus_method

[Read-Write] Which method to use to handle camera focus

Type

( CameraFocusMethod)

_property_ focus_offset

[Read-Write] Additional focus depth offset, used for manually tweaking if your chosen focus method needs adjustment

Type

( float)

_property_ focus_smoothing_interp_speed

[Read-Write] Controls interpolation speed when smoothing focus distance changes. Ignored if bSmoothFocusChanges is false.

Type

( float)

_property_ manual_focus_distance

[Read-Write] Manually-controlled focus distance (manual focus mode only)

Type

( float)

_property_ smooth_focus_changes

[Read-Write] True to use interpolation to smooth out changes in focus distance, false for focus distance changes to be instantaneous.

Type

( bool)

_property_ tracking_focus_settings

[Read-Write] Settings to control tracking focus (tracking focus mode only)

Type

( CameraTrackingFocusSettings)
