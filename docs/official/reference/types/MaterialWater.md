<!-- Source: https://docs.luduvo.com/reference/types/MaterialWater/ -->

# MaterialWater

Type

MaterialWater configures optics, foam, flow, and waves for `"Water"` materials.

## Absorption
Field

```luau
Absorption: Vector3?
```

Absorption is the `Vector3` light absorption rate per unit of depth (default `Vector3.new(0, 0, 0)`).

## DepthScale
Field

```luau
DepthScale: number?
```

DepthScale scales optical water depth (default 1).

## Refraction
Field

```luau
Refraction: number?
```

Refraction sets underwater distortion strength (default 0).

## FoamScale
Field

```luau
FoamScale: number?
```

FoamScale scales wave-crest foam intensity (default 1).

## FoamDepth
Field

```luau
FoamDepth: number?
```

FoamDepth sets the shoreline depth in units where foam appears (default 0).

## FlowSpeed
Field

```luau
FlowSpeed: number?
```

FlowSpeed sets the animation speed for `FlowMap` and `Foam` (default 0).

## FlowScale
Field

```luau
FlowScale: number?
```

FlowScale sets the UV repeat scale for `FlowMap` and `Foam` (default 1).

## WaveAmplitude
Field

```luau
WaveAmplitude: number?
```

WaveAmplitude scales wave height (default 0). When `WaveAmplitude` is nonzero, box water parts displace their top face and cast caustics.

## WaveScale
Field

```luau
WaveScale: number?
```

WaveScale scales spatial wave frequency (default 1).

## WaveSpeed
Field

```luau
WaveSpeed: number?
```

WaveSpeed scales wave speed (default 0).

## FlowMap
Field

```luau
FlowMap: string?
```

FlowMap is the flow normal map asset ID, or `nil`.

## Foam
Field

```luau
Foam: string?
```

Foam is the foam texture asset ID, or `nil`.
