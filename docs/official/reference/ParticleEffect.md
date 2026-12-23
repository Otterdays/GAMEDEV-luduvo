<!-- Source: https://docs.luduvo.com/reference/ParticleEffect/ -->

# ParticleEffect

Class · server and client scripts

ParticleEffect groups child [`ParticleEmitter`](../ParticleEmitter/) entities under one random seed, playback clock, and cull distance. Create it on its own entity without `Position` and parent it to a part. See [particle effects](../pages/particles/) for the full component catalog.

> **Example**

```luau
-- Server script.
local anchor = World.Spawn({ Position = Vector3.new(0, 2, 0), Shape = "Box" })
local fx = World.Spawn({ ParticleEffect = { TimeScale = 1, CullDistance = 200 } })
fx.Parent = anchor
if fx.ParticleEffect then
    fx.ParticleEffect:Play()
end
```

## Seed
Property

```luau
Seed: number
```

Seed selects the random stream drawn from by every emitter under this effect. The same non-zero seed replays the same sequence. Valid range is 0 to 4294967295.

**Default** `1`

## TimeScale
Property

```luau
TimeScale: number
```

TimeScale scales the simulation speed of every emitter under this effect, from 0 (paused) to 4.

**Default** `1`

## CullDistance
Property

```luau
CullDistance: number
```

CullDistance is the distance from the camera, in units, past which this effect stops drawing. Valid range is 1 to 2000.

**Default** `300`

## Play
Method

```luau
Play() -> ()
```

Play starts playing every [`ParticleEmitter`](../ParticleEmitter/) under this effect.

> **Example**

```luau
-- Server script.
local fx = World.Spawn({ ParticleEffect = {} })
if fx.ParticleEffect then
    fx.ParticleEffect:Play()
end
```

## Stop
Method

```luau
Stop(mode: ("Finish" | "Clear")?) -> ()
```

Stop stops every emitter under this effect. Pass `"Finish"` (the default) to let live particles expire naturally, or `"Clear"` to remove live particles immediately.

> **Example**

```luau
-- Server script.
local fx = World.Spawn({ ParticleEffect = {} })
if fx.ParticleEffect then
    fx.ParticleEffect:Play()
    fx.ParticleEffect:Stop("Clear")
end
```
