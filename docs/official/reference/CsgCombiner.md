<!-- Source: https://docs.luduvo.com/reference/CsgCombiner/ -->

# CsgCombiner

Class · server and client scripts

CsgCombiner combines child parts into one union or intersection that [`Csg`](../Csg/) creates. Its parts stay inside it. Moving or resizing a part inside rebuilds the combined shape, while changing the combiner's `Size` stretches the result without a rebuild.

> **Example**

```luau
-- Server script in a wall part: cut a doorway and paint the wall white.
if self.Body then self.Body.Motion = "Static" end
self.Size = Vector3.new(12, 8, 1)

local doorway = World.Spawn({ Shape = "Box" })
if doorway.Body then doorway.Body.Motion = "Static" end
doorway.Size = Vector3.new(4, 7, 2)
local pos = self.Position
if pos then
    doorway.Position = pos
end

local wall = Csg.Subtract(self, { doorway })
if wall then
    wall.Color = Color.new(1, 1, 1)
end
```

## Operation
Property

```luau
Operation: CsgOperation
```

Operation is `"Union"` or `"Intersection"`. A union adds its positive parts together and cuts out any child with `CsgNegative`; an intersection keeps only the volume every positive part shares.

## UsePartColor
Property

```luau
UsePartColor: boolean
```

UsePartColor draws every face in the combiner's own color and material instead of those of the source parts.

## Collision
Property

```luau
Collision: CsgCollision
```

Collision sets how the combiner collides. `"Default"` gives an anchored combiner its exact shape and an unanchored one a convex hull per separate piece. `"Hull"` uses one convex hull around the whole shape, and `"Box"` uses the bounding box.

## Failure
PropertyServer onlyRead only

```luau
Failure: CsgFailure?
```

Failure is the latest server CSG failure reason (`CsgFailure`: `"Empty"`, `"NotSolid"`, `"TooComplex"`, `"Changed"`, or `"Failed"`), or nil when the last rebuild succeeded.

## Built
PropertyServer onlyRead only

```luau
Built: ComponentSignal<CsgResult>
```

Built fires on the server with a `CsgResult` (`"Success"`, `"Empty"`, `"NotSolid"`, `"TooComplex"`, `"Changed"`, or `"Failed"`) when an asynchronous CSG rebuild finishes.

> **Example**

```luau
-- Server script.
local combiner = World.Spawn({ Shape = "Box", CsgCombiner = {} })
combiner:On(Component.CsgCombiner.Built, function(result)
    print("csg rebuild:", result)
end)
```
