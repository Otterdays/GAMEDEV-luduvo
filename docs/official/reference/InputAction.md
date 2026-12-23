<!-- Source: https://docs.luduvo.com/reference/InputAction/ -->

# InputAction

Class · server and client scripts

InputAction defines a named action under an `InputContext` entity, bound to keys, gamepad buttons, sticks, touch controls, or UI buttons via `InputBinding`. See [input entities](../pages/input-entities/) for full setup details.

> **Example**

```luau
-- Client script: bind F to a button action.
local controls = World.Spawn({ InputContext = { Priority = 1000 } })
local interact = World.Spawn({
    InputAction = { Kind = "Button" },
    InputBinding = { Inputs = { "F" } },
})
interact.Parent = controls
interact:On(Component.InputAction.Pressed, function(player: Entity)
    print(player.Name, "pressed interact")
end)
```

## Kind
Property

```luau
Kind: InputActionKind
```

Kind sets the action value shape (`InputActionKind`): `"Button"`, `"Axis1"`, or `"Axis2"`.

**Default** `"Button"`

## Enabled
Property

```luau
Enabled: boolean
```

Enabled toggles whether this action responds to its bindings.

**Default** `true`

## Replicated
Property

```luau
Replicated: boolean
```

Replicated replicates this action's state from clients to the server so server scripts can read it by passing a `player` entity or connect to [Pressed](#Pressed) and [Released](#Released). Only server scripts can change it.

**Default** `false`

## Drives
Property

```luau
Drives: InputActionDrives
```

Drives connects this action to a built-in character control: `"None"`, `"Move"` (on an `"Axis2"` action, where `+Y` walks forward from the camera), or `"Jump"` (on a `"Button"` action). Active only while the escape menu is closed and [`Input.MoveCharacter`](../Input/#MoveCharacter) is true.

**Default** `"None"`

## Deadzone
Property

```luau
Deadzone: number?
```

Deadzone is the optional radial deadzone threshold in `0..0.95` applied to analog bindings, or nil to use the default deadzone.

**Default** `nil`

## IsDown
Method

```luau
IsDown(player: Entity?) -> boolean
```

IsDown returns true while a `"Button"` action is currently held. On the server, pass `player` for a [Replicated](#Replicated) action; on a client, omit `player` or pass `Players.Local`.

> **Example**

```luau
-- Client script.
local actionEntity = World.Spawn({ InputAction = { Kind = "Button" } })
local action = actionEntity.InputAction
if action then
    print(action:IsDown())
end
```

## WasPressed
Method

```luau
WasPressed(player: Entity?) -> boolean
```

WasPressed returns true on the frame a `"Button"` action transitioned from up to down.

> **Example**

```luau
-- Client script.
local actionEntity = World.Spawn({ InputAction = { Kind = "Button" } })
local action = actionEntity.InputAction
if action then
    print(action:WasPressed())
end
```

## WasReleased
Method

```luau
WasReleased(player: Entity?) -> boolean
```

WasReleased returns true on the frame a `"Button"` action transitioned from down to up.

> **Example**

```luau
-- Client script.
local actionEntity = World.Spawn({ InputAction = { Kind = "Button" } })
local action = actionEntity.InputAction
if action then
    print(action:WasReleased())
end
```

## GetAxis
Method

```luau
GetAxis(player: Entity?) -> number
```

GetAxis returns the current scalar value in `-1..1` for an `"Axis1"` action.

> **Example**

```luau
-- Client script.
local throttle = World.Spawn({ InputAction = { Kind = "Axis1" } })
local action = throttle.InputAction
if action then
    print(action:GetAxis())
end
```

## GetVector
Method

```luau
GetVector(player: Entity?) -> Vector2
```

GetVector returns the current [`Vector2`](../types/Vector2/) (length `0..1`) for an `"Axis2"` action.

> **Example**

```luau
-- Client script.
local move = World.Spawn({ InputAction = { Kind = "Axis2" } })
local action = move.InputAction
if action then
    print(action:GetVector().Magnitude)
end
```

## Pressed
PropertyRead only

```luau
Pressed: ComponentSignal<Entity>
```

Pressed fires with the acting `player` entity when a `"Button"` action becomes active.

> **Example**

```luau
-- Client script.
local actionEntity = World.Spawn({ InputAction = { Kind = "Button" } })
actionEntity:On(Component.InputAction.Pressed, function(player: Entity)
    print(player.Name, "pressed")
end)
```

## Released
PropertyRead only

```luau
Released: ComponentSignal<Entity>
```

Released fires with the acting `player` entity when a `"Button"` action is released.

> **Example**

```luau
-- Client script.
local actionEntity = World.Spawn({ InputAction = { Kind = "Button" } })
actionEntity:On(Component.InputAction.Released, function(player: Entity)
    print(player.Name, "released")
end)
```
