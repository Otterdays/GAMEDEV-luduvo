<!-- Source: https://docs.luduvo.com/reference/classes/Character/ -->

# Character

Object · Gameplay

A rigged, physically simulated avatar with humanoid locomotion, health, and animations.

## Components

A new Character starts with these components.

| Component | About |
| --- | --- |
| [Position](../../Entity/#Position) | World position in units |
| [Rotation](../../Entity/#Rotation) | Orientation quaternion, edited as YXZ Euler degrees |
| [Size](../../Entity/#Size) | Entity dimensions in units |
| [Character](../../Character/) |  |
| [CharacterPhysics](../../Entity/#CharacterPhysics) | Opt-in dynamic torso body; Health and Locomotion alone are inert data |
| [CharacterRig](../../Entity/#CharacterRig) | Kinematic limb bodies for the rig limb children, ridden on the torso and pose |
| [CharacterAnimation](../../Entity/#CharacterAnimation) | Attaches an Animator once the six body parts exist |
| [Locomotion](../../Entity/#Locomotion) |  |
| [Collider](../../Collider/) |  |
| [Velocity](../../Entity/#Velocity) | Linear velocity in units/s |
| [CollisionGroup](../../Entity/#CollisionGroup) | Membership in a named collision group; absent means group 0 |
| [AutoLocomotion](../../Entity/#AutoLocomotion) | Automatic walk/idle/jump clip selection from velocity and state |
| [AutoRotate](../../Entity/#AutoRotate) | The character turns to the move direction |
| [AirControl](../../Entity/#AirControl) | Air strafing: keeps speed while coasting and accelerates when turning into a strafe |
| [MultiJump](../../Entity/#MultiJump) | Air jump count and power scaling |
| `CharacterTuningOverride` |  |
| [RootMotion](../../Entity/#RootMotion) | Applies root bone animation translation to character movement, modeling Unity Animator.applyRootMotion |
| [CharacterGravity](../../Entity/#CharacterGravity) | The character falls along its own Gravity Vector and stands up along its own Up Direction |
| [CharacterSurfaceAlign](../../Entity/#CharacterSurfaceAlign) | While the character stands on ground, its Up Direction turns to the floor under its feet, so it walks up walls and around planets |
| [CharacterAppearance](../../CharacterAppearance/) |  |
| `BodyPart` |  |
