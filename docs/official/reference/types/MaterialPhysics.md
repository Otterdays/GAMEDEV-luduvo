<!-- Source: https://docs.luduvo.com/reference/types/MaterialPhysics/ -->

# MaterialPhysics

Type

MaterialPhysics configures density, friction, and bounce.

## Density
Field

```luau
Density: number?
```

Density is mass per unit volume, greater than 0 (default 1). On an anchored `"Water"` part, `Density` sets buoyancy.

## Friction
Field

```luau
Friction: number?
```

Friction is sliding resistance, at least 0 (default 0.5).

## Restitution
Field

```luau
Restitution: number?
```

Restitution is bounciness, at least 0 (default 0).
