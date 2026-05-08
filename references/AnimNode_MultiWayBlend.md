# `unreal.AnimNode_MultiWayBlend`

_class_ unreal.AnimNode_MultiWayBlend( _poses=[]_, _desired_alphas=[]_, _alpha_scale_bias=[1.0,0.0]_, _additive_node=False_, _normalize_alpha=True_)

Bases: `unreal.AnimNode_Base`

This represents a baked transition

**C++ Source:**

- **Module**: AnimGraphRuntime

- **File**: AnimNode_MultiWayBlend.h

**Editor Properties:** (see get_editor_property/set_editor_property)

- `additive_node` (bool): [Read-Write] Additive Node

- `alpha_scale_bias` (InputScaleBias): [Read-Write] Alpha Scale Bias

- `desired_alphas` (Array(float)): [Read-Write] Desired Alphas

- `normalize_alpha` (bool): [Read-Write] Normalize Alpha

- `poses` (Array(PoseLink)): [Read-Write] Poses

_property_ additive_node

[Read-Write] Additive Node

Type

( bool)

_property_ alpha_scale_bias

[Read-Write] Alpha Scale Bias

Type

( InputScaleBias)

_property_ desired_alphas

[Read-Write] Desired Alphas

Type

( Array( float))

_property_ normalize_alpha

[Read-Write] Normalize Alpha

Type

( bool)

_property_ poses

[Read-Write] Poses

Type

( Array( PoseLink))
