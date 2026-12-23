<!-- Source: https://docs.luduvo.com/reference/classes/SpotLight/ -->

# SpotLight

Object · Lighting

A light source that projects illumination in a focused cone along its direction.

## Components

A new SpotLight starts with these components.

| Component | About |
| --- | --- |
| [Position](../../Entity/#Position) | World position in units |
| [Rotation](../../Entity/#Rotation) | Orientation quaternion, edited as YXZ Euler degrees |
| [Light](../../Entity/#Light) | Local point light. A SpotCone on the entity makes it a spot light |
| [SpotCone](../../Entity/#SpotCone) | Cone half-angles in radians. Presence makes the Light a spot light |
| [LightShadowOff](../../Entity/#LightShadowOff) | The light casts no shadow. Absence means it casts |
