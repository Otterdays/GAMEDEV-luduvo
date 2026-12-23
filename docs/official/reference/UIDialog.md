<!-- Source: https://docs.luduvo.com/reference/UIDialog/ -->

# UIDialog

Class · server and client scripts

UIDialog presents a modal confirmation dialog with customizable title and action labels and emits [Confirmed](#Confirmed) or [Canceled](#Canceled) on the client.

## DialogTitle
Property

```luau
DialogTitle: string
```

DialogTitle is the title shown at the top of the dialog.

**Default** `""`

## ConfirmText
Property

```luau
ConfirmText: string
```

ConfirmText is the label of the accept button; empty displays `"OK"`.

**Default** `""`

## CancelText
Property

```luau
CancelText: string
```

CancelText is the label of the cancel button; empty displays `"Cancel"`.

**Default** `""`

## Confirmed
PropertyClient onlyRead only

```luau
Confirmed: ComponentSignal<>
```

Confirmed fires on the client when the player accepts the dialog.

> **Example**

```luau
-- Client script.
local ui = World.Spawn({ UIRoot = true })
ui.Parent = World.Viewport.Screen
local dialog = World.Spawn({ Box = {}, Panel = {}, UIDialog = { DialogTitle = "Quit" } })
dialog.Parent = ui
dialog:On(Component.UIDialog.Confirmed, function()
    print("ok")
end)
```

## Canceled
PropertyClient onlyRead only

```luau
Canceled: ComponentSignal<>
```

Canceled fires on the client when the player cancels the dialog.

> **Example**

```luau
-- Client script.
local ui = World.Spawn({ UIRoot = true })
ui.Parent = World.Viewport.Screen
local dialog = World.Spawn({ Box = {}, Panel = {}, UIDialog = { DialogTitle = "Quit" } })
dialog.Parent = ui
dialog:On(Component.UIDialog.Canceled, function()
    print("stay")
end)
```
