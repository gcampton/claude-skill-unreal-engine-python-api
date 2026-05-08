# `unreal.CoarseLocalizationSettings`

_class_ unreal.CoarseLocalizationSettings( _enable=False_, _enable_gps=False_, _enable_wifi=False_, _ble_beacon_uui_ds=[]_)

Bases: `unreal.StructBase`

Coarse Localization Settings

**C++ Source:**

- **Plugin**: AzureSpatialAnchors

- **Module**: AzureSpatialAnchors

- **File**: AzureSpatialAnchorsTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `ble_beacon_uui_ds` (Array(str)): [Read-Write] List of bluetooth beacon uuids that can be used for localization (“bluetooth” must also be enabled in Project Settings->Platforms->Hololens->Capabilities)

- `enable` (bool): [Read-Write] If true coarse localization will be active

- `enable_gps` (bool): [Read-Write] If true GPS can be used for localization (“location” must also be enabled in Project Settings->Platforms->Hololens->Capabilities)

- `enable_wifi` (bool): [Read-Write] If true WiFi can be used for localization (“wiFiControl” must also be enabled in Project Settings->Platforms->Hololens->Capabilities)

_property_ ble_beacon_uui_ds

[Read-Write] List of bluetooth beacon uuids that can be used for localization (“bluetooth” must also be enabled in Project Settings->Platforms->Hololens->Capabilities)

Type

( Array( str))

_property_ enable

[Read-Write] If true coarse localization will be active

Type

( bool)

_property_ enable_gps

[Read-Write] If true GPS can be used for localization (“location” must also be enabled in Project Settings->Platforms->Hololens->Capabilities)

Type

( bool)

_property_ enable_wifi

[Read-Write] If true WiFi can be used for localization (“wiFiControl” must also be enabled in Project Settings->Platforms->Hololens->Capabilities)

Type

( bool)
