<!-- Source: https://docs.luduvo.com/reference/Box/ -->

# Box

Class · server and client scripts

Box gives a 2D interface entity its layout position, size, anchor, sizing mode, and resolved screen rectangle. Parent screen-space trees under [`World.Viewport.Screen`](../Viewport/#Screen).

> **Example**

```luau
-- Client script: center a 200x60 panel on screen.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local card = World.Spawn({
    Box = {
        AnchorPoint = Vector2.new(0.5, 0.5),
        Position = UIVector.fromScale(0.5, 0.5),
        Size = UIVector.fromPoints(200, 60),
    },
    Panel = {},
})
card.Parent = screen
```

## Position
Property

```luau
Position: UIVector
```

Position places the element's [AnchorPoint](#AnchorPoint) inside its parent as a [`UIVector`](../types/UIVector/) combining parent scale and UI points.

**Default** `UIVector.Zero`

## Size
Property

```luau
Size: UIVector
```

Size sets the element's width and height as a [`UIVector`](../types/UIVector/) when [SizeModeX](#SizeModeX) or [SizeModeY](#SizeModeY) is `"Fixed"`.

**Default** `UIVector.Zero`

## AnchorPoint
Property

```luau
AnchorPoint: Vector2
```

AnchorPoint is the point of the element that [Position](#Position) places, as a fraction of its size: `(0, 0)` is top-left, `(0.5, 0.5)` is center, and `(1, 1)` is bottom-right.

**Default** `Vector2.new(0, 0)`

## AspectRatio
Property

```luau
AspectRatio: number
```

AspectRatio is the target width divided by height; 0 keeps the box given by [Size](#Size). Non-zero picks the largest rectangle matching this ratio that fits inside [Size](#Size).

**Default** `0`

## MaxSize
Property

```luau
MaxSize: UIVector
```

MaxSize is the largest size layout assigns to the element; zero sets no limit. [MinSize](#MinSize) wins when larger.

**Default** `UIVector.Zero`

## MinSize
Property

```luau
MinSize: Vector2
```

MinSize is the smallest width and height in UI points layout assigns; zero sets no minimum. Wins over [MaxSize](#MaxSize).

**Default** `Vector2.new(0, 0)`

## SizeModeX
Property

```luau
SizeModeX: SizeMode
```

SizeModeX picks how width is laid out: `"Fixed"` uses [Size](#Size), `"Fit"` shrink-wraps children, and `"Grow"` shares remaining parent width.

**Default** `"Fixed"`

## SizeModeY
Property

```luau
SizeModeY: SizeMode
```

SizeModeY picks how height is laid out, with the same modes as [SizeModeX](#SizeModeX).

**Default** `"Fixed"`

## ScreenPosition
PropertyRead only

```luau
ScreenPosition: Vector2
```

ScreenPosition is the laid-out top-left position of the element on screen, in UI points.

## ScreenSize
PropertyRead only

```luau
ScreenSize: Vector2
```

ScreenSize is the laid-out width and height of the element on screen, in UI points.

## SelectionChanged
PropertyClient onlyRead only

```luau
SelectionChanged: ComponentSignal<boolean>
```

SelectionChanged fires on the client with `true` when this control gains keyboard/gamepad selection ([`Input.Selected`](../Input/#Selected)) and `false` when it loses selection.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local button = World.Spawn({ Box = {}, Panel = {}, UITextSource = { Text = "Play" }, Button = true })
button.Parent = screen
button:On(Component.Box.SelectionChanged, function(selected: boolean)
    print("selected:", selected)
end)
Input.Selected = button
```
