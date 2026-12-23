<!-- Source: https://docs.luduvo.com/reference/types/DeclaredSignal/ -->

# DeclaredSignal

Type

DeclaredSignal is a custom [`ComponentSignal`](../ComponentSignal/) declared through [`ComponentOptions.Signals`](../ComponentOptions/#Signals) on [`World.DefineComponent`](../../World/#DefineComponent). Scripts can connect globally on the component handle, listen on a single entity with `entity:On(signal, fn)`, or fire it for an entity with [Fire](#Fire).

## Connect
Field

```luau
Connect: ComponentSignalConnectFn
```

Connect runs `fn` every time [Fire](#Fire) triggers this signal on any entity, passing the entity followed by the declared arguments, and returns a [`Connection`](../Connection/).

> **Example**

```luau
-- Server script.
local Energy = World.DefineComponent("Energy", { Value = 100 }, {
    Signals = { Drained = { Field.Arg("amount", 0) } },
})
local drained: DeclaredSignal<number> = (Energy :: any).Drained
local conn = drained:Connect(function(entity: Entity, amount: number)
    print(entity.Name, amount)
end)
conn:Disconnect()
```

## Once
Field

```luau
Once: ComponentSignalConnectFn
```

Once runs `fn` the next time [Fire](#Fire) triggers this signal on any entity, then disconnects it, and returns a [`Connection`](../Connection/).

> **Example**

```luau
-- Server script.
local Quest = World.DefineComponent("Quest", { Step = 0 }, {
    Signals = { Finished = { Field.Arg("reward", 0) } },
})
local finished: DeclaredSignal<number> = (Quest :: any).Finished
finished:Once(function(entity: Entity, reward: number)
    print(entity.Name, reward)
end)
```

## Wait
Field

```luau
Wait: ComponentSignalWaitFn
```

Wait yields until [Fire](#Fire) triggers this signal on any entity or `seconds` pass, returning `true`, the entity, and the declared arguments on fire, or `false` on timeout.

> **Example**

```luau
-- Server script.
local Door = World.DefineComponent("Door", { Open = false }, {
    Signals = { Opened = { Field.Arg("by", Field.Entity) } },
})
local opened: DeclaredSignal<Entity?> = (Door :: any).Opened
task.spawn(function()
    local ok, door, actor = opened:Wait(10)
    if ok and door then
        print(door.Name, actor)
    end
end)
```

## Fire
Field

```luau
Fire: DeclaredSignalFireFn
```

Fire dispatches this declared signal for entity `e` with the declared payload arguments, waking both world-wide listeners on the component handle and per-entity `e:On(signal, fn)` listeners.

> **Example**

```luau
-- Server script.
local Charge = World.DefineComponent("Charge", { Value = 100 }, {
    Signals = { Drained = { Field.Arg("amount", 0) } },
})
local drained: DeclaredSignal<number> = (Charge :: any).Drained
local npc = World.Spawn({})
npc:Add(Charge)
drained:Fire(npc, 15)
```
