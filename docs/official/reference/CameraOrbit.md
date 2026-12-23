<!-- Source: https://docs.luduvo.com/reference/CameraOrbit/ -->

# CameraOrbit

Class · client scripts

CameraOrbit drives a third-person orbit camera around [Subject](#Subject) with mouse, touch, and stick steering, zoom bounds, wall collision avoidance, and subject proximity fade. Access it through `camera.CameraOrbit` on the client.

> **Example**

```luau
-- Client script.
local cam = World.Viewport.Camera
local orbit = cam and cam.CameraOrbit
if orbit then
    orbit.Distance = 12
    orbit.MinDistance = 4
    orbit.MaxDistance = 24
end
```

## Subject
PropertyClient only

```luau
Subject: Entity?
```

Subject is the entity the orbit camera follows, or nil when unbound.

## Yaw
PropertyClient only

```luau
Yaw: number
```

Yaw is the horizontal orbit angle around [Subject](#Subject), in radians.

## Pitch
PropertyClient only

```luau
Pitch: number
```

Pitch is the vertical orbit angle around [Subject](#Subject), in radians.

## Distance
PropertyClient only

```luau
Distance: number
```

Distance is the target distance from [Subject](#Subject), in world units.

## SideOffset
PropertyClient only

```luau
SideOffset: number
```

SideOffset shifts the camera laterally from [Subject](#Subject), in world units.

## Sensitivity
PropertyClient only

```luau
Sensitivity: number
```

Sensitivity scales mouse look delta applied to [Yaw](#Yaw) and [Pitch](#Pitch).

## SmoothDistance
PropertyClient onlyRead only

```luau
SmoothDistance: number
```

SmoothDistance is the smoothed distance applied on the current frame.

## SmoothSideOffset
PropertyClient onlyRead only

```luau
SmoothSideOffset: number
```

SmoothSideOffset is the smoothed lateral offset applied on the current frame.

## Fade
PropertyClient onlyRead only

```luau
Fade: number
```

Fade is the proximity fade fraction applied to [Subject](#Subject) on the current frame, from 0 (opaque) to 1 (hidden).

## Clearance
PropertyClient onlyRead only

```luau
Clearance: number
```

Clearance is the distance left by a wall obstructing the camera, or 0 while nothing blocks the sightline.

## PitchLimit
PropertyClient only

```luau
PitchLimit: number
```

PitchLimit is the steepest pitch allowed in radians either way; 0 permits nearly 90 degrees.

## PitchEase
PropertyClient only

```luau
PitchEase: number
```

PitchEase is the margin in radians before [PitchLimit](#PitchLimit) where stick turns ease to a stop.

## FollowTime
PropertyClient only

```luau
FollowTime: number
```

FollowTime is the time constant in seconds for the focal height to trail [Subject](#Subject); 0 tracks rigidly.

## FollowLimit
PropertyClient only

```luau
FollowLimit: number
```

FollowLimit caps how far vertically the focal height can trail [Subject](#Subject); 0 sets no cap.

## FollowLift
PropertyClient onlyRead only

```luau
FollowLift: number
```

FollowLift is the vertical distance the focal trails [Subject](#Subject) by on the current frame.

## FollowSpeed
PropertyClient onlyRead only

```luau
FollowSpeed: number
```

FollowSpeed is the current vertical velocity of the trailing focal point.

## CollisionEase
PropertyClient only

```luau
CollisionEase: number
```

CollisionEase is the distance over which a wall behind the camera eases it inward; 0 snaps immediately.

## PitchPull
PropertyClient only

```luau
PitchPull: number
```

PitchPull is the fraction of [Distance](#Distance) pulled inward near the upper pitch limit; 0 disables pull-in.

## TouchScale
PropertyClient only

```luau
TouchScale: number
```

TouchScale multiplies touch drag look relative to mouse look; 0 uses the same scale as mouse look.

## CollisionRadius
PropertyClient only

```luau
CollisionRadius: number
```

CollisionRadius is the sphere radius kept clear of walls when testing camera obstruction; 0 uses a thin ray.

## ZoomSpeed
PropertyClient only

```luau
ZoomSpeed: number
```

ZoomSpeed is the natural logarithm of distance growth per second during zoom motion; negative values zoom inward.

## Punch
PropertyClient only

```luau
Punch: Vector3
```

Punch adds pitch, yaw, and roll angles in radians to the view after orbit positioning.

## PunchOffset
PropertyClient only

```luau
PunchOffset: Vector3
```

PunchOffset shifts the camera in its own frame after orbit positioning: X right, Y up, Z back.

## FadeStart
PropertyClient only

```luau
FadeStart: number
```

FadeStart is the camera distance where [Subject](#Subject) starts fading out.

## FadeEnd
PropertyClient only

```luau
FadeEnd: number
```

FadeEnd is the camera distance where [Subject](#Subject) finishes fading out.

## MinDistance
PropertyClient only

```luau
MinDistance: number
```

MinDistance is the closest distance the orbit camera zooms in to.

## MaxDistance
PropertyClient only

```luau
MaxDistance: number
```

MaxDistance is the farthest distance the orbit camera zooms out to.

## SnapDistance
PropertyClient only

```luau
SnapDistance: number
```

SnapDistance is the distance below which zoom snaps directly to [MinDistance](#MinDistance); 0 disables snapping.

## ZoomStep
PropertyClient only

```luau
ZoomStep: number
```

ZoomStep is the fraction of distance stepped per mouse wheel tick.

## SmoothRate
PropertyClient only

```luau
SmoothRate: number
```

SmoothRate is the exponential smoothing rate per second; 0 snaps without smoothing.

## EyeHeight
PropertyClient only

```luau
EyeHeight: number
```

EyeHeight is the vertical focal offset above [Subject](#Subject), in world units.

## SpinSpeed
PropertyClient only

```luau
SpinSpeed: number
```

SpinSpeed is the angular speed in radians per second turned by camera spin keys.

## CollisionSkin
PropertyClient only

```luau
CollisionSkin: number
```

CollisionSkin is the standoff margin kept off a wall hit by the camera obstruction check.

## Active
PropertyClient only

```luau
Active: boolean
```

Active drives camera `Position` and `Rotation` from the orbit rig when true; false leaves transform control to scripts.

## FadeEnabled
PropertyClient only

```luau
FadeEnabled: boolean
```

FadeEnabled fades [Subject](#Subject) when the camera moves closer than [FadeStart](#FadeStart).
