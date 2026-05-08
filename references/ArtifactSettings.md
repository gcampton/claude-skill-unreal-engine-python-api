# `unreal.ArtifactSettings`

_class_ unreal.ArtifactSettings( _artifact_name=''_, _client_id=''_, _client_secret=''_, _product_id=''_, _sandbox_id=''_, _deployment_id=''_, _encryption_key=''_)

Bases: `unreal.StructBase`

Artifact Settings

**C++ Source:**

- **Plugin**: OnlineSubsystemEOS

- **Module**: OnlineSubsystemEOS

- **File**: EOSSettings.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `artifact_name` (str): [Read-Write] This needs to match what the launcher passes in the -epicapp command line arg

- `client_id` (str): [Read-Write] Client Id

- `client_secret` (str): [Read-Write] Client Secret

- `deployment_id` (str): [Read-Write] Deployment Id

- `encryption_key` (str): [Read-Write] Encryption Key

- `product_id` (str): [Read-Write] Product Id

- `sandbox_id` (str): [Read-Write] Sandbox Id

_property_ artifact_name

[Read-Only] This needs to match what the launcher passes in the -epicapp command line arg

Type

( str)

_property_ client_id

[Read-Only] Client Id

Type

( str)

_property_ client_secret

[Read-Only] Client Secret

Type

( str)

_property_ deployment_id

[Read-Only] Deployment Id

Type

( str)

_property_ encryption_key

[Read-Only] Encryption Key

Type

( str)

_property_ product_id

[Read-Only] Product Id

Type

( str)

_property_ sandbox_id

[Read-Only] Sandbox Id

Type

( str)
