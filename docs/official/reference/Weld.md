<!-- Source: https://docs.luduvo.com/reference/Weld/ -->

# Weld

Class · server and client scripts

Weld rigidly joins two physics bodies into one moving assembly at their current relative pose. Add `Component.Weld` on the server and set [Target](#Target) to another entity with a [`Body`](../Body/) outside this part's assembly.

> **Example**

```luau
-- Server script in a part: weld a handle on top of it.
local handle = World.Spawn({ Shape = "Box", Body = {} })
local pos = self.Position
if pos then
    handle.Position = pos + Vector3.new(0, 2, 0)
end
handle.Parent = World
handle:Add(Component.Weld)
local weld = handle.Weld
if weld then
    weld.Target = self
end
```

## Target
Property

```luau
Target: Entity?
```

Target is the entity this part is welded to, or nil when unwelded. Setting a target with a physics body outside this entity's assembly joins them at their current pose; setting nil separates them. Place a part before welding it to a character, because a welded part ignores later `Position` writes.

**Default** `nil`

## BreakForce
Property

```luau
BreakForce: number
```

BreakForce is the reaction force in Newtons that breaks this weld. At 0, the weld never breaks from force. Welds attached to characters never break.

**Default** `0`

## BreakTorque
Property

```luau
BreakTorque: number
```

BreakTorque is the reaction torque in Newton-meters that breaks this weld. At 0, the weld never breaks from torque.

**Default** `0`

## Joined
PropertyRead only

```luau
Joined: boolean
```

Joined is true while the physics solver currently holds this weld constraint active between two live bodies.

## Broken
PropertyServer onlyRead only

```luau
Broken: ComponentSignal<number, number>
```

Broken fires on the server with `(force, torque)` after this weld exceeds [BreakForce](#BreakForce) or [BreakTorque](#BreakTorque) and is removed.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Shape = "Box", Body = {}, Weld = { BreakForce = 500 } })
part:On(Component.Weld.Broken, function(force: number, torque: number)
    print("weld broke:", force, torque)
end)
```
