<!-- Source: https://docs.luduvo.com/reference/Vision/ -->

# Vision

Class · server and client scripts

Vision detects entities with [`VisionTarget`](../VisionTarget/) inside a local forward cone centered on the viewer's `-Z` axis, with line-of-sight ray checks on the server.

Configure the cone with [Range](#Range), [FieldOfView](#FieldOfView), and [EyeOffset](#EyeOffset), query visible entities with [Targets](#Targets) or [CanSee](#CanSee), and react to transitions with [TargetEntered](#TargetEntered) and [TargetLost](#TargetLost).

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Vision = { Range = 40, FieldOfView = 110 },
})
guard:On(Component.Vision.TargetEntered, function(target: Entity)
    print("spotted", target.Name)
end)
```

## Enabled
Property

```luau
Enabled: boolean
```

Enabled controls whether this viewer runs vision checks. When false, [Targets](#Targets) returns an empty list and tracked targets fire [TargetLost](#TargetLost).

**Default** `true`

## Range
Property

```luau
Range: number
```

Range is the maximum detection distance in units. Must be zero or greater.

**Default** `600`

## FieldOfView
Property

```luau
FieldOfView: number
```

FieldOfView is the full horizontal and vertical cone angle in degrees, from 0 to 360. A value of 360 detects targets in every direction around the eye point.

**Default** `180`

## EyeOffset
Property

```luau
EyeOffset: Vector3
```

EyeOffset is the local-space offset of the sight origin from the viewer entity's position, in units.

**Default** `Vector3.new(0, 1.5, 0)`

## Groups
Property

```luau
Groups: { string }?
```

Groups is an optional list of collision group names to detect. When nil, targets in any collision group are eligible.

**Default** `nil`

## SightGroup
Property

```luau
SightGroup: string?
```

SightGroup is an optional collision group name used when casting line-of-sight occlusion rays. When nil, rays use the default sight collision rule.

**Default** `nil`

## Targets
MethodServer only

```luau
Targets() -> { Entity }
```

Targets returns an array of every [`VisionTarget`](../VisionTarget/) entity currently visible to this viewer on the server.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Vision = { Range = 30, FieldOfView = 90 },
})
local vision = guard.Vision
if vision then
    print(#vision:Targets())
end
```

## CanSee
MethodServer only

```luau
CanSee(target: Entity) -> boolean
```

CanSee returns true when `target` is currently visible inside this viewer's cone on the server.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Vision = { Range = 30 },
})
local playerTarget = World.Spawn({
    Position = Vector3.new(0, 2, -10),
    Shape = "Box",
    VisionTarget = {},
})
local vision = guard.Vision
if vision then
    print(vision:CanSee(playerTarget))
end
```

## TargetEntered
PropertyServer onlyRead only

```luau
TargetEntered: ComponentSignal<Entity>
```

TargetEntered fires on the server with the target entity when it enters this viewer's line of sight.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Vision = { Range = 25 },
})
guard:On(Component.Vision.TargetEntered, function(target: Entity)
    print("entered:", target.Name)
end)
```

## TargetLost
PropertyServer onlyRead only

```luau
TargetLost: ComponentSignal<Entity>
```

TargetLost fires on the server with the target entity when a previously visible target leaves the cone, becomes occluded, loses `VisionTarget`, or is destroyed.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Vision = { Range = 25 },
})
guard:On(Component.Vision.TargetLost, function(target: Entity)
    print("lost:", target.Name)
end)
```
