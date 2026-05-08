# `unreal.Map`

_class_ unreal.Map( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed map instances

__copy__() → Map–copythisUnrealmap

_classmethod_ cast( _key_, _value_, _obj_) → Map–castthegivenobjecttothisUnrealmaptype

clear() → None–removeallitemsfromthisUnrealmap

copy() → Map–copythisUnrealmap

_classmethod_ fromkeys( _sequence_, _value=None)->Map--returnsanewUnrealmapofkeysfromthesequenceusingthegivenvalue(typesareinferred_)

get( _key_, _default=None_) → value–x[key]ifkeyinx,otherwisedefault

items() → view–aset-likeviewofthekey->valuepairsofthisUnrealmap

keys() → view–aset-likeviewofthekeysofthisUnrealmap

pop( _key_, _default=None_) → value–removekeyandreturnitsvalue,ordefaultifkeynotpresent,orraiseKeyErrorifnodefault

popitem() → pair–removeandreturnanarbitrarypairfromthisUnrealmap,orraiseKeyErrorifthemapisempty

setdefault( _key_, _default=None_) → value–setkeytodefaultifkeynotinxandreturnthenewvalueofkey

update( _..._) → None–updatethisUnrealmapfromthegivenmappingorsequencepairstypeorkey->valuearguments

values() → view–aviewofthevaluesofthisUnrealmap
