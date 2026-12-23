<!-- Source: https://docs.luduvo.com/reference/UITextInput/ -->

# UITextInput

Class · server and client scripts

UITextInput makes a 2D interface element an editable text box with caret and selection controls, programmatic keyboard focus on the client, and focus signals.

## CursorColor
Property

```luau
CursorColor: Color
```

CursorColor is the [`Color`](../types/Color/) of the blinking text caret.

**Default** `Color.White`

## CursorTransparency
Property

```luau
CursorTransparency: number
```

CursorTransparency is the transparency of the text caret, from 0 (opaque) to 1 (invisible).

**Default** `0`

## MaxLength
Property

```luau
MaxLength: number
```

MaxLength is the maximum byte length a player may type or paste, up to 65535; 0 allows any length.

**Default** `0`

## Password
Property

```luau
Password: boolean
```

Password hides typed characters behind asterisks while `Text` keeps the real string.

**Default** `false`

## PlaceholderText
Property

```luau
PlaceholderText: string
```

PlaceholderText is the hint string shown while the box is empty and unfocused.

**Default** `""`

## CursorPosition
PropertyClient only

```luau
CursorPosition: number?
```

CursorPosition is the 1-based byte offset of the caret while focused on the client, or nil when unfocused. Writing it while focused moves the caret.

## SelectionStart
PropertyClient only

```luau
SelectionStart: number?
```

SelectionStart is the 1-based byte offset of the selection anchor while focused on the client, or nil when nothing is selected or unfocused.

## Focus
MethodClient only

```luau
Focus() -> ()
```

Focus gives this text input keyboard focus on the client and fires [Focused](#Focused).

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local box = World.Spawn({ Box = {}, Panel = {}, UITextInput = {}, Button = true })
box.Parent = screen
if box.UITextInput then
    box.UITextInput:Focus()
end
```

## ReleaseFocus
MethodClient only

```luau
ReleaseFocus(submitted: boolean?) -> ()
```

ReleaseFocus clears keyboard focus on the client and fires [FocusLost](#FocusLost) with `submitted` (defaults to false).

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local box = World.Spawn({ Box = {}, Panel = {}, UITextInput = {}, Button = true })
box.Parent = screen
if box.UITextInput then
    box.UITextInput:Focus()
    box.UITextInput:ReleaseFocus(true)
end
```

## Focused
PropertyClient onlyRead only

```luau
Focused: ComponentSignal<>
```

Focused fires on the client when this text input receives keyboard focus.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local box = World.Spawn({ Box = {}, Panel = {}, UITextInput = {}, Button = true })
box.Parent = screen
box:On(Component.UITextInput.Focused, function()
    print("focused")
end)
```

## FocusLost
PropertyClient onlyRead only

```luau
FocusLost: ComponentSignal<boolean>
```

FocusLost fires on the client with `submitted` (`true` when the player pressed Enter) when this text input loses keyboard focus.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local box = World.Spawn({ Box = {}, Panel = {}, UITextInput = {}, Button = true })
box.Parent = screen
box:On(Component.UITextInput.FocusLost, function(submitted: boolean)
    print("submitted:", submitted)
end)
```
