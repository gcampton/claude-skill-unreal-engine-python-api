# `unreal.CheckBoxStyle`

_class_ unreal.CheckBoxStyle( _check_box_type=SlateCheckBoxType.CHECK_BOX_, _unchecked_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _unchecked_hovered_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _unchecked_pressed_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _checked_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _checked_hovered_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _checked_pressed_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _undetermined_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _undetermined_hovered_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _undetermined_pressed_image=[[32.0,32.0],[0.0,0.0,0.0,0.0],[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED],None,SlateBrushDrawType.IMAGE,SlateBrushTileType.NO_TILE,SlateBrushMirrorType.NO_MIRROR]_, _padding=[2.0,0.0,0.0,0.0]_, _foreground_color=[[1.0,0.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_FOREGROUND]_, _border_background_color=[[1.0,1.0,1.0,1.0],SlateColorStylingMode.USE_COLOR_SPECIFIED]_, _checked_slate_sound=[None]_, _unchecked_slate_sound=[None]_, _hovered_slate_sound=[None]_)

Bases: `unreal.SlateWidgetStyle`

Represents the appearance of an SCheckBox

**C++ Source:**

- **Module**: SlateCore

- **File**: SlateTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `border_background_color` (SlateColor): [Read-Write] BorderBackgroundColor refers to the actual color and opacity of the supplied border image on toggle buttons

- `check_box_type` (SlateCheckBoxType): [Read-Write] The visual type of the checkbox

- `checked_hovered_image` (SlateBrush): [Read-Write] CheckBox appearance when checked and hovered

- `checked_image` (SlateBrush): [Read-Write] CheckBox appearance when the CheckBox is checked

- `checked_pressed_image` (SlateBrush): [Read-Write] CheckBox appearance when checked and pressed

- `checked_slate_sound` (SlateSound): [Read-Write] The sound the check box should play when checked

- `foreground_color` (SlateColor): [Read-Write] The foreground color

- `hovered_slate_sound` (SlateSound): [Read-Write] The sound the check box should play when initially hovered over

- `padding` (Margin): [Read-Write] Padding

- `unchecked_hovered_image` (SlateBrush): [Read-Write] CheckBox appearance when the CheckBox is unchecked and hovered

- `unchecked_image` (SlateBrush): [Read-Write] CheckBox appearance when the CheckBox is unchecked (normal)

- `unchecked_pressed_image` (SlateBrush): [Read-Write] CheckBox appearance when the CheckBox is unchecked and hovered

- `unchecked_slate_sound` (SlateSound): [Read-Write] The sound the check box should play when unchecked

- `undetermined_hovered_image` (SlateBrush): [Read-Write] CheckBox appearance when CheckBox is undetermined and hovered

- `undetermined_image` (SlateBrush): [Read-Write] CheckBox appearance when the CheckBox is undetermined

- `undetermined_pressed_image` (SlateBrush): [Read-Write] CheckBox appearance when CheckBox is undetermined and pressed

_property_ border_background_color

[Read-Write] BorderBackgroundColor refers to the actual color and opacity of the supplied border image on toggle buttons

Type

( SlateColor)

_property_ check_box_type

[Read-Write] The visual type of the checkbox

Type

( SlateCheckBoxType)

_property_ checked_hovered_image

[Read-Write] CheckBox appearance when checked and hovered

Type

( SlateBrush)

_property_ checked_image

[Read-Write] CheckBox appearance when the CheckBox is checked

Type

( SlateBrush)

_property_ checked_pressed_image

[Read-Write] CheckBox appearance when checked and pressed

Type

( SlateBrush)

_property_ checked_slate_sound

[Read-Write] The sound the check box should play when checked

Type

( SlateSound)

_property_ foreground_color

[Read-Write] The foreground color

Type

( SlateColor)

_property_ hovered_slate_sound

[Read-Write] The sound the check box should play when initially hovered over

Type

( SlateSound)

_property_ padding

[Read-Write] Padding

Type

( Margin)

_property_ unchecked_hovered_image

[Read-Write] CheckBox appearance when the CheckBox is unchecked and hovered

Type

( SlateBrush)

_property_ unchecked_image

[Read-Write] CheckBox appearance when the CheckBox is unchecked (normal)

Type

( SlateBrush)

_property_ unchecked_pressed_image

[Read-Write] CheckBox appearance when the CheckBox is unchecked and hovered

Type

( SlateBrush)

_property_ unchecked_slate_sound

[Read-Write] The sound the check box should play when unchecked

Type

( SlateSound)

_property_ undetermined_hovered_image

[Read-Write] CheckBox appearance when CheckBox is undetermined and hovered

Type

( SlateBrush)

_property_ undetermined_image

[Read-Write] CheckBox appearance when the CheckBox is undetermined

Type

( SlateBrush)

_property_ undetermined_pressed_image

[Read-Write] CheckBox appearance when CheckBox is undetermined and pressed

Type

( SlateBrush)
