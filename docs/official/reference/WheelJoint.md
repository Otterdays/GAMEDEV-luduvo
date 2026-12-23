<!-- Source: https://docs.luduvo.com/reference/WheelJoint/ -->

# WheelJoint

Class · server and client scripts

WheelJoint attaches a spinning wheel body to a chassis body with spring-damper suspension travel, a drive motor, optional steering, and break thresholds. The wheel does not collide with its [Target](#Target) chassis.

> **Example**

```luau
-- Server script in a car body part: attach one driven wheel.
local wheel = World.Spawn({ Shape = "Cylinder", Body = {} })
wheel.Size = Vector3.new(2.4, 1, 2.4)
local pos = self.Position
if pos then
    wheel.Position = pos + Vector3.new(-3.5, -1, 4)
end
wheel.Rotation = Rotation.fromEuler(Vector3.new(0, 0, 90))
wheel.Parent = World
local joint = wheel:Add(Component.WheelJoint)
joint.Target = self
joint.MaxMotorTorque = 2000
joint.MotorSpeed = 570
```

## Target
Property

```luau
Target: Entity?
```

Target is the chassis entity this wheel hangs from, or nil when disconnected.

**Default** `nil`

## Axis
Property

```luau
Axis: Vector3
```

Axis is the spin axis direction in the wheel's local frame.

**Default** `Vector3.new(0, 1, 0)`

## TargetAnchor
Property

```luau
TargetAnchor: Vector3
```

TargetAnchor is the suspension rest point on [Target](#Target), in the chassis's local frame.

**Default** `Vector3.new(0, 0, 0)`

## Travel
Property

```luau
Travel: number
```

Travel is the total suspension stroke distance, in units.

## SpringFrequency
Property

```luau
SpringFrequency: number
```

SpringFrequency is the suspension stiffness in oscillations per second, independent of mass. At 0 the wheel slides freely across [Travel](#Travel).

**Default** `8`

## SpringDamping
Property

```luau
SpringDamping: number
```

SpringDamping is the suspension damping ratio. At 1 the wheel settles without bouncing; at 0 it oscillates freely.

**Default** `0.7`

## MotorSpeed
Property

```luau
MotorSpeed: number
```

MotorSpeed is the target wheel spin speed in degrees per second, driven with up to [MaxMotorTorque](#MaxMotorTorque). Limited to 43,200 degrees per second.

**Default** `0`

## MaxMotorTorque
Property

```luau
MaxMotorTorque: number
```

MaxMotorTorque is the maximum drive or brake torque in Newton-meters. At 0 the wheel rolls freely.

**Default** `0`

## Steers
Property

```luau
Steers: boolean
```

Steers enables steering rotation around the chassis up axis toward [SteerAngle](#SteerAngle).

**Default** `false`

## SteerAngle
Property

```luau
SteerAngle: number
```

SteerAngle is the target steering angle in degrees, clamped by [SteerLimit](#SteerLimit), when [Steers](#Steers) is true.

**Default** `0`

## SteerLimit
Property

```luau
SteerLimit: number
```

SteerLimit is the maximum steering angle in degrees in either direction when [Steers](#Steers) is true.

**Default** `0`

## MaxSteerTorque
Property

```luau
MaxSteerTorque: number
```

MaxSteerTorque is the maximum torque in Newton-meters applied by the steering spring, or 0 for unlimited.

**Default** `0`

## BreakForce
Property

```luau
BreakForce: number
```

BreakForce is the reaction force in Newtons that breaks this wheel joint, or 0 for unbreakable.

**Default** `0`

## BreakTorque
Property

```luau
BreakTorque: number
```

BreakTorque is the reaction torque in Newton-meters that breaks this wheel joint, or 0 for unbreakable.

**Default** `0`

## Joined
PropertyRead only

```luau
Joined: boolean
```

Joined is true while the solver holds this wheel joint active.

## Speed
PropertyRead only

```luau
Speed: number
```

Speed is the current measured wheel spin rate in degrees per second.

## Compression
PropertyRead only

```luau
Compression: number
```

Compression is the current normalized suspension compression.

## Broken
PropertyServer onlyRead only

```luau
Broken: ComponentSignal<number, number>
```

Broken fires on the server with `(force, torque)` after this wheel joint breaks and is removed.

> **Example**

```luau
-- Server script.
local wheel = World.Spawn({ Shape = "Cylinder", Body = {}, WheelJoint = { BreakForce = 4000 } })
wheel:On(Component.WheelJoint.Broken, function(force: number, torque: number)
    print("wheel broke:", force, torque)
end)
```
