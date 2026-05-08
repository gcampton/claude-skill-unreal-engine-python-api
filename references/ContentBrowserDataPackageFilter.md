# `unreal.ContentBrowserDataPackageFilter`

_class_ unreal.ContentBrowserDataPackageFilter( _package_names_to_include=[]_, _package_names_to_exclude=[]_, _package_paths_to_include=[]_, _package_paths_to_exclude=[]_, _recursive_package_paths_to_include=False_, _recursive_package_paths_to_exclude=False_)

Bases: `unreal.StructBase`

Data used to filter object instances by their package.
note: This will typically limit your query to returning assets.

**C++ Source:**

- **Module**: ContentBrowserData

- **File**: ContentBrowserDataFilter.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `package_names_to_exclude` (Array(Name)): [Read-Write] Array of package names that should be excluded from this query

- `package_names_to_include` (Array(Name)): [Read-Write] Array of package names that should be included in this query

- `package_paths_to_exclude` (Array(Name)): [Read-Write] Array of package paths that should be excluded from this query

- `package_paths_to_include` (Array(Name)): [Read-Write] Array of package paths that should be included in this query

- `recursive_package_paths_to_exclude` (bool): [Read-Write] Whether we should include exclusive package sub-paths in this query

- `recursive_package_paths_to_include` (bool): [Read-Write] Whether we should include inclusive package sub-paths in this query

_property_ package_names_to_exclude

[Read-Write] Array of package names that should be excluded from this query

Type

( Array( Name))

_property_ package_names_to_include

[Read-Write] Array of package names that should be included in this query

Type

( Array( Name))

_property_ package_paths_to_exclude

[Read-Write] Array of package paths that should be excluded from this query

Type

( Array( Name))

_property_ package_paths_to_include

[Read-Write] Array of package paths that should be included in this query

Type

( Array( Name))

_property_ recursive_package_paths_to_exclude

[Read-Write] Whether we should include exclusive package sub-paths in this query

Type

( bool)

_property_ recursive_package_paths_to_include

[Read-Write] Whether we should include inclusive package sub-paths in this query

Type

( bool)
