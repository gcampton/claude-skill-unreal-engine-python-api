# `unreal.AnimNotifyEvent`

_class_ unreal.AnimNotifyEvent( _trigger_weight_threshold=1e-05_, _notify_name='None'_, _notify=None_, _notify_state_class=None_, _montage_tick_type=MontageNotifyTickType.QUEUED_, _notify_trigger_chance=1.0_, _notify_filter_type=NotifyFilterType.NO_FILTERING_, _notify_filter_lod=0_, _trigger_on_dedicated_server=True_, _trigger_on_follower=False_)

Bases: `unreal.AnimLinkableElement`

Triggers an animation notify. Each AnimNotifyEvent contains an AnimNotify object
which has its Notify method called and passed to the animation.

**C++ Source:**

- **Module**: Engine

- **File**: AnimTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `link_method` (AnimLinkMethod): [Read-Write] The method we are using to calculate our times

- `linked_sequence` (AnimSequenceBase): [Read-Only] The Animation Sequence that this montage element will link to, when the sequence changes
in either length or rate; the element will correctly place itself in relation to the sequence

- `montage_tick_type` (MontageNotifyTickType): [Read-Write] Montage Tick Type

- `notify` (AnimNotify): [Read-Write] Notify

- `notify_filter_lod` (int32): [Read-Write] LOD to start filtering this notify from.

- `notify_filter_type` (NotifyFilterType): [Read-Write] Defines a method for filtering notifies (stopping them triggering) e.g. by looking at the meshes current LOD

- `notify_name` (Name): [Read-Write] Notify Name

- `notify_state_class` (AnimNotifyState): [Read-Write] Notify State Class

- `notify_trigger_chance` (float): [Read-Write] Defines the chance of of this notify triggering, 0 = No Chance, 1 = Always triggers

- `slot_index` (int32): [Read-Write] The slot index we are currently using within LinkedMontage

- `trigger_on_dedicated_server` (bool): [Read-Write] If disabled this notify will be skipped on dedicated servers

- `trigger_on_follower` (bool): [Read-Write] If enabled this notify will trigger when the animation is a follower in a sync group (by default only the sync group leaders notifies trigger

- `trigger_weight_threshold` (float): [Read-Write] Trigger Weight Threshold

_property_ montage_tick_type

[Read-Write] Montage Tick Type

Type

( MontageNotifyTickType)

_property_ notify

[Read-Write] Notify

Type

( AnimNotify)

_property_ notify_filter_lod

[Read-Write] LOD to start filtering this notify from.

Type

(int32)

_property_ notify_filter_type

[Read-Write] Defines a method for filtering notifies (stopping them triggering) e.g. by looking at the meshes current LOD

Type

( NotifyFilterType)

_property_ notify_name

[Read-Only] Notify Name

Type

( Name)

_property_ notify_state_class

[Read-Write] Notify State Class

Type

( AnimNotifyState)

_property_ notify_trigger_chance

[Read-Write] Defines the chance of of this notify triggering, 0 = No Chance, 1 = Always triggers

Type

( float)

_property_ trigger_on_dedicated_server

[Read-Write] If disabled this notify will be skipped on dedicated servers

Type

( bool)

_property_ trigger_on_follower

[Read-Write] If enabled this notify will trigger when the animation is a follower in a sync group (by default only the sync group leaders notifies trigger

Type

( bool)

_property_ trigger_weight_threshold

[Read-Write] Trigger Weight Threshold

Type

( float)
