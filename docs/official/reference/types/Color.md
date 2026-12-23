<!-- Source: https://docs.luduvo.com/reference/types/Color/ -->

# Color

Type

Color is an immutable linear RGBA color value created with the [`Color`](../../Color/) constructors (`Color.new`, `Color.fromRGB`, `Color.fromHex`, `Color.fromHSV`) and constants (`Color.White`, `Color.Black`, `Color.Transparent`).

## R
Field

```luau
R: number
```

R is the non-negative linear red channel.

## G
Field

```luau
G: number
```

G is the non-negative linear green channel.

## B
Field

```luau
B: number
```

B is the non-negative linear blue channel.

## A
Field

```luau
A: number
```

A is the alpha opacity channel in `[0, 1]`.

## Lerp
Method

```luau
Lerp(goal: Color, alpha: number) -> Color
```

Lerp linearly interpolates each RGBA channel from this color toward `goal` by `alpha` and returns the resulting color.

> **Example**

```luau
-- Server script.
local mid = Color.Black:Lerp(Color.White, 0.5)
print(mid.R, mid.G, mid.B)
```

## ToHSV
Method

```luau
ToHSV() -> (number, number, number)
```

ToHSV converts the color to `(hue, saturation, value)` where `hue` is in degrees `[0, 360)`.

> **Example**

```luau
-- Server script.
local h, s, v = Color.fromHSV(120, 1, 1):ToHSV()
print(math.round(h), s, v)
```

## WithAlpha
Method

```luau
WithAlpha(a: number) -> Color
```

WithAlpha returns a copy of this color with its alpha channel replaced by `a` in `[0, 1]`.

> **Example**

```luau
-- Server script.
local translucent = Color.White:WithAlpha(0.25)
print(translucent.A)
```

## ToHex
Method

```luau
ToHex() -> string
```

ToHex formats the color as a hexadecimal string.

> **Example**

```luau
-- Server script.
print(Color.fromRGB(255, 128, 0):ToHex())
```
