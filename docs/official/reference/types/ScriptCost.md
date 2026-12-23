<!-- Source: https://docs.luduvo.com/reference/types/ScriptCost/ -->

# ScriptCost

Type

ScriptCost reports per-script callback timings from [`Profiler.Scripts`](../../Profiler/#Scripts).

## Path
Field

```luau
Path: string
```

Path is the project script path without a leading `@`.

## Average
Field

```luau
Average: number
```

Average is the smoothed per-frame run time in seconds across `Update`, `PhysicsUpdate`, and `World.System`.

## Calls
Field

```luau
Calls: number
```

Calls is the number of `Update`, `PhysicsUpdate`, and `World.System` runs in the last frame.

## Last
Field

```luau
Last: number
```

Last is the run time in seconds from the last frame.

## Owner
Field

```luau
Owner: Entity?
```

Owner is the entity that owns the script, or `nil` for an autorun script or destroyed entity.
