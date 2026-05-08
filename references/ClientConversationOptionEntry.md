# `unreal.ClientConversationOptionEntry`

_class_ unreal.ClientConversationOptionEntry( _choice_text=''_, _choice_tags=[[]]_, _choice_type=ConversationChoiceType.SERVER_ONLY_, _choice_reference=[[],[]]_, _extra_data=[]_)

Bases: `unreal.StructBase`

The conversation option entry is what we send to the client, one entry per choice.

**C++ Source:**

- **Plugin**: CommonConversation

- **Module**: CommonConversationRuntime

- **File**: ConversationTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `choice_reference` (ConversationChoiceReference): [Read-Write] Choice Reference

- `choice_tags` (GameplayTagContainer): [Read-Write] Choice Tags

- `choice_text` (Text): [Read-Write] Choice Text

- `choice_type` (ConversationChoiceType): [Read-Write] Choice Type

- `extra_data` (Array(ConversationNodeParameterPair)): [Read-Write] Occasionally a choice might need to send down metadata that’s entirely extra.
It’s just bonus information for the client to do things like show more information
in the UI. This information is not used on the return to the server to make the choice.

_property_ choice_reference

[Read-Write] Choice Reference

Type

( ConversationChoiceReference)

_property_ choice_tags

[Read-Write] Choice Tags

Type

( GameplayTagContainer)

_property_ choice_text

[Read-Write] Choice Text

Type

( Text)

_property_ choice_type

[Read-Write] Choice Type

Type

( ConversationChoiceType)

_property_ extra_data

[Read-Write] Occasionally a choice might need to send down metadata that’s entirely extra.
It’s just bonus information for the client to do things like show more information
in the UI. This information is not used on the return to the server to make the choice.

Type

( Array( ConversationNodeParameterPair))
