<!-- Source: https://docs.luduvo.com/reference/HingeJoint/ -->

# HingeJoint

Class · server and client scripts

HingeJoint links two physics bodies around one pivot axis, with optional angle limits, a rotational motor, and break thresholds. The constraint forms between bodies in different assemblies when [Target](#Target) is set on the server.

> **Example**

```luau
-- Server script in a door frame part: hang a door on its left edge.
if self.Body then self.Body.Motion = "Static" end
local door = World.Spawn({ Shape = "Box", Body = {} })
door.Size = Vector3.new(4, 7, 0.2)
local pos = self.Position
if pos then
    door.Position = pos + Vector3.new(2, 0, 0)
end
door.Parent = World
local hinge = door:Add(Component.HingeJoint)
hinge.Anchor = Vector3.new(-2, 0, 0)
hinge.Axis = Vector3.new(0, 1, 0)
hinge.LimitsEnabled = true
hinge.MinAngle = -90
hinge.MaxAngle = 90
hinge.Target = self
```

## Target
Property

```luau
Target: Entity?
```

Target is the other entity connected by this hinge, or nil when disconnected.

**Default** `nil`

## Anchor
Property

```luau
Anchor: Vector3
```

Anchor is the hinge pivot position, in units, in this entity's local frame.

**Default** `Vector3.new(0, 0, 0)`

## Axis
Property

```luau
Axis: Vector3
```

Axis is the direction the hinge turns around, in this entity's local frame.

**Default** `Vector3.new(1, 0, 0)`

## MotorSpeed
Property

```luau
MotorSpeed: number
```

MotorSpeed is the target angular velocity of the hinge motor, in degrees per second. Positive values turn counterclockwise around [Axis](#Axis).

**Default** `0`

## MaxMotorTorque
Property

```luau
MaxMotorTorque: number
```

MaxMotorTorque is the maximum torque, in Newton-meters, that the hinge motor applies to reach [MotorSpeed](#MotorSpeed). At 0 the motor is off.

**Default** `0`

## LimitsEnabled
Property

```luau
LimitsEnabled: boolean
```

LimitsEnabled clamps rotation between [MinAngle](#MinAngle) and [MaxAngle](#MaxAngle). When both limits are 0, the hinge is locked.

**Default** `false`

## MinAngle
Property

```luau
MinAngle: number
```

MinAngle is the lower rotation limit in degrees when [LimitsEnabled](#LimitsEnabled) is true.

**Default** `0`

## MaxAngle
Property

```luau
MaxAngle: number
```

MaxAngle is the upper rotation limit in degrees when [LimitsEnabled](#LimitsEnabled) is true.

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

Joined is true while the solver holds this hinge active between two live bodies.

## Angle
PropertyRead only

```luau
Angle: number
```

Angle is the current measured hinge rotation in degrees relative to the rest pose.

## Speed
PropertyRead only

```luau
Speed: number
```

Speed is the current measured hinge angular velocity in degrees per second.

## Broken
PropertyServer onlyRead only

```luau
Broken: ComponentSignal<number, number>
```

Broken fires on the server with `(force, torque)` after this hinge breaks and is removed.

> **Example**

```luau
-- Server script.
local door = World.Spawn({ Shape = "Box", Body = {}, HingeJoint = { BreakForce = 1000 } })
door:On(Component.HingeJoint.Broken, function(force: number, torque: number)
    print("hinge broke:", force, torque)
end)
```
