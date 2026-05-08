# `unreal.BlackboardKeySelector`

_class_ unreal.BlackboardKeySelector( _allowed_types=[]_, _selected_key_name='None'_, _selected_key_type=None_, _selected_key_id=255_, _none_is_allowed_value=False_)

Bases: `unreal.StructBase`

helper struct for defining types of allowed blackboard entries
(e.g. only entries holding points and objects derived form actor class)

**C++ Source:**

- **Module**: AIModule

- **File**: BehaviorTreeTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `allowed_types` (Array(BlackboardKeyType)): [Read-Write] array of allowed types with additional properties (e.g. uobject’s base class)
EditAnywhere is required for FBlackboardSelectorDetails::CacheBlackboardData()

- `none_is_allowed_value` (bool): [Read-Write] None Is Allowed Value

- `selected_key_id` (uint8): [Read-Write] ID of selected key

- `selected_key_name` (Name): [Read-Write] name of selected key

- `selected_key_type` (type(Class)): [Read-Write] class of selected key

_property_ allowed_types

[Read-Write] array of allowed types with additional properties (e.g. uobject’s base class)
EditAnywhere is required for FBlackboardSelectorDetails::CacheBlackboardData()

Type

( Array( BlackboardKeyType))

_property_ none_is_allowed_value

[Read-Write] None Is Allowed Value

Type

( bool)

_property_ selected_key_id

[Read-Write] ID of selected key

Type

(uint8)

_property_ selected_key_name

[Read-Write] name of selected key

Type

( Name)

_property_ selected_key_type

[Read-Write] class of selected key

Type

( type( Class))
