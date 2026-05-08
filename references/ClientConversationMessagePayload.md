# `unreal.ClientConversationMessagePayload`

_class_ unreal.ClientConversationMessagePayload( _message=[['None'],'','']_, _participants=[[]]_, _current_node=[]_, _options=[]_)

Bases: `unreal.StructBase`

Client Conversation Message Payload

**C++ Source:**

- **Plugin**: CommonConversation

- **Module**: CommonConversationRuntime

- **File**: ConversationTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `current_node` (ConversationNodeHandle): [Read-Write] Current Node

- `message` (ClientConversationMessage): [Read-Write] Message

- `options` (Array(ClientConversationOptionEntry)): [Read-Write] Options

- `participants` (ConversationParticipants): [Read-Write] Participants

_property_ current_node

[Read-Write] Current Node

Type

( ConversationNodeHandle)

_property_ message

[Read-Write] Message

Type

( ClientConversationMessage)

_property_ options

[Read-Write] Options

Type

( Array( ClientConversationOptionEntry))

_property_ participants

[Read-Write] Participants

Type

( ConversationParticipants)
