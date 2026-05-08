# `unreal.CommonNumberFormattingOptions`

_class_ unreal.CommonNumberFormattingOptions( _rounding_mode=RoundingMode.HALF_FROM_ZERO_, _use_grouping=True_, _minimum_integral_digits=1_, _maximum_integral_digits=324_, _minimum_fractional_digits=0_, _maximum_fractional_digits=0_)

Bases: `unreal.StructBase`

Common Number Formatting Options

**C++ Source:**

- **Plugin**: CommonUI

- **Module**: CommonUI

- **File**: CommonNumericTextBlock.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `maximum_fractional_digits` (int32): [Read-Write] How many fractional digits should be shown at maximum? May cause rounding. IE: HalfFromZero rounding and a maximum of 2 fractional digits means 0.009 -> “0.01”.

- `maximum_integral_digits` (int32): [Read-Write] How many integral digits should be shown at maximum? May cause rounding. IE: A maximum of 2 integral digits means 100.0 -> “99”.

- `minimum_fractional_digits` (int32): [Read-Write] How many fractional digits should be shown at minimum? May cause digit “padding”. IE: A minimum of 2 fractional digits means 1.0 -> “1.00”.

- `minimum_integral_digits` (int32): [Read-Write] How many integral digits should be shown at minimum? May cause digit “padding”. IE: A minimum of 3 integral digits means 1.0 -> “001”.

- `rounding_mode` (RoundingMode): [Read-Write] The rounding mode to be used when the actual value can not be precisely represented due to restrictions on the number of integral or fractional digits. See values for details.

- `use_grouping` (bool): [Read-Write] Should the numerals use group separators. IE: “1,000,000”

_property_ maximum_fractional_digits

HalfFromZero rounding and a maximum of 2 fractional digits means 0.009 -> “0.01”.

Type

(int32)

Type

[Read-Only] How many fractional digits should be shown at maximum? May cause rounding. IE

_property_ maximum_integral_digits

A maximum of 2 integral digits means 100.0 -> “99”.

Type

(int32)

Type

[Read-Only] How many integral digits should be shown at maximum? May cause rounding. IE

_property_ minimum_fractional_digits

A minimum of 2 fractional digits means 1.0 -> “1.00”.

Type

(int32)

Type

[Read-Only] How many fractional digits should be shown at minimum? May cause digit “padding”. IE

_property_ minimum_integral_digits

A minimum of 3 integral digits means 1.0 -> “001”.

Type

(int32)

Type

[Read-Only] How many integral digits should be shown at minimum? May cause digit “padding”. IE

_property_ rounding_mode

[Read-Only] The rounding mode to be used when the actual value can not be precisely represented due to restrictions on the number of integral or fractional digits. See values for details.

Type

( RoundingMode)

_property_ use_grouping

“1,000,000”

Type

( bool)

Type

[Read-Only] Should the numerals use group separators. IE
