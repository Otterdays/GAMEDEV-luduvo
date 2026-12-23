<!-- Source: https://docs.luduvo.com/reference/Button/ -->

# Button

Class · server and client scripts

Button enables pointer, touch, scroll-wheel, drag, and click interaction signals on a 2D interface entity that also has [`Box`](../Box/). Subscribe via `entity:On(Component.Button.<Signal>, fn)`.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, UITextSource = { Text = "Go" }, Button = true })
button.Parent = screen
button:On(Component.Button.Clicked, function()
    print("clicked")
end)
```

## Clicked
PropertyRead only

```luau
Clicked: ComponentSignal<Entity>
```

Clicked fires when a player activates this button with a pointer click, touch tap, or keyboard/gamepad confirmation, passing the acting character entity.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, UITextSource = { Text = "Go" }, Button = true })
button.Parent = screen
button:On(Component.Button.Clicked, function()
    print("clicked")
end)
```

## Pressed
PropertyRead only

```luau
Pressed: ComponentSignal<Entity>
```

Pressed fires with the acting entity when a pointer button or touch begins on this control.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, Button = true })
button.Parent = screen
button:On(Component.Button.Pressed, function()
    print("down")
end)
```

## Released
PropertyRead only

```luau
Released: ComponentSignal<Entity>
```

Released fires with the acting entity when a pointer button or touch ends over this control.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, Button = true })
button.Parent = screen
button:On(Component.Button.Released, function()
    print("up")
end)
```

## HoverChanged
PropertyClient onlyRead only

```luau
HoverChanged: ComponentSignal<boolean>
```

HoverChanged fires on the client when the pointer enters or leaves this button, passing true on enter and false on leave.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, Button = true })
button.Parent = screen
button:On(Component.Button.HoverChanged, function(hovered: boolean)
    print(hovered)
end)
```

## Dragged
PropertyRead only

```luau
Dragged: ComponentSignal<Entity, Vector2>
```

Dragged fires while a pointer drags this button, passing the entity and movement delta as a [`Vector2`](../types/Vector2/) in UI points.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, Button = true })
button.Parent = screen
button:On(Component.Button.Dragged, function(_entity: Entity, delta: Vector2)
    local box = button.Box
    if box then
        box.Position += UIVector.fromPoints(delta.X, delta.Y)
    end
end)
```

## DragEnded
PropertyRead only

```luau
DragEnded: ComponentSignal<Entity>
```

DragEnded fires when the player finishes dragging this button, passing the acting entity.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, Button = true })
button.Parent = screen
button:On(Component.Button.DragEnded, function()
    print("drag ended")
end)
```

## WheelMoved
PropertyClient onlyRead only

```luau
WheelMoved: ComponentSignal<number>
```

WheelMoved fires on the client with scroll `delta` (in notches, positive up) when the mouse wheel turns over this button or one of its descendants. Only the innermost connected element receives the event.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, Button = true })
button.Parent = screen
button:On(Component.Button.WheelMoved, function(delta: number)
    print("wheel:", delta)
end)
```
