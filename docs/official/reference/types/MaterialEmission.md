<!-- Source: https://docs.luduvo.com/reference/types/MaterialEmission/ -->

# MaterialEmission

Type

MaterialEmission configures glow texture, color, and brightness.

## Texture
Field

```luau
Texture: string?
```

Texture is the emission map asset ID, or `nil`.

## Tint
Field

```luau
Tint: Color?
```

Tint is the `Color` multiplier (default `Color.new(1, 1, 1)`).

## Intensity
Field

```luau
Intensity: number?
```

Intensity is the brightness multiplier (default 1).
