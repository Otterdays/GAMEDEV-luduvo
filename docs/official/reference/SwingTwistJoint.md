<!-- Source: https://docs.luduvo.com/reference/SwingTwistJoint/ -->

# SwingTwistJoint

Class · server and client scripts

SwingTwistJoint joins two physics bodies at a ball pivot with a cone swing limit, axial twist limits, joint friction, and break thresholds.

> **Example**

```luau
-- Server script in a part: hang a lantern that swings up to 30 degrees.
if self.Body then self.Body.Motion = "Static" end
local lantern = World.Spawn({ Shape = "Box", Body = {} })
lantern.Size = Vector3.new(1, 2, 1)
local pos = self.Position
if pos then
    lantern.Position = pos - Vector3.new(0, 3, 0)
end
lantern.Parent = self
local joint = lantern:Add(Component.SwingTwistJoint)
joint.Anchor = Vector3.new(0, -2, 0)
joint.TwistAxis = Vector3.new(0, -1, 0)
joint.SwingLimit = 30
joint.Target = self
```

## Target
Property

```luau
Target: Entity?
```

Target is the other entity connected by this joint, or nil when disconnected.

**Default** `nil`

## Anchor
Property

```luau
Anchor: Vector3
```

Anchor is the pivot position, in units, in the target entity's local frame.

**Default** `Vector3.new(0, 0, 0)`

## TwistAxis
Property

```luau
TwistAxis: Vector3
```

TwistAxis is the axis that [MinTwist](#MinTwist) and [MaxTwist](#MaxTwist) limit rotation around. A zero vector defaults to `(0, 1, 0)`.

**Default** `Vector3.new(0, 0, 0)`

## SwingLimit
Property

```luau
SwingLimit: number
```

SwingLimit is the cone half-angle, in degrees, that the joint may swing away from [TwistAxis](#TwistAxis).

**Default** `90`

## MinTwist
Property

```luau
MinTwist: number
```

MinTwist is the lower axial twist limit in degrees around [TwistAxis](#TwistAxis).

**Default** `-45`

## MaxTwist
Property

```luau
MaxTwist: number
```

MaxTwist is the upper axial twist limit in degrees around [TwistAxis](#TwistAxis).

**Default** `45`

## FrictionTorque
Property

```luau
FrictionTorque: number
```

FrictionTorque is the torque in Newton-meters resisting motion inside the joint. At 0, the joint turns freely.

**Default** `0`

## BreakForce
Property

```luau
BreakForce: number
```

BreakForce is the reaction force in Newtons that breaks this joint, or 0 for unbreakable.

**Default** `0`

## BreakTorque
Property

```luau
BreakTorque: number
```

BreakTorque is the reaction torque in Newton-meters that breaks this joint, or 0 for unbreakable.

**Default** `0`

## Joined
PropertyRead only

```luau
Joined: boolean
```

Joined is true while the solver holds this joint active between two live bodies.

## Broken
PropertyServer onlyRead only

```luau
Broken: ComponentSignal<number, number>
```

Broken fires on the server with `(force, torque)` after this joint breaks and is removed.

> **Example**

```luau
-- Server script.
local link = World.Spawn({ Shape = "Box", Body = {}, SwingTwistJoint = { BreakForce = 900 } })
link:On(Component.SwingTwistJoint.Broken, function(force: number, torque: number)
    print("joint broke:", force, torque)
end)
```
