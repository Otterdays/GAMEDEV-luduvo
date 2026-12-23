<!-- Source: https://docs.luduvo.com/reference/types/ScopeCost/ -->

# ScopeCost

Type

ScopeCost reports custom scope timings recorded through [`Profiler.Begin`](../../Profiler/#Begin), [`Profiler.End`](../../Profiler/#End), and [`Profiler.Scope`](../../Profiler/#Scope), returned by [`Profiler.Scopes`](../../Profiler/#Scopes).

## Label
Field

```luau
Label: string
```

Label is the string label passed to `Profiler.Begin` or `Profiler.Scope`.

## Owner
Field

```luau
Owner: Entity?
```

Owner is the entity that owns the script that recorded the scope, or `nil` when none.

## Average
Field

```luau
Average: number
```

Average is the smoothed per-frame run time in seconds.

## Last
Field

```luau
Last: number
```

Last is the run time in seconds from the last frame.

## Calls
Field

```luau
Calls: number
```

Calls is the number of times the scope ran in the last frame.
