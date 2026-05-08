# `unreal.StructBase`

_class_ unreal.StructBase( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed struct instances

__copy__() → struct–copythisUnrealstruct

assign( _object_) → None–assignthevalueofthisUnrealstructtovalueofthegivenobject

_classmethod_ cast( _object_) → struct–castthegivenobjecttothisUnrealstructtype

copy() → struct–copythisUnrealstruct

get_editor_property( _name_) → object–getthevalueofanypropertyvisibletotheeditor

set_editor_properties( _property_info_) → None–setthevalueofanypropertiesvisibletotheeditor(fromaname->valuedict),ensuringthatthepre/postchangenotificationsarecalled

set_editor_property( _name_, _value_, _notify_mode=PropertyAccessChangeNotifyMode.DEFAULT_) → None–setthevalueofanypropertyvisibletotheeditor,ensuringthatthepre/postchangenotificationsarecalled

_classmethod_ static_struct() → Struct–gettheUnrealstructofthistype

to_tuple() → tuple–breakthisUnrealstructintoatupleofitsproperties
