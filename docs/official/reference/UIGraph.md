<!-- Source: https://docs.luduvo.com/reference/UIGraph/ -->

# UIGraph

Class · server and client scripts

UIGraph draws a pannable, zoomable 2D node-graph canvas with curved wire links between `UIGraphPort` children. Pair it with `UIGraphConfig`, `UIGraphPort`, and `UIGraphLink`.

## GraphOffset
Property

```luau
GraphOffset: Vector2
```

GraphOffset is the pan offset of the graph canvas in pixels.

**Default** `Vector2.new(0, 0)`

## GraphZoom
Property

```luau
GraphZoom: number
```

GraphZoom is the zoom scale of the graph canvas.

**Default** `1`

## WireCurvature
Property

```luau
WireCurvature: number
```

WireCurvature controls wire bend amount from 0 (straight) to 1.

**Default** `0.5`

## LinkRequested
PropertyClient onlyRead only

```luau
LinkRequested: ComponentSignal<Entity, Entity>
```

LinkRequested fires on the client with `(fromPort, toPort)` when the player drags a new connection between two ports.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local graph = World.Spawn({ Box = {}, Panel = {}, UIGraph = {} })
graph.Parent = screen
graph:On(Component.UIGraph.LinkRequested, function(from: Entity, to: Entity)
    local wire = World.Spawn({ Box = {}, Panel = {}, UIGraphLink = { LinkFrom = from, LinkTo = to } })
    wire.Parent = graph
end)
```
