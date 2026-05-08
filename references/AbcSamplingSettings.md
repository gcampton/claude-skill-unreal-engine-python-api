# `unreal.AbcSamplingSettings`

_class_ unreal.AbcSamplingSettings( _sampling_type=AlembicSamplingType.PER_FRAME_, _frame_steps=1_, _time_steps=0.0_, _frame_start=0_, _frame_end=0_, _skip_empty=False_)

Bases: `unreal.StructBase`

Abc Sampling Settings

**C++ Source:**

- **Plugin**: AlembicImporter

- **Module**: AlembicLibrary

- **File**: AbcImportSettings.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `frame_end` (int32): [Read-Write] Ending index to stop sampling the animation at

- `frame_start` (int32): [Read-Write] Starting index to start sampling the animation from

- `frame_steps` (int32): [Read-Write] Steps to take when sampling the animation

- `sampling_type` (AlembicSamplingType): [Read-Write] Type of sampling performed while importing the animation

- `skip_empty` (bool): [Read-Write] Skip empty (pre-roll) frames and start importing at the frame which actually contains data

- `time_steps` (float): [Read-Write] Time steps to take when sampling the animation

_property_ frame_end

[Read-Write] Ending index to stop sampling the animation at

Type

(int32)

_property_ frame_start

[Read-Write] Starting index to start sampling the animation from

Type

(int32)

_property_ frame_steps

[Read-Write] Steps to take when sampling the animation

Type

(int32)

_property_ sampling_type

[Read-Write] Type of sampling performed while importing the animation

Type

( AlembicSamplingType)

_property_ skip_empty

[Read-Write] Skip empty (pre-roll) frames and start importing at the frame which actually contains data

Type

( bool)

_property_ time_steps

[Read-Write] Time steps to take when sampling the animation

Type

( float)
