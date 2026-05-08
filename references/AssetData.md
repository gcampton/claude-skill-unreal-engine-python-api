# `unreal.AssetData`

_class_ unreal.AssetData( _object_path='None'_, _package_name='None'_, _package_path='None'_, _asset_name='None'_, _asset_class='None'_)

Bases: `unreal.StructBase`

A struct to hold important information about an assets found by the Asset Registry
This struct is transient and should never be serialized

**C++ Source:**

- **Module**: CoreUObject

- **File**: NoExportTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `asset_class` (Name): [Read-Write] The name of the asset’s class

- `asset_name` (Name): [Read-Write] The name of the asset without the package

- `object_path` (Name): [Read-Write] The object path for the asset in the form PackageName.AssetName. Only top level objects in a package can have AssetData

- `package_name` (Name): [Read-Write] The name of the package in which the asset is found, this is the full long package name such as /Game/Path/Package

- `package_path` (Name): [Read-Write] The path to the package in which the asset is found, this is /Game/Path with the Package stripped off

_property_ asset_class

[Read-Only] The name of the asset’s class

Type

( Name)

_property_ asset_name

[Read-Only] The name of the asset without the package

Type

( Name)

create_script_context() → NiagaraScriptConversionContext

Niagara Script and Script Input Helpers

Returns

Return type

NiagaraScriptConversionContext

get_asset() → Object

Returns the asset UObject if it is loaded or loads the asset if it is unloaded then returns the result

Returns

Return type

Object

get_class()

Get Class

Returns

Return type

type( Class)

get_export_text_name() → str

Returns the name for the asset in the form: Class’ObjectPath’

Returns

Return type

str

get_full_name() → str

Returns the full name for the asset in the form: Class ObjectPath

Returns

Return type

str

get_tag_value( _tag_name_) → strorNone

Gets the value associated with the given tag as a string

Parameters

**tag_name** ( _Name_) –

Returns

out_tag_value (str):

Return type

str or None

is_asset_loaded() → bool

Returns true if the asset is loaded

Returns

Return type

bool

is_redirector() → bool

Returns true if the this asset is a redirector.

Returns

Return type

bool

is_u_asset() → bool

Returns true if this is the primary asset in a package, true for maps and assets but false for secondary objects like class redirectors

Returns

Return type

bool

is_valid() → bool

Checks to see if this AssetData refers to an asset or is NULL

Returns

Return type

bool

_property_ object_path

[Read-Only] The object path for the asset in the form PackageName.AssetName. Only top level objects in a package can have AssetData

Type

( Name)

_property_ package_name

[Read-Only] The name of the package in which the asset is found, this is the full long package name such as /Game/Path/Package

Type

( Name)

_property_ package_path

[Read-Only] The path to the package in which the asset is found, this is /Game/Path with the Package stripped off

Type

( Name)

to_soft_object_path() → SoftObjectPath

Convert to a SoftObjectPath for loading

Returns

Return type

SoftObjectPath
