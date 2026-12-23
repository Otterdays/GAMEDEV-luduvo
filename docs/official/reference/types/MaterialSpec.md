<!-- Source: https://docs.luduvo.com/reference/types/MaterialSpec/ -->

# MaterialSpec

Type

MaterialSpec describes a material for [`Materials.DefineMaterial`](../../Materials/#DefineMaterial) and [`Materials.GetMaterial`](../../Materials/#GetMaterial).

## Name
Field

```luau
Name: string
```

Name is 1 to 31 bytes, defaulting to the next unused `"Material<n>"`.

## Pipeline
Field

```luau
Pipeline: MaterialPipeline?
```

Pipeline is `"Opaque"`, `"Cutout"`, `"Transparent"`, `"Water"`, or `"Decal"` (`MaterialPipeline`). `"Water"` and `"Decal"` require `Model` `"UV"`; when `Shader` is set, `Pipeline` defaults to `"Opaque"` and allows `"Opaque"`, `"Cutout"`, or `"Transparent"`.

Anchored `"Water"` parts are swimmable fluid volumes; unanchored `"Water"` parts stay solid.

## Model
Field

```luau
Model: SurfaceModel?
```

Model is `"UV"`, `"Triplanar"`, or `"Stud"` (`SurfaceModel`), defaulting to `"UV"` when `Shader` is set.

## Shader
Field

```luau
Shader: string?
```

Shader is a shader file name in `shaders/` without `.slang`, or `nil`; see [writing a material shader](../../pages/shaders/).

## Blend
Field

```luau
Blend: MaterialBlend?
```

Blend is `"Alpha"` or `"Additive"` (`MaterialBlend`, default `"Alpha"`). Requires `Shader`; see [transparent materials](../../pages/shaders/#transparent-materials).

## Faces
Field

```luau
Faces: MaterialFaces?
```

Faces is `"Front"`, `"Back"`, or `"Both"` (`MaterialFaces`, default `"Front"`). Requires `Shader`; see [faces](../../pages/shaders/#faces).

## Params
Field

```luau
Params: { [string]: MaterialParamValue }?
```

Params maps up to 16 shader field names to numbers, vectors, booleans, or texture asset IDs, or is `nil`. Update values at runtime with [`Materials.SetParam`](../../Materials/#SetParam).

## Surface
Field

```luau
Surface: MaterialSurface?
```

Surface is the [`MaterialSurface`](../MaterialSurface/) table, optional when `Shader` is set.

## Emission
Field

```luau
Emission: MaterialEmission?
```

Emission is the [`MaterialEmission`](../MaterialEmission/) table, or `nil`.

## Studs
Field

```luau
Studs: MaterialStuds?
```

Studs is the [`MaterialStuds`](../MaterialStuds/) table when `Model` is `"Stud"`, or `nil`.

## Water
Field

```luau
Water: MaterialWater?
```

Water is the [`MaterialWater`](../MaterialWater/) table when `Pipeline` is `"Water"`, or `nil`.

## Physics
Field

```luau
Physics: MaterialPhysics?
```

Physics is the [`MaterialPhysics`](../MaterialPhysics/) table, or `nil`.

## Footsteps
Field

```luau
Footsteps: MaterialAudio?
```

Footsteps is the [`MaterialAudio`](../MaterialAudio/) table for footsteps, or `nil`.

## Impacts
Field

```luau
Impacts: MaterialAudio?
```

Impacts is the [`MaterialAudio`](../MaterialAudio/) table for impacts, or `nil`.
