# `unreal.AssetRegistryDependencyOptions`

_class_ unreal.AssetRegistryDependencyOptions( _include_soft_package_references=True_, _include_hard_package_references=True_, _include_searchable_names=False_, _include_soft_management_references=False_, _include_hard_management_references=False_)

Bases: `unreal.StructBase`

Asset Registry Dependency Options

**C++ Source:**

- **Module**: AssetRegistry

- **File**: IAssetRegistry.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `include_hard_management_references` (bool): [Read-Write] Reference that says one object directly manages another object, set when Primary Assets manage things explicitly

- `include_hard_package_references` (bool): [Read-Write] Dependencies which are required for correct usage of the source asset, and must be loaded at the same time

- `include_searchable_names` (bool): [Read-Write] References to specific SearchableNames inside a package

- `include_soft_management_references` (bool): [Read-Write] Indirect management references, these are set through recursion for Primary Assets that manage packages or other primary assets

- `include_soft_package_references` (bool): [Read-Write] Dependencies which don’t need to be loaded for the object to be used (i.e. soft object paths)

_property_ include_hard_management_references

[Read-Write] Reference that says one object directly manages another object, set when Primary Assets manage things explicitly

Type

( bool)

_property_ include_hard_package_references

[Read-Write] Dependencies which are required for correct usage of the source asset, and must be loaded at the same time

Type

( bool)

_property_ include_searchable_names

[Read-Write] References to specific SearchableNames inside a package

Type

( bool)

_property_ include_soft_management_references

[Read-Write] Indirect management references, these are set through recursion for Primary Assets that manage packages or other primary assets

Type

( bool)

_property_ include_soft_package_references

[Read-Write] Dependencies which don’t need to be loaded for the object to be used (i.e. soft object paths)

Type

( bool)
