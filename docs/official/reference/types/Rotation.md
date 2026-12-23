<!-- Source: https://docs.luduvo.com/reference/types/Rotation/ -->

# Rotation

Type

Rotation is an immutable unit-quaternion 3D orientation created with the [`Rotation`](../../Rotation/) constructors (`Rotation.fromEuler`, `Rotation.fromAxisAngle`, `Rotation.lookAt`) and `Rotation.Identity`.

## Forward
Field

```luau
Forward: Vector3
```

Forward is the unit local `-Z` direction vector after applying this rotation.

## Up
Field

```luau
Up: Vector3
```

Up is the unit local `+Y` direction vector after applying this rotation.

## Right
Field

```luau
Right: Vector3
```

Right is the unit local `+X` direction vector after applying this rotation.

## Apply
Method

```luau
Apply(v: Vector3) -> Vector3
```

Apply rotates 3D vector `v` by this orientation and returns the rotated vector.

> **Example**

```luau
-- Server script.
local r = Rotation.fromAxisAngle(Vector3.YAxis, 90)
print(r:Apply(Vector3.new(0, 0, -1)))
```

## Lerp
Method

```luau
Lerp(goal: Rotation, alpha: number) -> Rotation
```

Lerp spherically interpolates from this rotation to `goal` by `alpha` and returns the blended orientation.

> **Example**

```luau
-- Server script.
local half = Rotation.Identity:Lerp(Rotation.fromAxisAngle(Vector3.YAxis, 90), 0.5)
print(half:ToEuler())
```

## Inverse
Method

```luau
Inverse() -> Rotation
```

Inverse returns the opposite rotation whose composition with this rotation is `Rotation.Identity`.

> **Example**

```luau
-- Server script.
local r = Rotation.fromAxisAngle(Vector3.YAxis, 45)
print(r:AngleTo(r:Inverse()))
```

## ToEuler
Method

```luau
ToEuler() -> Vector3
```

ToEuler returns YXZ Euler angles in degrees as a `Vector3`.

> **Example**

```luau
-- Server script.
local r = Rotation.fromEuler(Vector3.new(10, 45, 0))
print(r:ToEuler())
```

## ToAxisAngle
Method

```luau
ToAxisAngle() -> (Vector3, number)
```

ToAxisAngle returns `(axis, degrees)` for this rotation.

> **Example**

```luau
-- Server script.
local axis, deg = Rotation.fromAxisAngle(Vector3.YAxis, 90):ToAxisAngle()
print(axis, math.round(deg))
```

## AngleTo
Method

```luau
AngleTo(other: Rotation) -> number
```

AngleTo returns the shortest angular separation in degrees between this rotation and `other`.

> **Example**

```luau
-- Server script.
local a = Rotation.Identity
local b = Rotation.fromAxisAngle(Vector3.YAxis, 60)
print(math.round(a:AngleTo(b)))
```

## __mul
Function

```luau
__mul(self, other: Rotation) -> Rotation
```

__mul composes two rotations so `(a * b):Apply(v)` equals `a:Apply(b:Apply(v))`.

> **Example**

```luau
-- Server script.
local yaw = Rotation.fromAxisAngle(Vector3.YAxis, 90)
local pitch = Rotation.fromAxisAngle(Vector3.XAxis, 15)
local combined = yaw * pitch
print(combined.Forward)
```
