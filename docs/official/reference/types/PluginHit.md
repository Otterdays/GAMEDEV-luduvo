<!-- Source: https://docs.luduvo.com/reference/types/PluginHit/ -->

# PluginHit

Type

PluginHit describes where a [PluginEvent](../PluginEvent/) cursor ray hits an unlocked part within 1000 units. Local coordinates are in units from the part's center along its unscaled axes.

## Part
Field

```luau
Part: Entity
```

Part is the hit part.

## Face
Field

```luau
Face: "Right" | "Left" | "Top" | "Bottom" | "Back" | "Front"
```

Face is the hit side: `"Right"`, `"Left"`, `"Top"`, `"Bottom"`, `"Back"`, or `"Front"`.

## Position
Field

```luau
Position: vector
```

Position is the hit point in world space.

## Normal
Field

```luau
Normal: vector
```

Normal is the outward face normal in world space.

## LocalPosition
Field

```luau
LocalPosition: vector
```

LocalPosition is the hit point in `Part`'s frame.

## LocalNormal
Field

```luau
LocalNormal: vector
```

LocalNormal is the outward face normal in `Part`'s frame.
