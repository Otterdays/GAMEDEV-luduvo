<!-- Source: https://docs.luduvo.com/reference/Navigation/ -->

# Navigation

Class · server scripts

Navigation finds walkable paths across the place over a navigation mesh owned by the server. Access it through [`World.Navigation`](../World/#Navigation), and walk individual characters along paths with [`PathFollower`](../PathFollower/).

The server builds the navigation mesh from the collision shapes of static parts (`Body.Motion = "Static"`) the first time a script calls [ComputePath](#ComputePath) or [`PathFollower:MoveTo`](../PathFollower/#MoveTo), and rebuilds affected tiles in the background when a static part is added, moved, resized, changed in motion mode, or destroyed. Trigger colliders and moving bodies stay out of the mesh. In Studio edit mode there is no mesh.

The mesh settings below save with the place. Write a single field such as `World.Navigation.AgentRadius = 1.5`, or assign a table such as `World.Navigation = { CellSize = 0.25, AgentRadius = 0.75 }` to validate and update multiple fields atomically. Updating a setting after the mesh exists rebuilds the mesh on the next frame and replans active `PathFollower` walks.

> **Example**

```luau
-- Server script.
World.Navigation = { AgentRadius = 1, AgentHeight = 5, CellSize = 0.5 }
local status, corners = World.Navigation:ComputePath(
    Vector3.new(0, 1, 0),
    Vector3.new(10, 1, 0)
)
print(status, #corners)
```

## ComputePath
MethodServer only

```luau
ComputePath(from: vector, to: vector, out: {vector}?) -> (PathResult, {vector})
```

ComputePath returns a `PathResult` (`"Complete"`, `"Partial"`, or `"None"`) and up to 256 corner positions along the shortest walkable path between `from` and `to`, filling `out` when provided so repeated queries can reuse one table. `"Complete"` reaches `to`, `"Partial"` ends at the closest reachable point, and `"None"` returns an empty array.

> **Effects**

- Searches for the navigation mesh within twice [AgentRadius](#AgentRadius) horizontally and [AgentHeight](#AgentHeight) vertically around each endpoint, so pass points on or slightly above walkable surfaces.
- Clears any leftover elements past the returned corner count when reusing `out`.

> **Example**

```luau
-- Server script.
local floor = World.Spawn({
    Shape = "Box",
    Size = Vector3.new(100, 1, 100),
    Position = Vector3.new(0, 0, 0),
    Body = { Motion = "Static" },
    Collider = {},
})

local corners: { vector } = {}
local result = World.Navigation:ComputePath(
    Vector3.new(-20, 1, -20),
    Vector3.new(20, 1, 20),
    corners
)
print(floor.Name, result, #corners)
```

## AgentRadius
PropertyServer only

```luau
AgentRadius: number
```

AgentRadius is how far paths stay clear of walls and ledge edges, in units. It must be above 0 and at most 64 times [CellSize](#CellSize).

**Default** `1`

## AgentHeight
PropertyServer only

```luau
AgentHeight: number
```

AgentHeight is the lowest ceiling height a path can pass under, in units. It must be above 0 and at most 255 times [CellHeight](#CellHeight).

**Default** `5`

## AgentMaxClimb
PropertyServer only

```luau
AgentMaxClimb: number
```

AgentMaxClimb is the tallest step height a path can climb, in units. It must be above 0 and at most [AgentHeight](#AgentHeight).

**Default** `2.45`

## AgentMaxSlope
PropertyServer only

```luau
AgentMaxSlope: number
```

AgentMaxSlope is the steepest walkable slope angle, in degrees, strictly above 0 and strictly below 90.

**Default** `45`

## CellSize
PropertyServer only

```luau
CellSize: number
```

CellSize is the horizontal width of one voxel cell in the navigation mesh, from 0.05 to 4 units. Smaller cells follow geometry more closely and take longer to build.

**Default** `0.5`

## CellHeight
PropertyServer only

```luau
CellHeight: number
```

CellHeight is the vertical height of one voxel cell in the navigation mesh, from 0.05 to 4 units.

**Default** `0.25`

## TileSize
PropertyServer only

```luau
TileSize: number
```

TileSize is the number of cells along one side of a square navigation mesh tile, as a whole number from 16 to 256. Smaller tiles rebuild faster when nearby parts change.

**Default** `64`
