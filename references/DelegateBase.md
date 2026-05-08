# `unreal.DelegateBase`

_class_ unreal.DelegateBase( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed delegate instances

__copy__() → delegate–copythisUnrealdelegate

bind_callable( _callable_) → None–bindthisUnrealdelegatetoaPythoncallable

bind_delegate( _delegate_) → None–bindthisUnrealdelegatetothesameobjectandfunctionasanotherdelegate

bind_function( _obj_, _name_) → None–bindthisUnrealdelegatetoanamedUnrealfunctiononthegivenobjectinstance

_classmethod_ cast( _object_) → struct–castthegivenobjecttothisUnrealdelegatetype

copy() → struct–copythisUnrealdelegate

execute( _..._) → value–callthisUnrealdelegate,buterrorifit’sunbound

execute_if_bound( _..._) → value–callthisUnrealdelegate,butonlyifit’sboundtosomething

is_bound() → bool–isthisUnrealdelegateboundtosomething?

unbind() → None–unbindthisUnrealdelegate
