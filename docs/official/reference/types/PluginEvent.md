<!-- Source: https://docs.luduvo.com/reference/types/PluginEvent/ -->

# PluginEvent

Type

PluginEvent describes one viewport input event passed to [`ToolSpec.Modal`](../ToolSpec/#Modal).

## Kind
Field

```luau
Kind: "move" | "press" | "release" | "wheel" | "key"
```

Kind is `"move"`, `"press"`, `"release"`, `"wheel"`, or `"key"`.

## Button
Field

```luau
Button: number
```

Button is `1` for left button (`"press"`, `"release"`, and `"move"` while held), `2` on `"press"` and `"release"` for a stationary right click, or `0` otherwise.

## Key
Field

```luau
Key: string?
```

Key is `"Escape"`, `"Return"`, `"Backspace"`, `"Tab"`, `"Space"`, `"Delete"`, `"A"` to `"Z"`, or `"0"` to `"9"` on `"key"`, or `nil` otherwise.

## Shift
Field

```luau
Shift: boolean
```

Shift is `true` while Shift is held.

## Ctrl
Field

```luau
Ctrl: boolean
```

Ctrl is `true` while Ctrl is held.

## Alt
Field

```luau
Alt: boolean
```

Alt is `true` while Alt is held.

## WheelSteps
Field

```luau
WheelSteps: number
```

WheelSteps is the signed wheel delta (`-127` to `127`) on `"wheel"`, or `0` otherwise.

## RayOrigin
Field

```luau
RayOrigin: vector
```

RayOrigin is the world-space camera ray origin through the cursor.

## RayDirection
Field

```luau
RayDirection: vector
```

RayDirection is the world-space unit ray direction through the cursor.

## DeltaX
Field

```luau
DeltaX: number
```

DeltaX is horizontal cursor motion in pixels since the last press or release.

## DeltaY
Field

```luau
DeltaY: number
```

DeltaY is vertical cursor motion in pixels since the last press or release.

## Hit
Field

```luau
Hit: PluginHit?
```

Hit is the [`PluginHit`](../PluginHit/) for the nearest unlocked part within 1,000 units, or `nil`.
