<!-- Source: https://docs.luduvo.com/reference/Collider/ -->

# Collider

Class · server and client scripts

Collider defines the collision shape, trigger behavior, physical surface overrides, assembly membership, and contact signals of an entity. Access it through `entity.Collider` after adding `Component.Collider`.

## Kind
Property

```luau
Kind: ColliderKind
```

Kind sets the collision shape: `"Auto"` follows the visual `Shape` (`Box`, `Sphere`, `Cylinder`, or `Wedge`), or pick `"Box"`, `"Sphere"`, `"Cylinder"`, `"Wedge"`, or `"Capsule"` explicitly.

**Default** `"Auto"`

## Trigger
Property

```luau
Trigger: boolean
```

Trigger turns the collider into a non-solid sensor volume that lets bodies pass through while firing [`Touched`](#Touched) and [`TouchEnded`](#TouchEnded).

**Default** `false`

> **Example**

```luau
-- Server script in a checkpoint part.
local col = self.Collider
if col then
    col.Trigger = true
end
self:On(Component.Collider.Touched, function(other: Entity)
    print(other.Name, "entered trigger")
end)
```

## Enabled
Property

```luau
Enabled: boolean
```

Enabled turns collision tests on or off for this collider without removing the component.

**Default** `true`

## Friction
Property

```luau
Friction: number
```

Friction overrides the surface friction of this collider. Call [`ClearMaterial`](#ClearMaterial) to revert back to the part's material.

## Restitution
Property

```luau
Restitution: number
```

Restitution overrides the bounciness (`0` to `1`) of this collider. Call [`ClearMaterial`](#ClearMaterial) to revert back to the part's material.

## Density
Property

```luau
Density: number
```

Density overrides the mass density of this collider. Call [`ClearMaterial`](#ClearMaterial) to revert back to the part's material.

## Root
PropertyRead only

```luau
Root: Entity
```

Root is the root entity of the welded physics assembly that contains this collider, settling pending welds made on the current tick.

## ClearMaterial
Method

```luau
ClearMaterial() -> ()
```

ClearMaterial removes per-collider `Friction`, `Restitution`, and `Density` overrides so the collider inherits values from its surface material again.

> **Example**

```luau
-- Server script in a part.
local col = self.Collider
if col then
    col:ClearMaterial()
end
```

## Members
Method

```luau
Members() -> { Entity }
```

Members returns an array of every entity in this collider's welded physics assembly, settling pending welds made on the current tick.

> **Example**

```luau
-- Server script in a part.
local col = self.Collider
if col then
    print(#col:Members())
end
```

## Detach
MethodServer only

```luau
Detach() -> ()
```

Detach breaks this collider off its welded assembly on the server so it and its descendants simulate as a separate body.

> **Example**

```luau
-- Server script in a welded part.
local col = self.Collider
if col then
    col:Detach()
end
```

## Touched
PropertyRead only

```luau
Touched: ComponentSignal<Entity>
```

Touched fires with the other entity when this collider begins overlapping another collider. Connect with `entity:On(Component.Collider.Touched, fn)`.

> **Example**

```luau
-- Server script in a pad part.
self:On(Component.Collider.Touched, function(hit: Entity)
    print(hit.Name, "touched")
end)
```

## TouchEnded
PropertyRead only

```luau
TouchEnded: ComponentSignal<Entity>
```

TouchEnded fires with the other entity when this collider stops overlapping another collider. Connect with `entity:On(Component.Collider.TouchEnded, fn)`.

## Hit
PropertyRead only

```luau
Hit: ComponentSignal<Entity, Vector3, Vector3, number>
```

Hit fires during a physics step with `(other, position, normal, speed)` when this collider impacts another body. Connect with `entity:On(Component.Collider.Hit, fn)`.

> **Example**

```luau
-- Server script in a floor part.
self:On(Component.Collider.Hit, function(other: Entity, position: vector, normal: vector, speed: number)
    if speed > 20 then
        print(other.Name, math.round(speed))
    end
end)
```
