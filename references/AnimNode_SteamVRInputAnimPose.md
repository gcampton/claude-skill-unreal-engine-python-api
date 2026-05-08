# `unreal.AnimNode_SteamVRInputAnimPose`

_class_ unreal.AnimNode_SteamVRInputAnimPose( _motion_range=MotionRange.VR_WITHOUT_CONTROLLER_, _hand=Hand.VR_LEFT_HAND_, _hand_skeleton=HandSkeleton.VR_STEAM_VR_HAND_SKELETON_, _mirror=False_, _steam_vr_skeletal_transform=[[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]],[[0.0,0.0,0.0],[0.0,0.0,0.0],[1.0,1.0,1.0]]]_)

Bases: `unreal.AnimNode_Base`

Custom animation node to retrieve poses from the Skeletal Input System

**C++ Source:**

- **Plugin**: SteamVR

- **Module**: SteamVRInputDevice

- **File**: AnimNode_SteamVRInputAnimPose.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `hand` (Hand): [Read-Write] Which hand should the animation node retrieve skeletal input values for

- `hand_skeleton` (HandSkeleton): [Read-Write] What kind of skeleton are we dealing with

- `mirror` (bool): [Read-Write] Should the pose be mirrored so it can be applied to the opposite hand

- `motion_range` (MotionRange): [Read-Write] Range of motion for the skeletal input values

- `steam_vr_skeletal_transform` (SteamVRSkeletonTransform): [Read-Write] The UE4 equivalent of the SteamVR Transform values per bone

_property_ hand

[Read-Write] Which hand should the animation node retrieve skeletal input values for

Type

( Hand)

_property_ hand_skeleton

[Read-Write] What kind of skeleton are we dealing with

Type

( HandSkeleton)

_property_ mirror

[Read-Write] Should the pose be mirrored so it can be applied to the opposite hand

Type

( bool)

_property_ motion_range

[Read-Write] Range of motion for the skeletal input values

Type

( MotionRange)

_property_ steam_vr_skeletal_transform

[Read-Write] The UE4 equivalent of the SteamVR Transform values per bone

Type

( SteamVRSkeletonTransform)
