<!-- Source: https://docs.luduvo.com/reference/Viewport/ -->

# Viewport

Class · client scripts

Viewport is the client-only singleton at [`World.Viewport`](../World/#Viewport). It exposes the active camera, the root screen entity for 2D user interfaces, the viewport dimensions in UI points, and camera projection helpers.

> **Example**

```luau
-- Client script.
local hud = World.Spawn({ UIRoot = true })
hud.Parent = World.Viewport.Screen
print(World.Viewport.Size.X, World.Viewport.Size.Y)
```

## Camera
PropertyClient only

```luau
Camera: Entity?
```

Camera is the active camera entity rendered into the viewport, or nil when none is assigned. Assigning an entity requires it to be alive and have a [`CameraLens`](../CameraLens/) component; assigning nil clears the active camera.

## Screen
PropertyClient onlyRead only

```luau
Screen: Entity
```

Screen is the root entity for 2D screen-space UI trees. Parent entities with `UIRoot` to `World.Viewport.Screen` so they lay out and render on screen.

## Size
PropertyClient onlyRead only

```luau
Size: Vector2
```

Size is the current viewport width and height in UI points as a [`Vector2`](../types/Vector2/).

## ScreenToRay
MethodClient only

```luau
ScreenToRay(point: Vector2?) -> (Vector3?, Vector3?)
```

ScreenToRay returns the world-space `(origin, direction)` unit ray passing through `point` in viewport UI points, defaulting to the viewport center when `point` is omitted or nil. Returns `(nil, nil)` when there is no active camera or the viewport has zero size.

> **Example**

```luau
-- Client script.
local origin, dir = World.Viewport:ScreenToRay(Input.MousePosition)
if origin and dir then
    local hit = Physics.Raycast(origin, dir, 200)
    if hit and hit.Entity then
        print(hit.Entity.Name)
    end
end
```

## WorldToScreen
MethodClient only

```luau
WorldToScreen(p: Vector3) -> (Vector2?, boolean)
```

WorldToScreen projects world-space point `p` into viewport UI points and returns `(screenPos, onScreen)`. When there is no active camera or the viewport has zero size, it returns `(nil, false)`.

> **Example**

```luau
-- Client script.
local pos, visible = World.Viewport:WorldToScreen(Vector3.new(0, 5, 0))
if pos and visible then
    print(pos.X, pos.Y)
end
```
