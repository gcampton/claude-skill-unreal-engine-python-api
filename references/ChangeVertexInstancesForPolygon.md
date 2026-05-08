# `unreal.ChangeVertexInstancesForPolygon`

_class_ unreal.ChangeVertexInstancesForPolygon( _polygon_id=[-1]_, _perimeter_vertex_indices_and_instance_i_ds=[]_, _vertex_indices_and_instance_i_ds_for_each_hole=[]_)

Bases: `unreal.StructBase`

Change Vertex Instances for Polygon

**C++ Source:**

- **Plugin**: EditableMesh

- **Module**: EditableMesh

- **File**: EditableMeshTypes.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `perimeter_vertex_indices_and_instance_i_ds` (Array(VertexIndexAndInstanceID)): [Read-Write] A list of vertex numbers and vertex instance IDs to change for the polygon perimeter.

- `polygon_id` (PolygonID): [Read-Write] The polygon to set vertex instances on

- `vertex_indices_and_instance_i_ds_for_each_hole` (Array(VertexInstancesForPolygonHole)): [Read-Write] A list of vertex instance IDs for each hole.

_property_ perimeter_vertex_indices_and_instance_i_ds

[Read-Write] A list of vertex numbers and vertex instance IDs to change for the polygon perimeter.

Type

( Array( VertexIndexAndInstanceID))

_property_ polygon_id

[Read-Write] The polygon to set vertex instances on

Type

( PolygonID)

_property_ vertex_indices_and_instance_i_ds_for_each_hole

[Read-Write] A list of vertex instance IDs for each hole.

Type

( Array( VertexInstancesForPolygonHole))
