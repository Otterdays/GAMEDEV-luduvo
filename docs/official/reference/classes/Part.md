<!-- Source: https://docs.luduvo.com/reference/classes/Part/ -->

# Part

Object · 3D

A physical 3D primitive block, sphere, cylinder, cone, or wedge.

## Components

A new Part starts with these components.

| Component | About |
| --- | --- |
| [Position](../../Entity/#Position) | World position in units |
| [Rotation](../../Entity/#Rotation) | Orientation quaternion, edited as YXZ Euler degrees |
| [Size](../../Entity/#Size) | Entity dimensions in units |
| [Shape](../../Entity/#Shape) | Entity shape identity as a value |
| [Mesh](../../Entity/#Mesh) |  |
| [RenderDisabled](../../Entity/#RenderDisabled) | No render slot; physics, replication, and raycasts untouched |
| [Color](../../Entity/#Color) |  |
| [Transparency](../../Entity/#Transparency) |  |
| [PbrMaterial](../../Entity/#PbrMaterial) | Per-mesh PBR texture overrides; a zero slot means no override |
| [UvTransform](../../Entity/#UvTransform) | Moves, repeats and turns the textures an entity samples through its mesh UVs, and the image of a Decal. Triplanar and stud materials ignore it |
| [ShadowOff](../../Entity/#ShadowOff) | No shadow from this entity; the shadow passes skip it |
| [Body](../../Body/) |  |
| `PhysicalSurfaceOverride` |  |
| [AeroSurface](../../Entity/#AeroSurface) | Lift and drag from the air flowing past the entity; the chord runs along -Z, the lift side is +Y |
| [Collider](../../Collider/) |  |
| [Velocity](../../Entity/#Velocity) | Linear velocity in units/s |
| [LocalSpin](../../Entity/#LocalSpin) | Parent-relative angular velocity in deg/s in the offset parent's frame |
| [CollisionGroup](../../Entity/#CollisionGroup) | Membership in a named collision group; absent means group 0 |
| [Climbable](../../Entity/#Climbable) | Characters that walk into this entity climb it, as they climb a truss |
| [Weld](../../Weld/) |  |
| [WeldBreak](../../Entity/#WeldBreak) | Reaction force or torque that breaks the weld on this entity; the weld system removes the Weld component past either |
| [HingeJoint](../../HingeJoint/) |  |
| [WheelJoint](../../WheelJoint/) |  |
| [RopeJoint](../../RopeJoint/) |  |
| [SwingTwistJoint](../../SwingTwistJoint/) |  |
| [Tire](../../Entity/#Tire) | Makes this entity a wheel whose grip peaks at a small slip and falls as it spins, locks or slides; it rolls about its WheelJoint axle or local Y axis |
| [Suspension](../../Entity/#Suspension) | Makes this entity a wheel of its target entity: a ray from the Suspension Hardpoint finds the ground, and a spring and damper push the target up there |
| [Attachment](../../Attachment/) |  |
| [Timer](../../Timer/) |  |
| [TimerAutostart](../../Entity/#TimerAutostart) | The timer starts when the entity enters the world |
| [TimerOneShot](../../Entity/#TimerOneShot) | The timer stops after reaching the end; without the component it restarts |
| [TimerPaused](../../Entity/#TimerPaused) | The timer does not count down while it is paused |
