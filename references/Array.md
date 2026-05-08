# `unreal.Array`

_class_ unreal.Array( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed array instances

__copy__() → Array–copythisUnrealarray

append( _value)->None--appendthegivenvaluetotheendofthisUnrealarray(equivalenttoTArray::AddinC++_)

_classmethod_ cast( _type_, _obj_) → Array–castthegivenobjecttothisUnrealarraytype

copy() → Array–copythisUnrealarray

count( _value_) → integer–returnthenumberoftimesthatvalueappearsinthisthisUnrealarray

extend( _iterable)->None--extendthisUnrealarraybyappendingelementsfromthegiveniterable(equivalenttoTArray::AppendinC++_)

index( _value_, _start=0_, _stop=len)->integer--gettheindexofthefirstmatchingvalueinthisUnrealarray_, _orraiseValueErrorifmissing(equivalenttoTArray::IndexOfByKeyinC++_)

insert( _index_, _value_) → None–insertthegivenvalueatthegivenindexinthisUnrealarray

pop( _index=len-1_) → value–removeandreturnthevalueatthegivenindexinthisUnrealarray,orraiseIndexErroriftheindexisout-of-bounds

remove( _value_) → None–removethefirstmatchingvalueinthisUnrealarray,orraiseValueErrorifmissing

resize( _len_) → None–resizethisUnrealarraytoholdthegivennumberofelements

reverse() → None–reversethisUnrealarrayin-place

sort( _key=None_, _reverse=False_) → None–stablesortthisUnrealarrayin-place
