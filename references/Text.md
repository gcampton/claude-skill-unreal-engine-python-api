# `unreal.Text`

_class_ unreal.Text( _*args_, _**kwargs_)

Bases: `unreal._WrapperBase`

Type for all UE4 exposed text instances

_classmethod_ as_currency( _val_, _code_) → Text–convertthegivennumber(specifiedinthesmallestunitforthegivencurrency)toaculturecorrectUnrealtextcurrencyrepresentation

_classmethod_ as_number( _num_) → Text–convertthegivennumbertoaculturecorrectUnrealtextrepresentation

_classmethod_ as_percent( _num_) → Text–convertthegivennumbertoaculturecorrectUnrealtextpercentgagerepresentation

_classmethod_ cast( _object_) → Text–castthegivenobjecttothisUnrealtexttype

format( _...)->Text--usethisUnrealtextasaformatpatternandgenerateanewtextusingtheformatarguments(maybeamapping_, _sequence_, _orsetof(optionallynamed)arguments_)

is_culture_invariant() → bool–isthisUnrealtextcultureinvariant?

is_empty() → bool–isthisUnrealtextempty?

is_empty_or_whitespace() → bool–isthisUnrealtextemptyoronlywhitespace?

is_from_string_table() → bool–isthisUnrealtextreferencingastringtableentry?

is_transient() → bool–isthisUnrealtexttransient?

to_lower() → Text–convertthisUnrealtexttolowercaseinaculturecorrectway

to_upper() → Text–convertthisUnrealtexttouppercaseinaculturecorrectway
