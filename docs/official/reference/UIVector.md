<!-- Source: https://docs.luduvo.com/reference/UIVector/ -->

# UIVector

Global · `UIVector` · server and client scripts

UIVector is an immutable 2D UI coordinate combining fractional parent `Scale` (`Vector2`) and fixed `Points` (`Vector2`). Add, subtract, negate, or blend UIVectors with `+`, `-`, unary `-`, and `:Lerp`. See the [`UIVector` type](../types/UIVector/) for instance fields and methods.

> **Example**

```luau
-- Client script: size a panel to half the parent plus 20 points.
local panel = World.Spawn({ Box = {}, Panel = {} })
local box = panel.Box
if box then
    box.Size = UIVector.new(0.5, 0.25, 20, 10)
end
```

## new
Function

```luau
new(scaleX: number, scaleY: number, pointsX: number, pointsY: number) -> UIVector
```

`UIVector.new` creates a `UIVector` from `scaleX`, `scaleY`, `pointsX`, and `pointsY`.

> **Example**

```luau
-- Client script: build a combined scale and points size.
local size = UIVector.new(0.5, 0.5, -16, -16)
print(size.Scale.X, size.Points.X)
```

## fromScale
Function

```luau
fromScale(x: number, y: number) -> UIVector
```

`UIVector.fromScale` creates a `UIVector` with `Scale` set to `(x, y)` and zero points.

> **Example**

```luau
-- Client script: fill the parent container.
local full = UIVector.fromScale(1, 1)
print(full.Scale.X, full.Scale.Y)
```

## fromPoints
Function

```luau
fromPoints(x: number, y: number) -> UIVector
```

`UIVector.fromPoints` creates a `UIVector` with `Points` set to `(x, y)` and zero scale.

> **Example**

```luau
-- Client script: fixed-size button in points.
local buttonSize = UIVector.fromPoints(160, 44)
print(buttonSize.Points.X, buttonSize.Points.Y)
```

## Zero
PropertyRead only

```luau
Zero: UIVector
```

`UIVector.Zero` is the zero UIVector (`0, 0, 0, 0`).

**Default** `UIVector.new(0, 0, 0, 0)`
