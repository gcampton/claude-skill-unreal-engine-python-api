# `unreal.TextJustify`

_class_ unreal.TextJustify

Bases: `EnumBase`

EText Justify

**C++ Source:**

- **Module**: Slate

- **File**: TextLayout.h

CENTER _: TextJustify_

Justify the text in the center.
Text flow direction has no impact on this justification mode.

Type:

1

INVARIANT_LEFT _: TextJustify_

Always justify the text to the left, regardless of the flow direction of the current culture.

Type:

3

INVARIANT_RIGHT _: TextJustify_

Always justify the text to the right, regardless of the flow direction of the current culture.

Type:

4

LEFT _: TextJustify_

Justify the text logically to the left.
When text is flowing left-to-right, this will align text visually to the left.
When text is flowing right-to-left, this will align text visually to the right.

Type:

0

RIGHT _: TextJustify_

Justify the text logically to the right.
When text is flowing left-to-right, this will align text visually to the right.
When text is flowing right-to-left, this will align text visually to the left.

Type:

2

### Table of Contents

- `unreal.TextJustify`
  - `TextJustify`
    - `TextJustify.CENTER`
    - `TextJustify.INVARIANT_LEFT`
    - `TextJustify.INVARIANT_RIGHT`
    - `TextJustify.LEFT`
    - `TextJustify.RIGHT`
