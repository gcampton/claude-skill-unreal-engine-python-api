# `unreal.CameraShakeUpdateParams`

_class_ unreal.CameraShakeUpdateParams( _delta_time=0.0_, _shake_scale=1.0_, _dynamic_scale=1.0_, _blending_weight=1.0_, _pov=[[0.0,0.0,0.0],[0.0,0.0,0.0],90.0,512.0,0.0,2097152.0,1.333333,False,True,CameraProjectionMode.PERSPECTIVE,0.0,[],[0.0,0.0]]_)

Bases: `unreal.StructBase`

Parameters for updating a camera shake.

**C++ Source:**

- **Module**: Engine

- **File**: CameraShakeBase.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `blending_weight` (float): [Read-Write] The auto-computed blend in/out scale, when blending is handled by externally (see UCameraShakeBase::GetShakeInfo)

- `delta_time` (float): [Read-Write] The time elapsed since last update

- `dynamic_scale` (float): [Read-Write] The dynamic scale being passed down from the camera manger for the next update

- `pov` (MinimalViewInfo): [Read-Write] The current view that this camera shake should modify

- `shake_scale` (float): [Read-Write] The base scale for this shake

_property_ blending_weight

[Read-Write] The auto-computed blend in/out scale, when blending is handled by externally (see UCameraShakeBase::GetShakeInfo)

Type

( float)

_property_ delta_time

[Read-Write] The time elapsed since last update

Type

( float)

_property_ dynamic_scale

[Read-Write] The dynamic scale being passed down from the camera manger for the next update

Type

( float)

_property_ pov

[Read-Write] The current view that this camera shake should modify

Type

( MinimalViewInfo)

_property_ shake_scale

[Read-Write] The base scale for this shake

Type

( float)
