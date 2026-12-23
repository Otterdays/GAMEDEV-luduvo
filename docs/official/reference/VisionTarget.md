<!-- Source: https://docs.luduvo.com/reference/VisionTarget/ -->

# VisionTarget

Class · server and client scripts

VisionTarget marks an entity on the server so entities with [`Vision`](../Vision/) can detect it inside their forward sight cone.

> **Example**

```luau
-- Server script.
local target = World.Spawn({
    Position = Vector3.new(0, 2, -10),
    Shape = "Box",
    VisionTarget = { Offset = Vector3.new(0, 1, 0) },
})
print(target.VisionTarget and target.VisionTarget.Offset)
```

## Offset
Property

```luau
Offset: Vector3
```

Offset is the local-space aim point offset from the target entity's position that [`Vision`](../Vision/) casts its line-of-sight ray toward, in units.

**Default** `Vector3.new(0, 0, 0)`
