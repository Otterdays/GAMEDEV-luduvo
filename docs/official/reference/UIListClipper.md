<!-- Source: https://docs.luduvo.com/reference/UIListClipper/ -->

# UIListClipper

Class · server and client scripts

UIListClipper virtualizes a long scrolling list by recycling a small pool of child item entities and emitting [ItemShown](#ItemShown) whenever a recycled item enters view.

## ItemCount
Property

```luau
ItemCount: number
```

ItemCount is the total number of logical items in the list, including items off screen.

**Default** `0`

## ItemHeight
Property

```luau
ItemHeight: number
```

ItemHeight is the fixed height in UI points of each item. Values below 1 disable recycling.

**Default** `30`

## ItemShown
PropertyClient onlyRead only

```luau
ItemShown: ComponentSignal<Entity, number>
```

ItemShown fires on the client with `(item, index)` when a recycled child item scrolls into view, where `index` is 1-based.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local list = World.Spawn({
    Box = {},
    Panel = {},
    ScrollFrame = {},
    UIListClipper = { ItemCount = 500 },
})
list.Parent = screen
list:On(Component.UIListClipper.ItemShown, function(item: Entity, index: number)
    local label = item.UITextSource
    if label then
        label.Text = "Item " .. index
    end
end)
```
