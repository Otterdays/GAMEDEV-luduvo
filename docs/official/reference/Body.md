<!-- Source: https://docs.luduvo.com/reference/Body/ -->

# Body

Class · server and client scripts

Body configures how an entity simulates under physics: motion mode, damping, gravity scaling, axis locks, mass, sleep state, and force or impulse methods. Access it through `entity.Body` after adding `Component.Body`.

## Motion
Property

```luau
Motion: BodyMotion
```

Motion sets how the physics solver moves the body: `"Static"` locks it in place, `"Dynamic"` simulates gravity, collisions, and forces, and `"Kinematic"` moves only when scripts write its transform.

**Default** `"Static"`

> **Example**

```luau
-- Server script in a part.
local body = self.Body
if body then
    body.Motion = "Dynamic"
end
```

## Enabled
Property

```luau
Enabled: boolean
```

Enabled turns physics simulation on or off for this body without removing the component.

**Default** `true`

## GravityScale
Property

```luau
GravityScale: number
```

GravityScale multiplies world gravity for this body. `1` is normal gravity, `0` is weightless, and negative values pull upward.

**Default** `1`

## LinearDamping
Property

```luau
LinearDamping: number
```

LinearDamping slows linear motion over time. `0` applies no drag.

**Default** `0.3`

## AngularDamping
Property

```luau
AngularDamping: number
```

AngularDamping slows angular spin over time. `0` applies no drag.

**Default** `0.5`

## LockPositionX
Property

```luau
LockPositionX: boolean
```

LockPositionX prevents the body from moving along the world X axis.

**Default** `false`

## LockPositionY
Property

```luau
LockPositionY: boolean
```

LockPositionY prevents the body from moving along the world Y axis.

**Default** `false`

## LockPositionZ
Property

```luau
LockPositionZ: boolean
```

LockPositionZ prevents the body from moving along the world Z axis.

**Default** `false`

## LockRotationX
Property

```luau
LockRotationX: boolean
```

LockRotationX prevents the body from rotating around the world X axis.

**Default** `false`

## LockRotationY
Property

```luau
LockRotationY: boolean
```

LockRotationY prevents the body from rotating around the world Y axis.

**Default** `false`

## LockRotationZ
Property

```luau
LockRotationZ: boolean
```

LockRotationZ prevents the body from rotating around the world Z axis.

**Default** `false`

## Mass
PropertyRead only

```luau
Mass: number
```

Mass is the total mass of the body's assembly in kilograms, or `nil` while the body is not simulated.

## Sleeping
PropertyRead only

```luau
Sleeping: boolean
```

Sleeping is `true` while the solver has put the body to rest until a force, contact, or transform change wakes it.

## ApplyImpulse
Method

```luau
ApplyImpulse(v: Vector3, at: Vector3?) -> ()
```

ApplyImpulse applies an instantaneous linear impulse `v` in world space, optionally at world point `at`.

> **Example**

```luau
-- Server script in a dynamic part.
local body = self.Body
if body then
    body.Motion = "Dynamic"
    body:ApplyImpulse(Vector3.new(0, 50, 0))
end
```

## ApplyForce
Method

```luau
ApplyForce(v: Vector3, at: Vector3?) -> ()
```

ApplyForce applies a continuous linear force `v` in world space during the next physics step, optionally at world point `at`.

> **Example**

```luau
-- Server script in a dynamic part.
local body = self.Body
if body then
    body:ApplyForce(Vector3.new(0, 100, 0))
end
```

## ApplyTorque
Method

```luau
ApplyTorque(v: Vector3) -> ()
```

ApplyTorque applies a continuous angular torque `v` around world axes during the next physics step.

> **Example**

```luau
-- Server script in a dynamic part.
local body = self.Body
if body then
    body:ApplyTorque(Vector3.new(0, 10, 0))
end
```

## ApplyTorqueImpulse
Method

```luau
ApplyTorqueImpulse(v: Vector3) -> ()
```

ApplyTorqueImpulse applies an instantaneous angular impulse `v` around world axes.

> **Example**

```luau
-- Server script in a dynamic part.
local body = self.Body
if body then
    body:ApplyTorqueImpulse(Vector3.new(0, 5, 0))
end
```
