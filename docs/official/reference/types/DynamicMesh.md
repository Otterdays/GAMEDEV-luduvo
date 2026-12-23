<!-- Source: https://docs.luduvo.com/reference/types/DynamicMesh/ -->

# DynamicMesh

Type

DynamicMesh is a client-only runtime mesh handle created by [`DynamicMesh.new`](../../DynamicMesh/#new). Assign [Asset](#Asset) to an entity's `Mesh` component to render it.

## Asset
Field

```luau
Asset: string?
```

Asset is the local mesh asset id string for this mesh, or nil after [Destroy](#Destroy).

## VertexCount
Field

```luau
VertexCount: number
```

VertexCount is the current number of vertices stored in the mesh.

## IndexCount
Field

```luau
IndexCount: number
```

IndexCount is the current number of triangle indices stored in the mesh.

## AddVertex
Method

```luau
AddVertex(position: Vector3, normal: Vector3?, uv: Vector2?) -> number
```

AddVertex appends one vertex at `position` with optional `normal` and `uv` coordinates and returns its 0-based vertex index.

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
local i0 = mesh:AddVertex(Vector3.new(0, 0, 0), Vector3.YAxis, Vector2.Zero)
print(i0, mesh.VertexCount)
```

## AddTriangle
Method

```luau
AddTriangle(a: number, b: number, c: number) -> ()
```

AddTriangle appends one triangle using 0-based vertex indices `a`, `b`, and `c` in counterclockwise front-facing order.

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
local a = mesh:AddVertex(Vector3.new(0, 0, 0))
local b = mesh:AddVertex(Vector3.new(1, 0, 0))
local c = mesh:AddVertex(Vector3.new(0, 0, -1))
mesh:AddTriangle(a, b, c)
mesh:ComputeNormals()
```

## ComputeNormals
Method

```luau
ComputeNormals() -> ()
```

ComputeNormals recomputes smooth vertex normals from the mesh's triangles.

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
local a = mesh:AddVertex(Vector3.new(0, 0, 0))
local b = mesh:AddVertex(Vector3.new(1, 0, 0))
local c = mesh:AddVertex(Vector3.new(0, 1, 0))
mesh:AddTriangle(a, b, c)
mesh:ComputeNormals()
```

## SetCounts
Method

```luau
SetCounts(vertices: number, indices: number) -> ()
```

SetCounts resizes the mesh to `vertices` vertices and `indices` triangle indices before bulk writes with [WriteVertices](#WriteVertices) and [WriteIndices](#WriteIndices).

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
mesh:SetCounts(4, 6)
print(mesh.VertexCount, mesh.IndexCount)
```

## WriteVertices
Method

```luau
WriteVertices(data: buffer, offset: number, start: number, count: number) -> ()
```

WriteVertices copies `count` packed 32-byte vertices from byte `offset` in `data` starting at 0-based vertex index `start`.

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
mesh:SetCounts(1, 0)
local buf = buffer.create(32)
mesh:WriteVertices(buf, 0, 0, 1)
```

## WriteIndices
Method

```luau
WriteIndices(data: buffer, offset: number, start: number, count: number) -> ()
```

WriteIndices copies `count` 32-bit unsigned indices from byte `offset` in `data` starting at index position `start`.

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
mesh:SetCounts(3, 3)
local buf = buffer.create(12)
buffer.writeu32(buf, 0, 0)
buffer.writeu32(buf, 4, 1)
buffer.writeu32(buf, 8, 2)
mesh:WriteIndices(buf, 0, 0, 3)
```

## Clear
Method

```luau
Clear() -> ()
```

Clear resets both [VertexCount](#VertexCount) and [IndexCount](#IndexCount) to zero while keeping the handle alive.

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
mesh:AddVertex(Vector3.Zero)
mesh:Clear()
print(mesh.VertexCount)
```

## Destroy
Method

```luau
Destroy() -> ()
```

Destroy frees the mesh buffers and invalidates [Asset](#Asset).

> **Example**

```luau
-- Client script.
local mesh = DynamicMesh.new()
mesh:Destroy()
```
