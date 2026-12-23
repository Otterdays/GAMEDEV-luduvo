<!-- Source: https://docs.luduvo.com/reference/types/MaterialStuds/ -->

# MaterialStuds

Type

MaterialStuds configures top and bottom stud textures for `"Stud"` materials.

## ColorTop
Field

```luau
ColorTop: string?
```

ColorTop is the top-face color and alpha-occlusion texture asset ID, or `nil`.

## NormalTop
Field

```luau
NormalTop: string?
```

NormalTop is the top-face normal map asset ID, or `nil`. Red and green point opposite to [`MaterialSurface`](../MaterialSurface/) `Normal`.

## ColorBottom
Field

```luau
ColorBottom: string?
```

ColorBottom is the bottom-face color and alpha-occlusion texture asset ID, or `nil`.

## NormalBottom
Field

```luau
NormalBottom: string?
```

NormalBottom is the bottom-face normal map asset ID, or `nil`, with the same channels as [`NormalTop`](#NormalTop).

## StudsPerTile
Field

```luau
StudsPerTile: number?
```

StudsPerTile is units per texture repeat, greater than 0 (default 1).
