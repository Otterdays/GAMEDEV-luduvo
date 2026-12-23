<!-- Source: https://docs.luduvo.com/reference/types/Component/ -->

# Component

Type

Component is a typed component handle found in the `Component` namespace (such as `Component.Body` or `Component.PathFollower`) or returned by [`World.DefineComponent`](../../World/#DefineComponent). Pass it to [`Entity:Add`](../../Entity/#Add), [`Entity:Has`](../../Entity/#Has), [`Entity:Remove`](../../Entity/#Remove), and [`World.Query`](../../World/#Query), and connect to its lifecycle signals.

## Added
Field

```luau
Added: ComponentSignal<>
```

Added fires with `(entity)` when an entity gains this component.

> **Example**

```luau
-- Server script.
local Tag = World.DefineComponent("ComponentDocAdded")
local conn = Tag.Added:Connect(function(entity: Entity)
    print("added to", entity.Name)
end)
local e = World.Spawn({})
e:Add(Tag)
conn:Disconnect()
```

## Removed
Field

```luau
Removed: ComponentSignal<>
```

Removed fires with `(entity)` when an entity loses this component or is destroyed with it.

> **Example**

```luau
-- Server script.
local Tag = World.DefineComponent("ComponentDocRemoved")
local conn = Tag.Removed:Connect(function(entity: Entity)
    print("removed from", entity.Name)
end)
local e = World.Spawn({})
e:Add(Tag)
e:Remove(Tag)
conn:Disconnect()
```

## Changed
Field

```luau
Changed: Chg
```

Changed fires when a field of this component changes on an entity. Connect on a specific entity with `entity:On(Component.X.Changed, fn)` or globally with `Component.X.Changed:Connect(fn)`.

> **Example**

```luau
-- Server script.
local Counter = World.DefineComponent("ComponentDocChanged", { Value = 0 })
local e = World.Spawn({})
local view = e:Add(Counter)
e:On(Counter.Changed, function()
    print("changed:", view.Value)
end)
view.Value = 1
```
