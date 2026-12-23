<!-- Source: https://docs.luduvo.com/reference/types/Rect/ -->

# Rect

Type

Rect is an immutable 2D rectangle `(minX, minY, maxX, maxY)` in pixels, created with [`Rect.new`](../../Rect/#new).

## Min
Field

```luau
Min: Vector2
```

Min is the top-left corner as a [`Vector2`](../Vector2/).

## Max
Field

```luau
Max: Vector2
```

Max is the bottom-right corner as a [`Vector2`](../Vector2/).

## Width
Field

```luau
Width: number
```

Width is `Max.X - Min.X`.

## Height
Field

```luau
Height: number
```

Height is `Max.Y - Min.Y`.
