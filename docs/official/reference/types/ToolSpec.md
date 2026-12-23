<!-- Source: https://docs.luduvo.com/reference/types/ToolSpec/ -->

# ToolSpec

Type

ToolSpec configures a viewport tool passed to [plugin:Tool](../Plugin/#Tool).

## Id
Field

```luau
Id: string
```

Id is the tool identifier referenced in [`RibbonSpec.Items`](../RibbonSpec/#Items).

## Label
Field

```luau
Label: string
```

Label is the button text.

## Tooltip
Field

```luau
Tooltip: string?
```

Tooltip is the button hover text, or `nil`.

## Icon
Field

```luau
Icon: string?
```

Icon is a button icon path inside the plugin folder, or `nil`.

## Operator
Field

```luau
Operator: string
```

Operator is the `Id` of the declared operator run on `"confirm"`.

## Keys
Field

```luau
Keys: {string}?
```

Keys lists up to 64 key names (`"Escape"`, `"Return"`, `"Backspace"`, `"Tab"`, `"Space"`, `"Delete"`, `"A"` to `"Z"`, `"0"` to `"9"`) sent to `Modal` instead of viewport shortcuts; `"Escape"` is always included.

## Modal
Function

```luau
Modal(ctx: PluginContext, event: PluginEvent) -> ("running" | "confirm" | "cancel" | "exit", ...any)
```

Modal handles [`PluginEvent`](../PluginEvent/)s as `Modal(ctx, event)` while the tool is active. When the tool activates, Studio calls `Modal` once with `"Escape"` so the tool can reset its Lua state and ignores that call's return values.

Return `(state, overlay, status, extra)`:

- `state`: `"running"` stays active, `"confirm"` runs `Operator`, `"cancel"` stays active and clears wheel capture, and `"exit"` returns to Select.
- `overlay`: Optional [`OverlayItem`](../OverlayItem/) list drawn until the next return.
- `status`: Optional status bar string.
- `extra`: Parameter table for `Operator` when `state` is `"confirm"`, or `true` to capture mouse wheel events when `state` is `"running"`.
