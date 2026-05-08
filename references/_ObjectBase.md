# `unreal._ObjectBase`

_class_ unreal._ObjectBase( _outer=None_, _name='None'_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed object instances

call_method( _name_, _args=tuple()_, _kwargs=dict()_) → object–callamethodonthisobjectviaUnrealreflectionusingthegivenordered(tuple)ornamed(dict)argumentdata-allowscallingmethodsthatdon’thavePythonglue

_classmethod_ cast( _object_) → Object–castthegivenobjecttothisUnrealobjecttype

get_class() → Class–gettheUnrealclassofthisinstance

_classmethod_ get_default_object() → Object–gettheUnrealclassdefaultobject(CDO)ofthistype

get_editor_property( _name_) → object–getthevalueofanypropertyvisibletotheeditor

get_fname() → FName–getthenameofthisinstance

get_full_name() → str–getthefullname(classname+fullpath)ofthisinstance

get_name() → str–getthenameofthisinstance

get_outer( _)->Object--gettheouterobjectfromthisinstance(ifany_)

get_outermost() → Package–gettheoutermostobject(thepackage)fromthisinstance

get_path_name() → str–getthepathnameofthisinstance

get_typed_outer( _type)->type()--getthefirstouterobjectofthegiventypefromthisinstance(ifany_)

get_world( _)->World--gettheworldassociatedwiththisinstance(ifany_)

modify( _bool)->bool--informthatthisinstanceisabouttobemodified(trackschangesforundo/redoiftransactional_)

rename( _name=None_, _outer=None_) → bool–renamethisinstance

set_editor_properties( _property_info_) → None–setthevalueofanypropertiesvisibletotheeditor(fromaname->valuedict),ensuringthatthepre/postchangenotificationsarecalled

set_editor_property( _name_, _value_, _notify_mode=PropertyAccessChangeNotifyMode.DEFAULT_) → None–setthevalueofanypropertyvisibletotheeditor,ensuringthatthepre/postchangenotificationsarecalled

_classmethod_ static_class() → Class–gettheUnrealclassofthistype
