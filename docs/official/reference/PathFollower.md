<!-- Source: https://docs.luduvo.com/reference/PathFollower/ -->

# PathFollower

Class · server and client scripts

PathFollower steers a character entity along a walkable path computed from [`World.Navigation`](../Navigation/). The entity needs `Locomotion` and `CharacterMoveIntent` (for example a spawned `Character` prefab).

Add `Component.PathFollower` on the server, call [MoveTo](#MoveTo) to start walking, read [Destination](#Destination) or [Waypoints](#Waypoints) to inspect the active route, and listen to [Finished](#Finished) (`Component.PathFollower.Finished`) to react when the walk ends.

> **Example**

```luau
-- Server script.
local npc = World.Spawn({
    Position = Vector3.new(0, 3, 0),
    Shape = "Box",
    CharacterPhysics = true,
    Locomotion = {},
    PathFollower = { ReachRadius = 1.5 },
})
npc:On(Component.PathFollower.Finished, function(reason)
    print("walk ended:", reason)
end)
if npc.PathFollower then
    local result = npc.PathFollower:MoveTo(Vector3.new(12, 1, 0))
    print(result)
end
```

## ReachRadius
Property

```luau
ReachRadius: number
```

ReachRadius is the horizontal distance, in units, at which the character counts as having reached a waypoint or destination. Valid range is 0.01 to 1000.

**Default** `1`

## LookaheadDistance
Property

```luau
LookaheadDistance: number
```

LookaheadDistance is how far ahead along the waypoint chain the steering logic aims, in units. Valid range is 0 to 1000.

**Default** `2`

## StuckTimeout
Property

```luau
StuckTimeout: number
```

StuckTimeout is the time, in seconds, the character can stay within 0.05 units of one spot before jumping once to try clearing an obstacle. Staying stuck for twice StuckTimeout ends the walk with `"Stuck"`. Valid range is 0.05 to 60.

**Default** `0.5`

## Destination
PropertyServer onlyRead only

```luau
Destination: Vector3?
```

Destination is the current target world position while a walk is active, or nil when idle. Server scripts only.

**Default** `nil`

## Waypoints
PropertyServer onlyRead only

```luau
Waypoints: { Vector3 }?
```

Waypoints is an array of remaining world-space corner positions along the active path, or nil when no walk is active. Server scripts only.

**Default** `nil`

## MoveTo
MethodServer only

```luau
MoveTo(target: Vector3) -> PathResult
```

MoveTo computes a path to `target` on the server navigation mesh, begins walking the character along it, and returns a `PathResult` (`"Complete"`, `"Partial"`, or `"None"`). Calling MoveTo during an active walk replaces the route and ends the prior walk with `"Replaced"`.

> **Effects**

- On `"None"`, the character stays idle and [Destination](#Destination) remains nil.
- When static geometry changes along the route, the server replans automatically; if no path remains, the walk ends with `"Unreachable"`.

> **Example**

```luau
-- Server script.
local npc = World.Spawn({
    Position = Vector3.new(0, 3, 0),
    Shape = "Box",
    CharacterPhysics = true,
    Locomotion = {},
    PathFollower = {},
})
local follower = npc.PathFollower
if follower then
    local result = follower:MoveTo(Vector3.new(20, 1, 10))
    if result == "None" then
        print("no walkable path")
    end
end
```

## Stop
MethodServer only

```luau
Stop() -> ()
```

Stop cancels the active walk, zeroes the character's movement intent so it slows down naturally, and emits [Finished](#Finished) with `"Stopped"` if a walk was active.

> **Example**

```luau
-- Server script.
local npc = World.Spawn({
    Position = Vector3.new(0, 3, 0),
    Shape = "Box",
    CharacterPhysics = true,
    Locomotion = {},
    PathFollower = {},
})
local follower = npc.PathFollower
if follower then
    follower:MoveTo(Vector3.new(20, 1, 0))
    follower:Stop()
end
```

## Finished
PropertyServer onlyRead only

```luau
Finished: ComponentSignal<PathEndReason>
```

Finished fires on the server when a walk ends, with a `PathEndReason` string: `"Arrived"` (reached the full destination), `"Unreachable"` (stopped at the end of a partial path or lost the path after a navmesh rebuild), `"Stuck"` (failed to make progress past twice [StuckTimeout](#StuckTimeout)), `"Stopped"` (canceled by [Stop](#Stop)), `"Replaced"` (superseded by another [MoveTo](#MoveTo)), `"Died"` (the character died), or `"Removed"` (the component or path was removed).

> **Example**

```luau
-- Server script.
local npc = World.Spawn({
    Position = Vector3.new(0, 3, 0),
    Shape = "Box",
    CharacterPhysics = true,
    Locomotion = {},
    PathFollower = {},
})
npc:On(Component.PathFollower.Finished, function(reason)
    if reason == "Arrived" then
        print("arrived at goal")
    end
end)
```
