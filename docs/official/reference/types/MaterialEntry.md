<!-- Source: https://docs.luduvo.com/reference/types/MaterialEntry/ -->

# MaterialEntry

Type

MaterialEntry is one entry from [`Materials.GetMaterials`](../../Materials/#GetMaterials).

## Id
Field

```luau
Id: string
```

Id is the material asset ID string.

## Name
Field

```luau
Name: string
```

Name is the material name, 1 to 31 bytes.

## Pipeline
Field

```luau
Pipeline: MaterialPipeline
```

Pipeline is `"Opaque"`, `"Cutout"`, `"Transparent"`, `"Water"`, or `"Decal"` (`EnumMaterialPipeline`).

## Model
Field

```luau
Model: SurfaceModel
```

Model is `"UV"`, `"Triplanar"`, or `"Stud"` (`EnumSurfaceModel`).
