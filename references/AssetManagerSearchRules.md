# `unreal.AssetManagerSearchRules`

_class_ unreal.AssetManagerSearchRules( _asset_scan_paths=[]_, _include_patterns=[]_, _exclude_patterns=[]_, _asset_base_class=None_, _has_blueprint_classes=False_, _force_synchronous_scan=False_, _skip_virtual_path_expansion=False_, _skip_manager_include_check=False_)

Bases: `unreal.StructBase`

Rules for how to scan the asset registry for assets matching path and type descriptions

**C++ Source:**

- **Module**: Engine

- **File**: AssetManagerTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `asset_base_class` (type(Class)): [Read-Write] Assets must inherit from this class, for blueprints this should be the instance base class

- `asset_scan_paths` (Array(str)): [Read-Write] List of top-level directories and specific assets to search, must be paths starting with /, directories should not have a trailing /

- `exclude_patterns` (Array(str)): [Read-Write] Optional list of exclude wildcard patterns that can use *, if any of these match it will be excluded

- `force_synchronous_scan` (bool): [Read-Write] True if this should force a synchronous scan of the disk even if an async scan is in progress

- `has_blueprint_classes` (bool): [Read-Write] True if scanning for blueprints, false for all other assets

- `include_patterns` (Array(str)): [Read-Write] Optional list of include wildcard patterns using * that will get matched against full package path. If there are any at least one of these must match

- `skip_manager_include_check` (bool): [Read-Write] True if this test should skip the ShouldIncludeInAssetSearch function on AssetManager

- `skip_virtual_path_expansion` (bool): [Read-Write] True if AssetScanPaths are real paths that do not need expansion

_property_ asset_base_class

[Read-Write] Assets must inherit from this class, for blueprints this should be the instance base class

Type

( type( Class))

_property_ asset_scan_paths

[Read-Write] List of top-level directories and specific assets to search, must be paths starting with /, directories should not have a trailing /

Type

( Array( str))

_property_ exclude_patterns

[Read-Write] Optional list of exclude wildcard patterns that can use *, if any of these match it will be excluded

Type

( Array( str))

_property_ force_synchronous_scan

[Read-Write] True if this should force a synchronous scan of the disk even if an async scan is in progress

Type

( bool)

_property_ has_blueprint_classes

[Read-Write] True if scanning for blueprints, false for all other assets

Type

( bool)

_property_ include_patterns

[Read-Write] Optional list of include wildcard patterns using * that will get matched against full package path. If there are any at least one of these must match

Type

( Array( str))

_property_ skip_manager_include_check

[Read-Write] True if this test should skip the ShouldIncludeInAssetSearch function on AssetManager

Type

( bool)

_property_ skip_virtual_path_expansion

[Read-Write] True if AssetScanPaths are real paths that do not need expansion

Type

( bool)
