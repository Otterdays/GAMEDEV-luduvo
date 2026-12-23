<!-- Source: https://docs.luduvo.com/reference/Net/ -->

# Net

System · `Net` · server and client scripts

Net declares typed client-server messages and sends them between players and the server. Declare messages in a shared module with [`ToServer`](#ToServer) or [`ToClients`](#ToClients), register handlers with [`On`](#On) or [`Once`](#Once), and send with [`Send`](#Send), [`SendTo`](#SendTo), [`SendAll`](#SendAll), [`SendExcept`](#SendExcept), or [`SendNear`](#SendNear).

## ToServer
Property

```luau
ToServer: ((name: string) -> EmptyServerMsg) & (<T>(name: string, fields: T, options: ServerMessageOptions?) -> ServerMsg<T>)
```

ToServer declares a message sent from clients to the server and returns an opaque [`ServerMsg`](../types/ServerMsg/) handle. `fields` is an optional field table (using `Field` helpers or typed defaults), and `options` accepts `Reliable` (default `true`) and `Timing` (`"Arrival"` or `"Input"`). In `Field.List(Field.Entity)`, any entity not replicated to the sender resolves to `nil` at its original index, so iterate with a numeric loop rather than `ipairs`.

> **Example**

```luau
-- Server script.
local Fire = Net.ToServer("Fire", {
    Origin = Vector3.Zero,
    Direction = Vector3.Zero,
}, {
    Reliable = true,
    Timing = "Input",
})

Net.On(Fire, function(player: Entity, data)
    print(player.Name, data.Origin)
end)
```

## ToClients
Property

```luau
ToClients: ((name: string) -> EmptyClientMsg) & (<T>(name: string, fields: T, options: ClientMessageOptions?) -> ClientMsg<T>)
```

ToClients declares a message sent from the server to clients and returns an opaque [`ClientMsg`](../types/ClientMsg/) handle. `fields` is an optional field table, and `options` accepts `Reliable` (default `true`).

> **Example**

```luau
-- Server script.
local ScoreUpdated = Net.ToClients("ScoreUpdated", {
    Score = 0,
})

Net.SendAll(ScoreUpdated, { Score = 10 })
```

## On
Property

```luau
On: ((msg: EmptyServerMsg | ServerMsg<nil>, fn: (player: Entity) -> ()) -> Connection) & (<T>(msg: ServerMsg<T>, fn: (player: Entity, data: T) -> ()) -> Connection)
```

On registers a handler for a declared message and returns a [`Connection`](../types/Connection/). On the server, the handler receives `(player, data?)` for a `ServerMsg`. On a client, the handler receives `(data?)` for a `ClientMsg`.

> **Example**

```luau
-- Server script.
local Interact = Net.ToServer("Interact", {
    Target = Field.Entity,
})

local conn = Net.On(Interact, function(player: Entity, data)
    print(player.Name, data.Target)
end)
conn:Disconnect()
```

## Once
Property

```luau
Once: ((msg: EmptyServerMsg | ServerMsg<nil>, fn: (player: Entity) -> ()) -> Connection) & (<T>(msg: ServerMsg<T>, fn: (player: Entity, data: T) -> ()) -> Connection)
```

Once registers a one-shot handler for a declared message, disconnects it after the next matching delivery, and returns a [`Connection`](../types/Connection/).

> **Example**

```luau
-- Client script.
local MatchStarted = Net.ToClients("MatchStarted")

Net.Once(MatchStarted, function()
    print("match started")
end)
```

## Send
PropertyClient only

```luau
Send: ((msg: EmptyServerMsg | ServerMsg<nil>) -> boolean) & (<T>(msg: ServerMsg<T>, data: T) -> boolean)
```

Send sends a [`ServerMsg`](../types/ServerMsg/) from the local client to the server and returns `true` if the message fit in this tick's network budget.

> **Example**

```luau
-- Client script.
local Ping = Net.ToServer("Ping", {
    Seq = 0,
})

if Net.Budget() > 0 then
    Net.Send(Ping, { Seq = 1 })
end
```

Errors (1)

| Error | When |
| --- | --- |
| `Send can only be called from a client script` | Called from a server script. |

## Budget
FunctionClient only

```luau
Budget() -> number
```

Budget returns the remaining per-tick outbound message byte budget on the local client.

> **Example**

```luau
-- Client script.
print(Net.Budget())
```

Errors (1)

| Error | When |
| --- | --- |
| `Budget can only be called from a client script` | Called from a server script. |

## SendTo
PropertyServer only

```luau
SendTo: ((target: Entity | { Entity }, msg: EmptyClientMsg | ClientMsg<nil>) -> boolean) & (<T>(target: Entity | { Entity }, msg: ClientMsg<T>, data: T) -> boolean)
```

SendTo sends a [`ClientMsg`](../types/ClientMsg/) from the server to one player or a list of players and returns `true` when queued.

> **Example**

```luau
-- Server script.
local Notice = Net.ToClients("Notice", {
    Text = "",
})

Component.User.Added:Connect(function(player: Entity)
    Net.SendTo(player, Notice, { Text = "Welcome" })
end)
```

Errors (1)

| Error | When |
| --- | --- |
| `SendTo can only be called from the server` | Called from a client script. |

## SendAll
PropertyServer only

```luau
SendAll: ((msg: EmptyClientMsg | ClientMsg<nil>) -> boolean) & (<T>(msg: ClientMsg<T>, data: T) -> boolean)
```

SendAll sends a [`ClientMsg`](../types/ClientMsg/) from the server to every connected player and returns `true` when queued.

> **Example**

```luau
-- Server script.
local RoundEnded = Net.ToClients("RoundEnded")
Net.SendAll(RoundEnded)
```

Errors (1)

| Error | When |
| --- | --- |
| `SendAll can only be called from the server` | Called from a client script. |

## SendExcept
PropertyServer only

```luau
SendExcept: ((exclude: Entity | { Entity }, msg: EmptyClientMsg | ClientMsg<nil>) -> boolean) & (<T>(exclude: Entity | { Entity }, msg: ClientMsg<T>, data: T) -> boolean)
```

SendExcept sends a [`ClientMsg`](../types/ClientMsg/) from the server to every connected player except one player or a list of players and returns `true` when queued.

> **Example**

```luau
-- Server script.
local Joined = Net.ToClients("Joined", {
    Name = "",
})

Component.User.Added:Connect(function(player: Entity)
    Net.SendExcept(player, Joined, { Name = player.Name })
end)
```

Errors (1)

| Error | When |
| --- | --- |
| `SendExcept can only be called from the server` | Called from a client script. |

## SendNear
PropertyServer only

```luau
SendNear: ((origin: Vector3 | Entity, msg: EmptyClientMsg | ClientMsg<nil>) -> boolean) & (<T>(origin: Vector3 | Entity, msg: ClientMsg<T>, data: T) -> boolean)
```

SendNear sends a [`ClientMsg`](../types/ClientMsg/) from the server to every player whose spatial interest set covers `origin` (a `Vector3` or an `Entity`) and returns `true` when queued.

> **Example**

```luau
-- Server script in a part.
local Burst = Net.ToClients("Burst", {
    At = Vector3.Zero,
}, {
    Reliable = false,
})

local pos = self.Position
if pos then
    Net.SendNear(pos, Burst, { At = pos })
end
```

Errors (1)

| Error | When |
| --- | --- |
| `SendNear can only be called from the server` | Called from a client script. |
