<!-- Source: https://docs.luduvo.com/reference/NumberRange/ -->

# NumberRange

Global · `NumberRange` · server and client scripts

NumberRange creates a range of numbers, such as a particle lifetime, where each particle picks its own value between the ends. To read the ends, see [`NumberRange`](../types/NumberRange/).

## new
Function

```luau
new(min: number, max: number?) -> NumberRange
```

`NumberRange.new` creates a range from `min` to `max`, or of the one number `min` when `max` is left out.

> **Example**

```luau
-- Server script in a part: each spark lives between 0.5 and 1.5 seconds.
World.Spawn({
    ParticleEmitter = { Lifetime = NumberRange.new(0.5, 1.5) },
    ParticleSpawnRate = {},
    Parent = self,
})
```
