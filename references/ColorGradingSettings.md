# `unreal.ColorGradingSettings`

_class_ unreal.ColorGradingSettings( _global_=[[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[0.0,0.0,0.0,0.0]]_, _shadows=[[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[0.0,0.0,0.0,0.0]]_, _midtones=[[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[0.0,0.0,0.0,0.0]]_, _highlights=[[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[1.0,1.0,1.0,1.0],[0.0,0.0,0.0,0.0]]_, _shadows_max=0.09_, _highlights_min=0.5_)

Bases: `unreal.StructBase`

Color Grading Settings

**C++ Source:**

- **Module**: Engine

- **File**: Scene.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `global_` (ColorGradePerRangeSettings): [Read-Write] Global

- `highlights` (ColorGradePerRangeSettings): [Read-Write] Highlights

- `highlights_min` (float): [Read-Write] Highlights Min

- `midtones` (ColorGradePerRangeSettings): [Read-Write] Midtones

- `shadows` (ColorGradePerRangeSettings): [Read-Write] Shadows

- `shadows_max` (float): [Read-Write] Shadows Max

_property_ global_

[Read-Write] Global

Type

( ColorGradePerRangeSettings)

_property_ highlights

[Read-Write] Highlights

Type

( ColorGradePerRangeSettings)

_property_ highlights_min

[Read-Write] Highlights Min

Type

( float)

_property_ midtones

[Read-Write] Midtones

Type

( ColorGradePerRangeSettings)

_property_ shadows

[Read-Write] Shadows

Type

( ColorGradePerRangeSettings)

_property_ shadows_max

[Read-Write] Shadows Max

Type

( float)
