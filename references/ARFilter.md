# `unreal.ARFilter`

_class_ unreal.ARFilter( _package_names=[]_, _package_paths=[]_, _object_paths=[]_, _class_names=[]_, _recursive_classes_exclusion_set=[]_, _recursive_paths=False_, _recursive_classes=False_, _include_only_on_disk_assets=False_)

Bases: `unreal.StructBase`

**C++ Source:**

- **Module**: CoreUObject

- **File**: NoExportTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `class_names` (Array(Name)): [Read-Write] The filter component for class names. Instances of the specified classes, but not subclasses (by default), will be included. Derived classes will be included only if bRecursiveClasses is true.

- `include_only_on_disk_assets` (bool): [Read-Write] If true, only on-disk assets will be returned. Be warned that this is rarely what you want and should only be used for performance reasons

- `object_paths` (Array(Name)): [Read-Write] The filter component containing specific object paths

- `package_names` (Array(Name)): [Read-Write] The filter component for package names

- `package_paths` (Array(Name)): [Read-Write] The filter component for package paths

- `recursive_classes` (bool): [Read-Write] If true, subclasses of ClassNames will also be included and RecursiveClassesExclusionSet will be excluded.

- `recursive_classes_exclusion_set` (Set(Name)): [Read-Write] Only if bRecursiveClasses is true, the results will exclude classes (and subclasses) in this list

- `recursive_paths` (bool): [Read-Write] If true, PackagePath components will be recursive

_property_ class_names

[Read-Write] The filter component for class names. Instances of the specified classes, but not subclasses (by default), will be included. Derived classes will be included only if bRecursiveClasses is true.

Type

( Array( Name))

_property_ include_only_on_disk_assets

[Read-Write] If true, only on-disk assets will be returned. Be warned that this is rarely what you want and should only be used for performance reasons

Type

( bool)

_property_ object_paths

[Read-Write] The filter component containing specific object paths

Type

( Array( Name))

_property_ package_names

[Read-Write] The filter component for package names

Type

( Array( Name))

_property_ package_paths

[Read-Write] The filter component for package paths

Type

( Array( Name))

_property_ recursive_classes

[Read-Write] If true, subclasses of ClassNames will also be included and RecursiveClassesExclusionSet will be excluded.

Type

( bool)

_property_ recursive_classes_exclusion_set

[Read-Write] Only if bRecursiveClasses is true, the results will exclude classes (and subclasses) in this list

Type

( Set( Name))

_property_ recursive_paths

[Read-Write] If true, PackagePath components will be recursive

Type

( bool)
