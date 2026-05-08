# `unreal.AnchorData`

_class_ unreal.AnchorData( _offsets=[0.0,0.0,0.0,0.0]_, _anchors=[[0.0,0.0],[0.0,0.0]]_, _alignment=[0.0,0.0]_)

Bases: `unreal.StructBase`

Anchor Data

**C++ Source:**

- **Module**: UMG

- **File**: CanvasPanelSlot.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `alignment` (Vector2D): [Read-Write] Alignment is the pivot point of the widget. Starting in the upper left at (0,0),
ending in the lower right at (1,1). Moving the alignment point allows you to move
the origin of the widget.

- `anchors` (Anchors): [Read-Write] Anchors.

- `offsets` (Margin): [Read-Write] Offset.

_property_ alignment

[Read-Write] Alignment is the pivot point of the widget. Starting in the upper left at (0,0),
ending in the lower right at (1,1). Moving the alignment point allows you to move
the origin of the widget.

Type

( Vector2D)

_property_ anchors

[Read-Write] Anchors.

Type

( Anchors)

_property_ offsets

[Read-Write] Offset.

Type

( Margin)
