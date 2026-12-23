<!-- Source: https://docs.luduvo.com/reference/types/Vector2/ -->

# Vector2

Type

Vector2 is an immutable 2D vector created with the [`Vector2`](../../Vector2/) constructor (`Vector2.new`) and constants (`Vector2.Zero`, `Vector2.One`, `Vector2.XAxis`, `Vector2.YAxis`).

## X
Field

```luau
X: number
```

X is the horizontal coordinate.

## Y
Field

```luau
Y: number
```

Y is the vertical coordinate.

## Magnitude
Field

```luau
Magnitude: number
```

Magnitude is the Euclidean length `math.sqrt(X * X + Y * Y)`.

## Unit
Field

```luau
Unit: Vector2
```

Unit is the length-1 vector pointing in the same direction, or `Vector2.Zero` when [Magnitude](#Magnitude) is zero.

## Dot
Method

```luau
Dot(other: Vector2) -> number
```

Dot returns the dot product `self.X * other.X + self.Y * other.Y`.

> **Example**

```luau
-- Server script.
print(Vector2.XAxis:Dot(Vector2.new(3, 4)))
```

## Lerp
Method

```luau
Lerp(goal: Vector2, alpha: number) -> Vector2
```

Lerp linearly interpolates from this vector toward `goal` by `alpha`.

> **Example**

```luau
-- Server script.
local mid = Vector2.Zero:Lerp(Vector2.new(10, 20), 0.5)
print(mid.X, mid.Y)
```

## __add
Function

```luau
__add(self, other: Vector2) -> Vector2
```

__add adds two `Vector2` values component-wise.

> **Example**

```luau
-- Server script.
local v = Vector2.new(1, 2) + Vector2.new(3, 4)
print(v.X, v.Y)
```

## __sub
Function

```luau
__sub(self, other: Vector2) -> Vector2
```

__sub subtracts `other` from this `Vector2` component-wise.

> **Example**

```luau
-- Server script.
local v = Vector2.new(5, 4) - Vector2.new(2, 1)
print(v.X, v.Y)
```

## __mul
Function

```luau
__mul(self, s: number) -> Vector2
```

__mul scales both components by `s`.

> **Example**

```luau
-- Server script.
local v = Vector2.new(2, 3) * 4
print(v.X, v.Y)
```

## __div
Function

```luau
__div(self, s: number) -> Vector2
```

__div divides both components by `s`.

> **Example**

```luau
-- Server script.
local v = Vector2.new(8, 4) / 2
print(v.X, v.Y)
```

## __unm
Function

```luau
__unm(self) -> Vector2
```

__unm negates both components.

> **Example**

```luau
-- Server script.
local v = -Vector2.new(2, -3)
print(v.X, v.Y)
```
