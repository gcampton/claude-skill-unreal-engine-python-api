# `unreal.ContentBrowserItem`

_class_ unreal.ContentBrowserItem

Bases: `unreal.StructBase`

Representation of a Content Browser item.

FContentBrowserItem is potentially a composite of multiple internal items (eg, combining equivalent folder items from different data sources),
and defers back to these internal items to provide its functionality (via the data source that owns each internal item).

**C++ Source:**

- **Module**: ContentBrowserData

- **File**: ContentBrowserItem.h

get_display_name() → Text

Get Display Name

Returns

Return type

Text

get_virtual_path() → Name

Get Virtual Path

Returns

Return type

Name

is_file() → bool

Is File

Returns

Return type

bool

is_folder() → bool

Is Folder

Returns

Return type

bool
