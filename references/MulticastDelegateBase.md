# `unreal.MulticastDelegateBase`

_class_ unreal.MulticastDelegateBase( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed multicast delegate instances

__copy__() → struct–copythisUnrealdelegate

add_callable( _callable_) → None–addabindingtoaPythoncallabletotheinvocationlistofthisUnrealdelegate

add_callable_unique( _callable_) → None–addauniquebindingtoaPythoncallabletotheinvocationlistofthisUnrealdelegate

add_function( _obj_, _name_) → None–addabindingtoanamedUnrealfunctiononthegivenobjectinstancetotheinvocationlistofthisUnrealdelegate

add_function_unique( _obj_, _name_) → None–addauniquebindingtoanamedUnrealfunctiononthegivenobjectinstancetotheinvocationlistofthisUnrealdelegate

broadcast( _..._) → None–invokethisUnrealmulticastdelegate

_classmethod_ cast( _object_) → struct–castthegivenobjecttothisUnrealdelegatetype

clear() → None–cleartheinvocationlistofthisUnrealdelegate

contains_callable( _callable_) → bool–doestheinvocationlistofthisUnrealdelegatecontainabindingtoaPythoncallable

contains_function( _obj_, _name_) → bool–doestheinvocationlistofthisUnrealdelegatecontainabindingtoanamedUnrealfunctiononthegivenobjectinstance

copy() → struct–copythisUnrealdelegate

is_bound() → bool–isthisUnrealdelegateboundtosomething?

remove_callable( _callable_) → None–removeabindingtoaPythoncallablefromtheinvocationlistofthisUnrealdelegate

remove_function( _obj_, _name_) → None–removeabindingtoanamedUnrealfunctiononthegivenobjectinstancefromtheinvocationlistofthisUnrealdelegate

remove_object( _obj_) → None–removeallbindingsforthegivenobjectinstancefromtheinvocationlistofthisUnrealdelegate
