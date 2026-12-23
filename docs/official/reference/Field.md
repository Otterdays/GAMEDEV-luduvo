<!-- Source: https://docs.luduvo.com/reference/Field/ -->

# Field

Global · `Field` · server and client scripts

Field builds typed field and signal parameter descriptors for [`World.DefineComponent`](../World/#DefineComponent) and [`Net`](../Net/) message definitions. Plain default values in `fields` also define primitive fields directly: `number`, `boolean`, `string`, `vector` (`Vector3`), `Vector2`, `Color`, `Rotation`, and `UIVector`.

## Entity
PropertyRead only

```luau
Entity: typeof(setmetatable({} :: FieldDesc<Entity?>, {} :: { __call: (self: FieldDesc<Entity?>, options: EntityFieldOptions) -> FieldDesc<Entity?> }))
```

Entity declares an optional entity reference field. Call `Field.Entity({ OnTargetDestroyed = "Clear" })` to clear the reference automatically when the target entity is destroyed, or `"Keep"` to retain the dead handle.

> **Example**

```luau
-- Server script.
local LockedTarget = World.DefineComponent("LockedTarget", {
    Actor = Field.Entity({ OnTargetDestroyed = "Clear" }),
})
print(LockedTarget)
```

## List
Property

```luau
List: <T>(item: T) -> { T }
```

List declares a variable-length array field whose elements match the item template `item`.

> **Example**

```luau
-- Server script.
local Tags = World.DefineComponent("Tags", {
    Items = Field.List(""),
})
print(Tags)
```

## Enum
Function

```luau
Enum(values: { string }, default: string) -> string
```

Enum declares a string field restricted to the allowed `values` list, with initial value `default`.

> **Example**

```luau
-- Server script.
local Squad = World.DefineComponent("Squad", {
    Side = Field.Enum({ "Red", "Blue" }, "Red"),
})
print(Squad)
```

## Optional
Property

```luau
Optional: <T>(item: T) -> T?
```

Optional declares a nullable field that holds either a value matching `item` or nil.

> **Example**

```luau
-- Server script.
local Buff = World.DefineComponent("Buff", {
    Label = Field.Optional(""),
})
print(Buff)
```

## Buffer
Function

```luau
Buffer(maxBytes: number) -> buffer
```

Buffer declares a binary `buffer` field capped at `maxBytes` bytes for [`Net`](../Net/) message definitions. Components do not accept `Field.Buffer`; use a [`Store`](../Store/) or a `Net` event for binary data.

> **Example**

```luau
-- Server script.
local SyncChunk = Net.ToClients("SyncChunk", {
    Bytes = Field.Buffer(256),
})
print(SyncChunk)
```

## Arg
Property

```luau
Arg: <T>(name: string, item: T) -> T
```

Arg names a single parameter in a component's [`ComponentOptions.Signals`](../types/ComponentOptions/#Signals) declaration, pairing parameter `name` with an item template `item`.

> **Example**

```luau
-- Server script.
local Alert = World.DefineComponent("Alert", {
    Level = 1,
}, {
    Signals = {
        Triggered = { Field.Arg("reason", "") },
    },
})
print(Alert)
```
