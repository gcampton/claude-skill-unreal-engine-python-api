# `unreal.AnimNode_PoseSnapshot`

_class_ unreal.AnimNode_PoseSnapshot( _snapshot_name='None'_, _snapshot=[[],[],'None','None',False]_, _mode=SnapshotSourceMode.NAMED_SNAPSHOT_)

Bases: `unreal.AnimNode_Base`

Provide a snapshot pose, either from the internal named pose cache or via a supplied snapshot

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_PoseSnapshot.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `mode` (SnapshotSourceMode): [Read-Write] How to access the snapshot

- `snapshot` (PoseSnapshot): [Read-Write] Snapshot to use. This should be populated at first by calling SnapshotPose

- `snapshot_name` (Name): [Read-Write] The name of the snapshot previously stored with SavePoseSnapshot

_property_ mode

[Read-Write] How to access the snapshot

Type

( SnapshotSourceMode)

_property_ snapshot

[Read-Write] Snapshot to use. This should be populated at first by calling SnapshotPose

Type

( PoseSnapshot)

_property_ snapshot_name

[Read-Write] The name of the snapshot previously stored with SavePoseSnapshot

Type

( Name)
