# `unreal.CameraExposureSettings`

_class_ unreal.CameraExposureSettings( _method=AutoExposureMethod.AEM_HISTOGRAM_, _low_percent=10.0_, _high_percent=90.0_, _min_brightness=0.03_, _max_brightness=8.0_, _speed_up=3.0_, _speed_down=1.0_, _bias=1.0_, _bias_curve=None_, _meter_mask=None_, _histogram_log_min=-8.0_, _histogram_log_max=4.0_, _calibration_constant=18.0_, _apply_physical_camera_exposure=False_)

Bases: `unreal.StructBase`

Camera Exposure Settings

**C++ Source:**

- **Module**: Engine

- **File**: Scene.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `apply_physical_camera_exposure` (bool): [Read-Write] Enables physical camera exposure using ShutterSpeed/ISO/Aperture.

- `bias` (float): [Read-Write] Logarithmic adjustment for the exposure. Only used if a tonemapper is specified.
0: no adjustment, -1:2x darker, -2:4x darker, 1:2x brighter, 2:4x brighter, …

- `bias_curve` (CurveFloat): [Read-Write] Exposure compensation based on the scene EV100.
Used to calibrate the final exposure differently depending on the average scene luminance.
0: no adjustment, -1:2x darker, -2:4x darker, 1:2x brighter, 2:4x brighter, …

- `calibration_constant` (float): [Read-Write] Calibration constant for 18% albedo.

- `high_percent` (float): [Read-Write] The eye adaptation will adapt to a value extracted from the luminance histogram of the scene color.
The value is defined as having x percent below this brightness. Higher values give bright spots on the screen more priority
but can lead to less stable results. Lower values give the medium and darker values more priority but might cause burn out of
bright spots.
>0, <100, good values are in the range 80 .. 95

- `histogram_log_max` (float): [Read-Write] temporary exposed until we found good values 4: 16, 8: 256

- `histogram_log_min` (float): [Read-Write] temporary exposed until we found good values, -8: 1/256, -10: 1/1024

- `low_percent` (float): [Read-Write] The eye adaptation will adapt to a value extracted from the luminance histogram of the scene color.
The value is defined as having x percent below this brightness. Higher values give bright spots on the screen more priority
but can lead to less stable results. Lower values give the medium and darker values more priority but might cause burn out of
bright spots.
>0, <100, good values are in the range 70 .. 80

- `max_brightness` (float): [Read-Write] A good value should be positive (2 is a good value). This is the maximum brightness the auto exposure can adapt to.
It should be tweaked in a bright lighting situation (too small: image appears too bright, too large: image appears too dark).
Note: Tweaking emissive materials and lights or tweaking auto exposure can look the same. Tweaking auto exposure has global
effect and defined the HDR range - you don’t want to change that late in the project development.
Eye Adaptation is disabled if MinBrightness = MaxBrightness

- `meter_mask` (Texture): [Read-Write] Exposure metering mask. Bright spots on the mask will have high influence on auto-exposure metering
and dark spots will have low influence.

- `method` (AutoExposureMethod): [Read-Write] Luminance computation method

- `min_brightness` (float): [Read-Write] A good value should be positive near 0. This is the minimum brightness the auto exposure can adapt to.
It should be tweaked in a dark lighting situation (too small: image appears too bright, too large: image appears too dark).
Note: Tweaking emissive materials and lights or tweaking auto exposure can look the same. Tweaking auto exposure has global
effect and defined the HDR range - you don’t want to change that late in the project development.
Eye Adaptation is disabled if MinBrightness = MaxBrightness

- `speed_down` (float): [Read-Write] In F-stops per second, should be >0

- `speed_up` (float): [Read-Write] In F-stops per second, should be >0

_property_ apply_physical_camera_exposure

[Read-Write] Enables physical camera exposure using ShutterSpeed/ISO/Aperture.

Type

( bool)

_property_ bias

[Read-Write] Logarithmic adjustment for the exposure. Only used if a tonemapper is specified.
0: no adjustment, -1:2x darker, -2:4x darker, 1:2x brighter, 2:4x brighter, …

Type

( float)

_property_ bias_curve

[Read-Write] Exposure compensation based on the scene EV100.
Used to calibrate the final exposure differently depending on the average scene luminance.
0: no adjustment, -1:2x darker, -2:4x darker, 1:2x brighter, 2:4x brighter, …

Type

( CurveFloat)

_property_ calibration_constant

[Read-Write] Calibration constant for 18% albedo.

Type

( float)

_property_ high_percent

[Read-Write] The eye adaptation will adapt to a value extracted from the luminance histogram of the scene color.
The value is defined as having x percent below this brightness. Higher values give bright spots on the screen more priority
but can lead to less stable results. Lower values give the medium and darker values more priority but might cause burn out of
bright spots.
>0, <100, good values are in the range 80 .. 95

Type

( float)

_property_ histogram_log_max

16, 8: 256

Type

( float)

Type

[Read-Write] temporary exposed until we found good values 4

_property_ histogram_log_min

1/256, -10: 1/1024

Type

( float)

Type

[Read-Write] temporary exposed until we found good values, -8

_property_ low_percent

[Read-Write] The eye adaptation will adapt to a value extracted from the luminance histogram of the scene color.
The value is defined as having x percent below this brightness. Higher values give bright spots on the screen more priority
but can lead to less stable results. Lower values give the medium and darker values more priority but might cause burn out of
bright spots.
>0, <100, good values are in the range 70 .. 80

Type

( float)

_property_ max_brightness

[Read-Write] A good value should be positive (2 is a good value). This is the maximum brightness the auto exposure can adapt to.
It should be tweaked in a bright lighting situation (too small: image appears too bright, too large: image appears too dark).
Note: Tweaking emissive materials and lights or tweaking auto exposure can look the same. Tweaking auto exposure has global
effect and defined the HDR range - you don’t want to change that late in the project development.
Eye Adaptation is disabled if MinBrightness = MaxBrightness

Type

( float)

_property_ meter_mask

[Read-Write] Exposure metering mask. Bright spots on the mask will have high influence on auto-exposure metering
and dark spots will have low influence.

Type

( Texture)

_property_ method

[Read-Write] Luminance computation method

Type

( AutoExposureMethod)

_property_ min_brightness

[Read-Write] A good value should be positive near 0. This is the minimum brightness the auto exposure can adapt to.
It should be tweaked in a dark lighting situation (too small: image appears too bright, too large: image appears too dark).
Note: Tweaking emissive materials and lights or tweaking auto exposure can look the same. Tweaking auto exposure has global
effect and defined the HDR range - you don’t want to change that late in the project development.
Eye Adaptation is disabled if MinBrightness = MaxBrightness

Type

( float)

_property_ speed_down

[Read-Write] In F-stops per second, should be >0

Type

( float)

_property_ speed_up

[Read-Write] In F-stops per second, should be >0

Type

( float)
