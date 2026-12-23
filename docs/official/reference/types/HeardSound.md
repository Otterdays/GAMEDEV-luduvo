<!-- Source: https://docs.luduvo.com/reference/types/HeardSound/ -->

# HeardSound

Type

HeardSound describes one acoustic stimulus returned by [`Hearing:Sounds`](../../Hearing/#Sounds) on the server.

## Position
Field

```luau
Position: Vector3
```

Position is the world-space position where the sound was emitted.

## Tag
Field

```luau
Tag: string?
```

Tag is the optional string tag passed to [`Physics.EmitSound`](../../Physics/#EmitSound), or nil when none was set.

## Source
Field

```luau
Source: Entity?
```

Source is the optional entity passed as the emitter of the sound, or nil when none was set or the entity was destroyed.

## Time
Field

```luau
Time: number
```

Time is the server simulation time, in seconds, when the sound was heard.
