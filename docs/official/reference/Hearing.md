<!-- Source: https://docs.luduvo.com/reference/Hearing/ -->

# Hearing

Class · server and client scripts

Hearing lets a server entity receive acoustic stimuli emitted with [`Physics.EmitSound`](../Physics/#EmitSound) whenever the source lies within `radius * Sensitivity`.

Poll the current frame's events with [Sounds](#Sounds), or connect to [Heard](#Heard) (`Component.Hearing.Heard`) to react immediately when a sound arrives.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Hearing = { Sensitivity = 1.5 },
})
guard:On(Component.Hearing.Heard, function(pos: Vector3, tag: string?, source: Entity?)
    print("heard", tag, pos, source)
end)
```

## Enabled
Property

```luau
Enabled: boolean
```

Enabled controls whether this listener receives emitted sounds.

**Default** `true`

## Sensitivity
Property

```luau
Sensitivity: number
```

Sensitivity multiplies the detection radius of every emitted sound. A value of 0 hears nothing. Must be zero or greater.

**Default** `1`

## Groups
Property

```luau
Groups: { string }?
```

Groups is an optional list of collision group names whose sound sources this listener hears. When nil, sounds from every collision group are heard.

**Default** `nil`

## Sounds
MethodServer only

```luau
Sounds() -> { HeardSound }
```

Sounds returns an array of [`HeardSound`](../types/HeardSound/) entries received by this listener on the latest server frame.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Hearing = { Sensitivity = 1 },
})
local hearing = guard.Hearing
if hearing then
    for _, entry in hearing:Sounds() do
        print(entry.Position, entry.Tag, entry.Time)
    end
end
```

## Heard
PropertyServer onlyRead only

```luau
Heard: ComponentSignal<Vector3, string?, Entity?>
```

Heard fires on the server with `(position, tag, source)` when an emitted sound reaches this listener.

> **Example**

```luau
-- Server script.
local guard = World.Spawn({
    Position = Vector3.new(0, 2, 0),
    Shape = "Box",
    Hearing = {},
})
guard:On(Component.Hearing.Heard, function(position: Vector3, tag: string?, source: Entity?)
    print(position, tag, source)
end)
```
