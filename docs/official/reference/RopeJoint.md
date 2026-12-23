<!-- Source: https://docs.luduvo.com/reference/RopeJoint/ -->

# RopeJoint

Class · server and client scripts

RopeJoint ties two physics bodies together with a maximum distance constraint, with an optional winch motor and break force threshold.

> **Example**

```luau
-- Server script in a ceiling part: hang a lamp on a 6-unit rope.
if self.Body then self.Body.Motion = "Static" end
local lamp = World.Spawn({ Shape = "Box", Body = {} })
lamp.Size = Vector3.new(1, 1, 1)
local pos = self.Position
if pos then
    lamp.Position = pos - Vector3.new(0, 6, 0)
end
lamp.Parent = World
local rope = lamp:Add(Component.RopeJoint)
rope.Length = 6
rope.Target = self
```

## Target
Property

```luau
Target: Entity?
```

Target is the other entity connected by this rope, or nil when disconnected.

**Default** `nil`

## Anchor
Property

```luau
Anchor: Vector3
```

Anchor is where the rope attaches on this entity, in units in its local frame.

**Default** `Vector3.new(0, 0, 0)`

## TargetAnchor
Property

```luau
TargetAnchor: Vector3
```

TargetAnchor is where the rope attaches on [Target](#Target), in units in the target's local frame.

**Default** `Vector3.new(0, 0, 0)`

## Length
Property

```luau
Length: number
```

Length is the maximum distance allowed between [Anchor](#Anchor) and [TargetAnchor](#TargetAnchor), in units. The bodies may move closer. A running motor adjusts Length between [MinLength](#MinLength) and [MaxLength](#MaxLength).

**Default** `5`

## MinLength
Property

```luau
MinLength: number
```

MinLength is the shortest [Length](#Length) the winch motor reels in to.

**Default** `0`

## MaxLength
Property

```luau
MaxLength: number
```

MaxLength is the longest [Length](#Length) the winch motor reels out to.

**Default** `5`

## MotorSpeed
Property

```luau
MotorSpeed: number
```

MotorSpeed is how fast the winch motor changes [Length](#Length), in units per second. Negative reels in, positive reels out, and 0 disables reeling.

**Default** `0`

## MaxMotorForce
Property

```luau
MaxMotorForce: number
```

MaxMotorForce is the maximum force in Newtons applied by the winch motor.

**Default** `10000`

## BreakForce
Property

```luau
BreakForce: number
```

BreakForce is the tension force in Newtons that snaps this rope, or 0 for unbreakable.

**Default** `0`

## Joined
PropertyRead only

```luau
Joined: boolean
```

Joined is true while the solver holds this rope active between two live bodies.

## Tension
PropertyRead only

```luau
Tension: number
```

Tension is the current measured pulling force along the rope, in Newtons.

## CurrentLength
PropertyRead only

```luau
CurrentLength: number
```

CurrentLength is the current distance between the two rope anchor points, in units.

## Broken
PropertyServer onlyRead only

```luau
Broken: ComponentSignal<number, number>
```

Broken fires on the server with `(force, torque)` after this rope breaks and is removed.

> **Example**

```luau
-- Server script.
local crate = World.Spawn({ Shape = "Box", Body = {}, RopeJoint = { BreakForce = 800 } })
crate:On(Component.RopeJoint.Broken, function(force: number, torque: number)
    print("rope broke:", force, torque)
end)
```
