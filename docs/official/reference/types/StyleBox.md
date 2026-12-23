<!-- Source: https://docs.luduvo.com/reference/types/StyleBox/ -->

# StyleBox

Type

StyleBox is an immutable UI surface style created with [`StyleBox.new`](../../StyleBox/#new).

> **Example**

```luau
-- Client script.
local box = StyleBox.new({
    Color = Color.White,
    CornerRadius = 6,
})
print(box.CornerRadius) -- prints 6
```

## Color
Field

```luau
Color: Color
```

Color is the fill [`Color`](../../Color/) of the surface.

## BorderColor
Field

```luau
BorderColor: Color?
```

BorderColor is the border [`Color`](../../Color/), or `nil` when unset.

## BorderWidth
Field

```luau
BorderWidth: number
```

BorderWidth is the non-negative border thickness in points.

## CornerRadius
Field

```luau
CornerRadius: number
```

CornerRadius is the non-negative corner rounding radius in points.

## Padding
Field

```luau
Padding: Insets
```

Padding is the inner [`Insets`](../Insets/) padding.

## Image
Field

```luau
Image: string?
```

Image is the background texture asset id string, or `nil` when unset.

## Slice
Field

```luau
Slice: Insets?
```

Slice is the nine-slice border [`Insets`](../Insets/), or `nil` when unset.
