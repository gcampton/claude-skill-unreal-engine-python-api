# `unreal.Set`

_class_ unreal.Set( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed set instances

__copy__() → Set–copythisUnrealset

add( _value_) → None–addthegivenvaluetothisUnrealsetifnotalreadypresent

_classmethod_ cast( _type_, _obj_) → Set–castthegivenobjecttothisUnrealsettype

clear() → None–removeallvaluesfromthisUnrealset

copy() → Set–copythisUnrealset

difference( _...)->Set--returnthedifferencebetweenthisUnrealsetandtheotheriterablespassedforcomparison(ie_, _allvaluesthatareinthissetbutnottheothers_)

difference_update( _...)->None--makethissetthedifferencebetweenthisUnrealsetandtheotheriterablespassedforcomparison(ie_, _allvaluesthatareinthissetbutnottheothers_)

discard( _value_) → None–removethegivenvaluefromthisUnrealset,ordonothingifnotpresent

intersection( _...)->Set--returntheintersectionbetweenthisUnrealsetandtheotheriterablespassedforcomparison(ie_, _valuesthatarecommontoallofthesets_)

intersection_update( _...)->None--makethissettheintersectionbetweenthisUnrealsetandtheotheriterablespassedforcomparison(ie_, _valuesthatarecommontoallofthesets_)

isdisjoint( _other_) → bool–returnTrueifthereisanullintersectionbetweenthisUnrealsetandanother

issubset( _other_) → bool–returnTrueifanothersetcontainsthisUnrealset

issuperset( _other_) → bool–returnTrueifthisUnrealsetcontainsanother

pop() → value–removeandreturnanarbitraryvaluefromthisUnrealset,orraiseKeyErrorifthesetisempty

remove( _value_) → None–removethegivenvaluefromthisUnrealset,orraiseKeyErrorifnotpresent

symmetric_difference( _other)->Set--returnthesymmetricdifferencebetweenthisUnrealsetandanother(ie_, _valuesthatareinexactlyoneofthesets_)

symmetric_difference_update( _other)->None--makethissetthesymmetricdifferencebetweenthisUnrealsetandanother(ie_, _valuesthatareinexactlyoneofthesets_)

union( _...)->Set--returntheunionbetweenthisUnrealsetandtheotheriterablespassedforcomparison(ie_, _valuesthatareinanyset_)

update( _...)->None--makethissettheunionbetweenthisUnrealsetandtheotheriterablespassedforcomparison(ie_, _valuesthatareinanyset_)
