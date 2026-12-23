<!-- Source: https://docs.luduvo.com/reference/ParticleEmitter/ -->

# ParticleEmitter

Class · server and client scripts

ParticleEmitter simulates and renders a pool of particles on its own entity (without `Position`), parented either to a part or under a [`ParticleEffect`](../ParticleEffect/). Combine it with spawn, shape, velocity, and renderer components described in [particle effects](../pages/particles/).

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({
    ParticleEmitter = { Capacity = 128, Space = "World" },
    ParticleSpawnOnce = { Count = NumberRange.new(16) },
})
if emitter.ParticleEmitter then
    emitter.ParticleEmitter:Emit(16)
end
```

## Capacity
Property

```luau
Capacity: number
```

Capacity is the maximum number of particles alive at once, from 1 to 16384. Any spawn beyond Capacity is dropped.

**Default** `256`

## Space
Property

```luau
Space: "World" | "Local"
```

Space is `"World"` to leave emitted particles in world space as the emitter moves, or `"Local"` to move live particles with the emitter.

**Default** `"World"`

## Lifetime
Property

```luau
Lifetime: NumberRange
```

Lifetime is the [`NumberRange`](../types/NumberRange/) of seconds each particle lives before expiring, from 0.01 to 60.

**Default** `NumberRange.new(1, 2)`

## Size
Property

```luau
Size: NumberRange
```

Size is the [`NumberRange`](../types/NumberRange/) of starting particle sizes in units, from 0.001 to 50.

**Default** `NumberRange.new(0.1, 0.2)`

## Color
Property

```luau
Color: Vector3
```

Color is the linear RGB tint applied to emitted particles as a `Vector3`; channel values above 1 glow up to 64.

**Default** `Vector3.new(1, 1, 1)`

## Play
Method

```luau
Play() -> ()
```

Play starts continuous emission on this emitter.

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({ ParticleEmitter = {} })
if emitter.ParticleEmitter then
    emitter.ParticleEmitter:Play()
end
```

## Stop
Method

```luau
Stop(mode: ("Finish" | "Clear")?) -> ()
```

Stop halts emission on this emitter. Pass `"Finish"` (the default) to let live particles expire, or `"Clear"` to erase them immediately.

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({ ParticleEmitter = {} })
if emitter.ParticleEmitter then
    emitter.ParticleEmitter:Play()
    emitter.ParticleEmitter:Stop("Finish")
end
```

## Emit
Method

```luau
Emit(count: number) -> ()
```

Emit spawns a burst of `count` particles immediately, clamped by remaining [Capacity](#Capacity).

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({ ParticleEmitter = { Capacity = 64 } })
if emitter.ParticleEmitter then
    emitter.ParticleEmitter:Emit(12)
end
```

## Clear
Method

```luau
Clear() -> ()
```

Clear removes every live particle from this emitter immediately.

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({ ParticleEmitter = {} })
if emitter.ParticleEmitter then
    emitter.ParticleEmitter:Emit(8)
    emitter.ParticleEmitter:Clear()
end
```
