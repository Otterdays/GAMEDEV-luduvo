<!-- Source: https://docs.luduvo.com/reference/types/ShapecastHit/ -->

# ShapecastHit

Type

ShapecastHit describes one contact along a sweep from [`Physics.Spherecast`](../../Physics/#Spherecast), [`Physics.Boxcast`](../../Physics/#Boxcast), or [`Physics.Capsulecast`](../../Physics/#Capsulecast).

## Entity
Field

```luau
Entity: Entity?
```

Entity is the hit `Entity`, or `nil` if destroyed.

## Position
Field

```luau
Position: Vector3
```

Position is the world-space contact point on the hit shape in units.

## Normal
Field

```luau
Normal: Vector3
```

Normal is the outward unit normal at `Position`, or `Vector3.new(0, 0, 0)` when shapes start deeply overlapping.

## Distance
Field

```luau
Distance: number
```

Distance is the distance in units along the sweep from `from` to contact (`Fraction` times the sweep length).

## Material
Field

```luau
Material: string
```

Material is the name of the hit entity's material, or `""` when the entity has no material or was destroyed.

## LocalPosition
Field

```luau
LocalPosition: Vector3
```

LocalPosition is the contact point in the hit entity's own frame, or `Position` when `Entity` is `nil`. See [`RaycastHit.LocalPosition`](../RaycastHit/#LocalPosition).

## LocalNormal
Field

```luau
LocalNormal: Vector3
```

LocalNormal is the outward unit normal in the hit entity's own frame, or `Normal` when `Entity` is `nil`. See [`RaycastHit.LocalNormal`](../RaycastHit/#LocalNormal).

## Fraction
Field

```luau
Fraction: number
```

Fraction is the sweep progress from `from` (`0`) to `to` (`1`) at contact.
