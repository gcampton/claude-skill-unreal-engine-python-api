# `unreal.AssetRenameData`

_class_ unreal.AssetRenameData( _asset=None_, _new_package_path=''_, _new_name=''_)

Bases: `unreal.StructBase`

Asset Rename Data

**C++ Source:**

- **Module**: AssetTools

- **File**: IAssetTools.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `asset` (Object): [Read-Write] Object being renamed

- `new_name` (str): [Read-Write] New package and asset name, new object path will be PackagePath/NewName.NewName

- `new_package_path` (str): [Read-Write] New path to package without package name, ie /Game/SubDirectory

_property_ asset

[Read-Write] Object being renamed

Type

( Object)

_property_ new_name

[Read-Write] New package and asset name, new object path will be PackagePath/NewName.NewName

Type

( str)

_property_ new_package_path

[Read-Write] New path to package without package name, ie /Game/SubDirectory

Type

( str)
