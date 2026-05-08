# `unreal.ARSessionStatus`

_class_ unreal.ARSessionStatus( _additional_info=''_, _status=ARSessionStatusType.OTHER_)

Bases: `unreal.StructBase`

The current state of the AR subsystem including an optional explanation string.

**C++ Source:**

- **Module**: AugmentedReality

- **File**: ARTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `additional_info` (str): [Read-Write] Optional information about the current status of the system.

- `status` (ARSessionStatusType): [Read-Write] The current status of the AR subsystem.

_property_ additional_info

[Read-Only] Optional information about the current status of the system.

Type

( str)

_property_ status

[Read-Only] The current status of the AR subsystem.

Type

( ARSessionStatusType)
