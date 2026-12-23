<!-- Source: https://docs.luduvo.com/reference/types/UIVector/ -->

# UIVector

Type

UIVector is an immutable 2D UI coordinate combining fractional parent [Scale](#Scale) and fixed [Points](#Points), created with the [`UIVector`](../../UIVector/) constructors (`UIVector.new`, `UIVector.fromScale`, `UIVector.fromPoints`) and `UIVector.Zero`.

## Scale
Field

```luau
Scale: Vector2
```

Scale is the fractional parent-size component as a [`Vector2`](../Vector2/).

## Points
Field

```luau
Points: Vector2
```

Points is the fixed offset component in UI points as a [`Vector2`](../Vector2/).

## __add
Function

```luau
__add(self, other: UIVector) -> UIVector
```

__add adds the `Scale` and `Points` components of two `UIVector` values.

> **Example**

```luau
-- Server script.
local sum = UIVector.fromScale(0.5, 0.5) + UIVector.fromPoints(12, -8)
print(sum.Scale.X, sum.Points.X)
```

## __sub
Function

```luau
__sub(self, other: UIVector) -> UIVector
```

__sub subtracts `other`'s `Scale` and `Points` from this `UIVector`.

> **Example**

```luau
-- Server script.
local inset = UIVector.fromScale(1, 1) - UIVector.fromPoints(32, 32)
print(inset.Points.X, inset.Points.Y)
```

## Lerp
Method

```luau
Lerp(goal: UIVector, alpha: number) -> UIVector
```

Lerp linearly interpolates both `Scale` and `Points` toward `goal` by `alpha`.

> **Example**

```luau
-- Server script.
local mid = UIVector.Zero:Lerp(UIVector.fromScale(1, 0.5), 0.5)
print(mid.Scale.X, mid.Scale.Y)
```
