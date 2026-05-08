# `unreal.AudioVolumeSubmixOverrideSettings`

_class_ unreal.AudioVolumeSubmixOverrideSettings( _submix=None_, _submix_effect_chain=[]_, _crossfade_time=0.0_)

Bases: `unreal.StructBase`

Audio Volume Submix Override Settings

**C++ Source:**

- **Module**: Engine

- **File**: AudioVolume.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `crossfade_time` (float): [Read-Write] The amount of time to crossfade to the override for the submix chain

- `submix` (SoundSubmix): [Read-Write] The submix to override the effect chain of

- `submix_effect_chain` (Array(SoundEffectSubmixPreset)): [Read-Write] The submix effect chain to overrideac

_property_ crossfade_time

[Read-Only] The amount of time to crossfade to the override for the submix chain

Type

( float)

_property_ submix

[Read-Write] The submix to override the effect chain of

Type

( SoundSubmix)

_property_ submix_effect_chain

[Read-Only] The submix effect chain to overrideac

Type

( Array( SoundEffectSubmixPreset))
